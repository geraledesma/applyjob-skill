# Application Kit — User Config

Fill in this file once. The skill reads it automatically at the start of every run.
All paths can be absolute or relative to the root of your project/vault.

---

## 1. Files

The source documents the skill reads and builds on. Only `cv_template_path` and `experience_bank_path` are required.

```
cv_template_path:        path/to/your-canonical-cv.docx    # REQUIRED — master CV DOCX; patches applied per vacancy; also the DOCX/PDF base
cv_name:                 FirstName_LastName_CV              # REQUIRED — output filename stem; produces {cv_name}.docx and {cv_name}.pdf
cover_letter_template:   path/to/cover-letter-template.md  # optional — if blank, skill uses its built-in 4-paragraph structure
experience_bank_path:    path/to/experience-bank.md        # REQUIRED — source of truth for CV content (verified bullets); never claim anything not here
positioning_path:        path/to/profile.md                # optional — career narrative, "why now", pitches by track; strengthens the cover letter close
```

---

## 2. Output

```
output_root:   Newave/applications/
```
Kit folders are created here as `{company}-{role}-{YYYY-MM-DD}/`.

---

## 3. Preferences

Values the skill uses to flag JD mismatches before you invest in an application.
All salary floors are **annual, gross**. Set to `0` to skip that check.

```
local_currency:           USD      # ISO code for your local salary floor (e.g. MXN, EUR, USD)
salary_floor_local:       0        # annual, in local_currency — for on-site / local roles (0 = no check)
salary_floor_remote_usd:  0        # annual, in USD — for remote roles (0 = no check)
seniority_floor:          Senior   # Senior / Manager / Director / VP / any
geography:                remote   # preferred location(s), comma-separated; "any" to disable check
exclusions:                        # comma-separated company names to never apply to
```

---

## 4. Settings

Override knobs with sensible defaults. Leave as-is unless you have a reason to change.

```
ats_rules_path:   ATS_RULES.md   # defaults to the bundled ATS_RULES.md in this skill folder
```

---

## Example (filled in)

```
cv_template_path:         ~/job-search/artifacts/cv_MyName.docx
cv_name:                  MyName_CV
cover_letter_template:    ~/job-search/resources/cover-letter-template.md
experience_bank_path:     ~/job-search/me/experience-bank.md
positioning_path:         ~/job-search/me/profile.md

output_root:              Newave/applications/

local_currency:           MXN
salary_floor_local:       840000
salary_floor_remote_usd:  100000
seniority_floor:          Senior
geography:                remote, Mexico City
exclusions:               Acme Corp, Former Employer Inc

ats_rules_path:           ATS_RULES.md
```
