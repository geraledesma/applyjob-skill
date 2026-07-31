---
name: applyjob-cover
description: >
  Phase 3 of the Newave application pipeline — cover letter standalone.
  Invoked as /applyjob cover. Produces a personalized cover letter in MD format following
  the configured template (4-paragraph structure: Hook → Body 1 → Body 2 → Closing + CTA).
  Output: 03-cover-letter.md. Use when only the cover letter is needed, or to regenerate
  after editing the JD analysis. Cover letter is MD only — no DOCX or PDF generated.
---

# Apply Job — Cover Letter

Standalone execution of Phase 3 from the `/applyjob` pipeline.

Shared files are in the parent directory (`../`):
- `../USER_CONFIG.md` — cover_letter_template, experience_bank_path
- `../generate_cover_letter.py` — utility kept for reference; not used in pipeline (MD only)

---

## Input

**Session folder** — path or slug for an existing session with `01-jd-analysis.md`.
If no session exists, ask for the JD and run Phase 1 inline before proceeding.

Read `../USER_CONFIG.md` to get `cover_letter_template`, `experience_bank_path`, and `positioning_path`.

---

## Output

**File:** `{output_root}/{slug}/03-cover-letter.md`

Follow Phase 3 of `../SKILL.md` in full:
- Hook paragraph — specific researched fact about the company (not generic praise)
- Body 1 — most relevant achievement from most recent role (verb + metric + business impact)
- Body 2 — second achievement from a previous role + transferable insight
- Closing — differentiation + honest "why now"
- CTA — one sentence, no "I look forward to your reply"
- Critique note — 3–5 bullets on what works and what would strengthen it

All claims sourced from experience bank. No invented metrics.

---

## After output

Suggest next step: `/applyjob outreach` for contacts and outreach drafts.
