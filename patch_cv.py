#!/usr/bin/env python3
"""
CV Patch Tool — replaces bullet text in a canonical CV DOCX.

Preserves all paragraph formatting (font, size, color, indent, spacing).
Only replaces the text content of bullet runs.

Usage:
    python3 patch_cv.py <base.docx> <patches.json> <output.docx>

patches.json format:
{
  "patches": [
    {
      "original": "Exact bullet text to find (without the leading •  )",
      "replacement": "New bullet text"
    }
  ],
  "add_bullets": [
    {
      "after_text": "Exact text of the paragraph AFTER which to insert",
      "bullets": ["New bullet 1", "New bullet 2"]
    }
  ]
}

Notes:
- Matching is done on the full bullet text (after the •   prefix).
- If a bullet is split across multiple runs (e.g. after merge_runs.py), all runs
  in that paragraph are joined before matching and then replaced in the first run.
- "add_bullets" inserts new bullet paragraphs after the anchor paragraph,
  copying formatting from the nearest preceding bullet paragraph.
- Run without changes to list all bullet texts found (dry run):
    python3 patch_cv.py base.docx '{"patches":[]}' /dev/null --list
"""

import sys
import os
import json
import shutil
import zipfile
import tempfile
import copy
from xml.etree import ElementTree as ET

NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = f"{{{NS}}}"

BULLET_CHAR = "•"


def _all_text(p: ET.Element) -> str:
    """Return concatenated text of all w:t elements in a paragraph."""
    return "".join((t.text or "") for t in p.iter(f"{W}t"))


def _is_bullet(p: ET.Element) -> bool:
    """True if paragraph starts with the bullet character."""
    return _all_text(p).lstrip().startswith(BULLET_CHAR)


def _bullet_body(text: str) -> str:
    """Strip the leading '•  ' prefix from bullet text."""
    t = text.lstrip()
    if t.startswith(BULLET_CHAR):
        t = t[len(BULLET_CHAR):]
    return t.lstrip()


def _find_bullet_run(p: ET.Element):
    """
    Return the w:r element that holds the body text (after •  ).
    If the paragraph has exactly two runs (•   + body), return the second.
    If it has one merged run, return it.
    Returns None if the paragraph isn't a simple bullet.
    """
    runs = list(p.findall(f"{W}r"))
    if not runs:
        return None
    # Two-run layout: runs[0] = "•  ", runs[1] = body text
    if len(runs) >= 2:
        first_text = "".join((t.text or "") for t in runs[0].iter(f"{W}t"))
        if first_text.strip() == BULLET_CHAR or first_text.strip().startswith(BULLET_CHAR):
            return runs[1]
    # Single merged run (after merge_runs.py)
    if len(runs) == 1:
        return runs[0]
    return None


def _set_run_text(run: ET.Element, text: str):
    """Replace all w:t text in a run with the given text."""
    t_elements = list(run.findall(f"{W}t"))
    if not t_elements:
        t = ET.SubElement(run, f"{W}t")
        t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        t.text = text
    else:
        t_elements[0].set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
        t_elements[0].text = text
        for extra in t_elements[1:]:
            run.remove(extra)


def _clone_bullet_para(template_p: ET.Element, body_text: str) -> ET.Element:
    """
    Clone a bullet paragraph from template_p, replacing body text.
    Returns a new ET.Element ready to insert.
    """
    new_p = copy.deepcopy(template_p)
    body_run = _find_bullet_run(new_p)
    if body_run is not None:
        _set_run_text(body_run, body_text)
    return new_p


def patch_document_xml(xml_path: str, patches: list, add_bullets: list, dry_run: bool = False):
    ET.register_namespace("", NS)
    ET.register_namespace("w", NS)

    tree = ET.parse(xml_path)
    root = tree.getroot()

    # Collect all paragraphs in document body
    body = root.find(f"{W}body")
    if body is None:
        # Try inside tables
        body = root

    all_paras = list(body.iter(f"{W}p"))

    # Build lookup: normalized bullet text → (paragraph_element, parent_element, index_in_parent)
    bullet_map = {}
    last_bullet_template = None  # for cloning new bullets

    for p in all_paras:
        if _is_bullet(p):
            full_text = _all_text(p)
            body_text = _bullet_body(full_text).strip()
            bullet_map[body_text] = p
            last_bullet_template = p

    if dry_run:
        print("\n=== BULLET TEXTS FOUND IN DOCUMENT ===\n")
        for txt in bullet_map:
            print(f"• {txt[:100]}")
        print(f"\nTotal: {len(bullet_map)} bullets\n")
        return

    # ── Apply replacements ───────────────────────────────────────────────────

    replaced = 0
    not_found = []

    for patch in patches:
        original = patch["original"].strip()
        replacement = patch["replacement"].strip()

        # Try exact match first
        target_p = bullet_map.get(original)

        # Fuzzy: try if original is a prefix substring of a key
        if target_p is None:
            for key, p in bullet_map.items():
                if key.startswith(original[:60]) or original[:60] in key:
                    target_p = p
                    break

        if target_p is None:
            not_found.append(original[:80])
            continue

        body_run = _find_bullet_run(target_p)
        if body_run is not None:
            _set_run_text(body_run, replacement)
            replaced += 1
        else:
            not_found.append(f"[run not found] {original[:60]}")

    # ── Insert new bullets ────────────────────────────────────────────────────

    inserted = 0
    if last_bullet_template is None:
        print("⚠ No bullet template found — cannot insert new bullets.")
    else:
        for add_op in add_bullets:
            anchor_text = add_op["anchor_text"].strip()
            new_bullet_texts = add_op.get("bullets", [])

            # Find anchor paragraph
            anchor_p = None
            for p in all_paras:
                if anchor_text in _all_text(p):
                    anchor_p = p
                    break

            if anchor_p is None:
                print(f"⚠ Anchor not found: {anchor_text[:60]}")
                continue

            # Find anchor's parent and index
            def find_parent(root_el, child_el):
                for parent in root_el.iter():
                    if child_el in list(parent):
                        return parent
                return None

            parent_of_anchor = find_parent(root, anchor_p)
            if parent_of_anchor is None:
                print(f"⚠ Could not find parent for anchor: {anchor_text[:60]}")
                continue

            children = list(parent_of_anchor)
            idx = children.index(anchor_p)

            for i, bullet_text in enumerate(reversed(new_bullet_texts)):
                new_p = _clone_bullet_para(last_bullet_template, bullet_text)
                parent_of_anchor.insert(idx + 1, new_p)
                inserted += 1

    # ── Write output ─────────────────────────────────────────────────────────

    # Preserve namespace declarations
    ET.register_namespace("wpc", "http://schemas.microsoft.com/office/word/2010/wordprocessingCanvas")
    ET.register_namespace("cx", "http://schemas.microsoft.com/office/drawing/2014/chartex")
    ET.register_namespace("mc", "http://schemas.openxmlformats.org/markup-compatibility/2006")
    ET.register_namespace("aink", "http://schemas.microsoft.com/office/drawing/2016/ink")
    ET.register_namespace("am3d", "http://schemas.microsoft.com/office/drawing/2017/model3d")
    ET.register_namespace("o", "urn:schemas-microsoft-com:office:office")
    ET.register_namespace("r", "http://schemas.openxmlformats.org/officeDocument/2006/relationships")
    ET.register_namespace("m", "http://schemas.openxmlformats.org/officeDocument/2006/math")
    ET.register_namespace("v", "urn:schemas-microsoft-com:vml")
    ET.register_namespace("wp14", "http://schemas.microsoft.com/office/word/2010/wordprocessingDrawing")
    ET.register_namespace("wp", "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing")
    ET.register_namespace("w10", "urn:schemas-microsoft-com:office:word")
    ET.register_namespace("w14", "http://schemas.microsoft.com/office/word/2010/wordml")
    ET.register_namespace("w15", "http://schemas.microsoft.com/office/word/2012/wordml")
    ET.register_namespace("w16cex", "http://schemas.microsoft.com/office/word/2018/wordml/cex")
    ET.register_namespace("w16cid", "http://schemas.microsoft.com/office/word/2016/wordml/cid")
    ET.register_namespace("w16", "http://schemas.microsoft.com/office/word/2018/wordml")
    ET.register_namespace("w16sdtdh", "http://schemas.microsoft.com/office/word/2020/wordml/sdtdatahash")
    ET.register_namespace("w16se", "http://schemas.microsoft.com/office/word/2015/wordml/symex")
    ET.register_namespace("wpg", "http://schemas.microsoft.com/office/word/2010/wordprocessingGroup")
    ET.register_namespace("wpi", "http://schemas.microsoft.com/office/word/2010/wordprocessingInk")
    ET.register_namespace("wne", "http://schemas.microsoft.com/office/word/2006/wordml")
    ET.register_namespace("wps", "http://schemas.microsoft.com/office/word/2010/wordprocessingShape")

    tree.write(xml_path, xml_declaration=True, encoding="UTF-8")

    print(f"✓ Replaced: {replaced}/{len(patches)} bullets")
    if inserted:
        print(f"✓ Inserted: {inserted} new bullets")
    if not_found:
        print(f"⚠ Not found ({len(not_found)}):")
        for nf in not_found:
            print(f"  – {nf}")


def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("base_docx", help="Canonical CV DOCX to use as base")
    parser.add_argument("patches_json", help="JSON file with patch operations, or inline JSON string")
    parser.add_argument("output_docx", help="Output DOCX path")
    parser.add_argument("--list", action="store_true", help="List all bullet texts and exit (dry run)")
    args = parser.parse_args()

    # Load patches
    patches_input = args.patches_json
    if os.path.exists(patches_input):
        with open(patches_input, "r", encoding="utf-8") as f:
            patch_data = json.load(f)
    else:
        patch_data = json.loads(patches_input)

    patches = patch_data.get("patches", [])
    add_bullets = patch_data.get("add_bullets", [])

    # Dry run: just list bullets
    if args.list:
        with tempfile.TemporaryDirectory() as tmpdir:
            with zipfile.ZipFile(args.base_docx, "r") as z:
                z.extractall(tmpdir)
            xml_path = os.path.join(tmpdir, "word", "document.xml")
            patch_document_xml(xml_path, [], [], dry_run=True)
        return

    if args.output_docx == "/dev/null":
        return

    # Copy base DOCX to output
    shutil.copy2(args.base_docx, args.output_docx)

    # Work inside the output DOCX
    with tempfile.TemporaryDirectory() as tmpdir:
        with zipfile.ZipFile(args.output_docx, "r") as z:
            z.extractall(tmpdir)

        xml_path = os.path.join(tmpdir, "word", "document.xml")
        patch_document_xml(xml_path, patches, add_bullets)

        # Repack
        with zipfile.ZipFile(args.output_docx, "w", zipfile.ZIP_DEFLATED) as zout:
            for root_dir, dirs, files in os.walk(tmpdir):
                for file in files:
                    file_path = os.path.join(root_dir, file)
                    arcname = os.path.relpath(file_path, tmpdir)
                    zout.write(file_path, arcname)

    print(f"✓ Output: {args.output_docx}")


if __name__ == "__main__":
    main()
