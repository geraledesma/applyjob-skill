#!/usr/bin/env python3
"""
Cover Letter DOCX Generator

Converts a markdown or plain-text cover letter file into a formatted DOCX.
Paragraphs are separated by blank lines. Markdown headers, horizontal rules,
and status lines are stripped automatically.

Usage:
    python3 generate_cover_letter.py <input.md> <output.docx> [options]

Options:
    --font NAME     Font name (default: Helvetica)
    --size PT       Font size in points (default: 10)
    --color HEX     Text color hex without # (default: 404040)
"""

import sys
import re
import os
import argparse
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH


def strip_markdown(text):
    text = re.sub(r'^#{1,6}\s+', '', text, flags=re.MULTILINE)
    text = re.sub(r'\*\*(.+?)\*\*', r'\1', text)
    text = re.sub(r'\*(.+?)\*', r'\1', text)
    text = re.sub(r'`(.+?)`', r'\1', text)
    text = re.sub(r'^[-*]\s+', '', text, flags=re.MULTILINE)
    return text.strip()


def parse_paragraphs(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # Strip YAML frontmatter
    content = re.sub(r'^---\n.*?\n---\n', '', content, flags=re.DOTALL)

    blocks = re.split(r'\n{2,}', content)
    paragraphs = []
    for block in blocks:
        block = block.strip()
        if not block:
            continue
        # Skip section headers, horizontal rules, status/metadata lines
        if re.match(r'^#{1,6}\s', block):
            continue
        if re.match(r'^-{3,}$', block):
            continue
        if re.match(r'^(STATUS:|Next step:|Critique note|---)', block):
            continue
        # Skip table rows (| ... |)
        if block.startswith('|'):
            continue
        cleaned = strip_markdown(block)
        if cleaned:
            paragraphs.append(cleaned)
    return paragraphs


def generate(input_path, output_path, font_name='Helvetica', font_size_pt=10, color_hex='404040'):
    doc = Document()

    section = doc.sections[0]
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.1)
    section.right_margin = Inches(1.1)

    color = RGBColor(int(color_hex[0:2], 16), int(color_hex[2:4], 16), int(color_hex[4:6], 16))

    paragraphs = parse_paragraphs(input_path)

    for i, para_text in enumerate(paragraphs):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.space_before = Pt(8) if i > 0 else Pt(0)
        p.paragraph_format.space_after = Pt(0)
        run = p.add_run(para_text)
        run.font.name = font_name
        run.font.size = Pt(font_size_pt)
        run.font.color.rgb = color

    doc.save(output_path)
    print(f"✓ Cover letter saved: {output_path}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('input', help='Input .md or .txt file')
    parser.add_argument('output', help='Output .docx file')
    parser.add_argument('--font', default='Helvetica')
    parser.add_argument('--size', type=float, default=10)
    parser.add_argument('--color', default='404040')
    args = parser.parse_args()

    if not os.path.exists(args.input):
        print(f"ERROR: Input file not found: {args.input}")
        sys.exit(1)

    generate(args.input, args.output, args.font, args.size, args.color)
