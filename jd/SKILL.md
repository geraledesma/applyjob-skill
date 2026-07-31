---
name: applyjob-jd
description: >
  Phase 1 of the Newave application pipeline — JD analysis standalone.
  Invoked as /applyjob jd. Extracts ATS keywords, top responsibilities, unspoken pain points,
  6-month success metric, semantic concepts, fit assessment, and preferences flags.
  Output: 01-jd-analysis.md in the session folder. Use before deciding whether to apply,
  for interview prep, or as the first step before running /applyjob cv.
---

# Apply Job — JD Analysis

Standalone execution of Phase 1 from the `/applyjob` pipeline.

Shared files are in the parent directory (`../`):
- `../USER_CONFIG.md` — preferences and configured paths
- `../ATS_RULES.md` — keyword and scoring rules

---

## Input

**JD** — paste full text, file path, or URL.
If already provided in the trigger message, extract directly without asking.

Read `USER_CONFIG.md` to get `experience_bank_path` and preferences before proceeding.

---

## Output

**File:** `{output_root}/{slug}/01-jd-analysis.md`

Follow Phase 1 of `../SKILL.md` in full:
- 1a. Role snapshot
- 1b. ATS keywords (10–15), labelled Hard / Soft, marked ✓/✗ vs. experience bank
- 1c. Top 3 responsibilities
- 1d. Unspoken pain points
- 1e. 6-month success metric
- 1f. Semantic concepts (5–7)
- 1g. Fit assessment table + fit score X/10
- 1h. Preferences check (salary · seniority · location · exclusions)

---

## After output

Suggest next step: `/applyjob cv` to patch and generate the CV, or `/applyjob` to run the full pipeline.
