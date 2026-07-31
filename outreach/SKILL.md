---
name: applyjob-outreach
description: >
  Phase 4 of the Newave application pipeline — contact research and outreach drafts standalone.
  Invoked as /applyjob outreach. Searches for verified contacts (JD page, LinkedIn, web),
  drafts a LinkedIn message (≤300 chars) and email to recruiter. Confirmed contacts only —
  never speculates. Output: 04-outreach.md with approval gate. Use after /applyjob jd,
  or standalone when only outreach materials are needed for an existing application.
---

# Apply Job — Contacts & Outreach

Standalone execution of Phase 4 from the `/applyjob` pipeline.

Shared files are in the parent directory (`../`):
- `../USER_CONFIG.md` — experience_bank_path (for metrics in outreach drafts)

---

## Input

**Session folder** — path or slug for an existing session with `01-jd-analysis.md`.
If no session exists, ask for the company name, role title, and application channel before proceeding.

Read `../USER_CONFIG.md` to get `experience_bank_path` for sourcing metrics in outreach drafts.

---

## Output

**File:** `{output_root}/{slug}/04-outreach.md`

Follow Phase 4 of `../SKILL.md` in full:

**Part A — Contact research:**
1. Check JD source page for named recruiter or hiring manager
2. Web search: `"{company}" "{role}" recruiter OR "talent acquisition" site:linkedin.com`
3. Record only confirmed contacts (verified name + verified current title)
4. If none found: "Not identified" + suggested manual search
5. Always include referral check prompt

**Part B — Outreach drafts:**
- LinkedIn message ≤300 chars (show character count)
- Email to recruiter — subject line + 3 paragraphs
- Approval gate mandatory at end of file

---

## Hard rule

Never send. Outreach is always a draft. The approval gate is mandatory.

---

## After output

Suggest next step: `/applyjob` to generate the full kit summary (00-kit-summary.md).
