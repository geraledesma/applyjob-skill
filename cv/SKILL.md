---
name: applyjob-cv
description: >
  Phase 2 of the Newave application pipeline — CV optimization, DOCX patch, and PDF generation standalone.
  Invoked as /applyjob cv. Requires an existing session folder with 01-jd-analysis.md,
  or a JD to run Phase 1 inline first. Produces a patched CV DOCX and PDF ready to send.
  Use when re-running the CV for an existing analysis, or when only the CV file is needed.
---

# Apply Job — CV Patch + PDF

Standalone execution of Phase 2 from the `/applyjob` pipeline.

Shared files are in the parent directory (`../`):
- `../patch_cv.py` — XML-based DOCX patcher
- `../ATS_RULES.md` — scoring rules
- `../USER_CONFIG.md` — cv_template_path and output_root
- `../references/` — cv-golden-rules.md, harvard-guidelines.md, stanford-guidelines.md

---

## Input

**Session folder** — path or slug for an existing session with `01-jd-analysis.md`.
If no session exists, ask for the JD and run Phase 1 inline before proceeding.

Read `../USER_CONFIG.md` to get `cv_template_path`, `experience_bank_path`, and `output_root`.

---

## Output

- `{output_root}/{slug}/02-cv-optimization.md`
- `{output_root}/{slug}/{cv_name}.docx`  (cv_name from `../USER_CONFIG.md`)
- `{output_root}/{slug}/{cv_name}.pdf`

Follow Phase 2 of `../SKILL.md` in full (2a ATS baseline → 2b bullet optimization →
2c tagline → 2d ATS score optimized → 2e DOCX + PDF via Desktop detour pattern).

---

## After output

Suggest next step: `/applyjob cover` for the cover letter, or `/applyjob` for the full pipeline.
