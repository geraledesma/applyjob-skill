---
name: applyjob
description: >
  Full job application pipeline based on the Newave methodology. One JD in — complete kit out.
  Delivers: JD analysis with ATS keywords and pain-point mapping, preferences flags
  (salary / seniority / location), CV bullet optimization with ATS score, patched CV DOCX + PDF,
  personalized cover letter (MD), confirmed contacts only, and LinkedIn + email outreach drafts.
  All outputs saved per vacancy in sessions/.
  Invoke as /applyjob for the full pipeline, or with a subcommand for a single phase:
  /applyjob jd — JD analysis only; /applyjob cv — CV patch + PDF only;
  /applyjob cover — cover letter only; /applyjob outreach — contacts + outreach drafts only.
  Trigger on: "run the kit", "apply to X", "get me ready to apply", "kit for X",
  "/applyjob", or any full application workflow request.
---

# Apply Job — Newave Pipeline

One JD in. Full application kit out.

Six markdown files per vacancy. No invented facts. No fabricated contacts.

---

## Subcommands

| Command | What it runs | Skill file |
|---------|-------------|-----------|
| `/applyjob` | Full pipeline — all phases in sequence | (this file) |
| `/applyjob jd` | Phase 1 only — JD analysis | `jd/SKILL.md` |
| `/applyjob cv` | Phase 2 only — CV patch + PDF | `cv/SKILL.md` |
| `/applyjob cover` | Phase 3 only — cover letter | `cover/SKILL.md` |
| `/applyjob outreach` | Phase 4 only — contacts + outreach drafts | `outreach/SKILL.md` |

When a subcommand is detected, load the corresponding sub-skill file and run only that phase.
Shared files (patch_cv.py, ATS_RULES.md, USER_CONFIG.md, references/) live in this directory
and are available to all sub-skills.

---

## Setup (first time only)

Read `USER_CONFIG.md` (in this skill's directory) before every run.
It defines all file paths and preferences. If the file is missing or empty, ask the user
to fill it in before proceeding.

Resolve `{skill_dir}` once at startup — it is the directory containing this SKILL.md file.
Use it anywhere `patch_cv.py` or bundled references are referenced.

Parse these values from `USER_CONFIG.md`:

| Variable | Config key | Required |
|----------|-----------|----------|
| CV template | `cv_template_path` | Required — canonical CV DOCX; patches applied per vacancy; also the PDF base |
| CV output name | `cv_name` | Required — output filename stem, e.g. `Jane_Doe_CV`; produces `{cv_name}.docx` and `{cv_name}.pdf` |
| Cover letter template | `cover_letter_template` | Optional — falls back to built-in structure |
| Experience bank | `experience_bank_path` | Required |
| Positioning / pitches | `positioning_path` | Optional |
| Output root folder | `output_root` | Required |
| Local currency | `local_currency` | Optional |
| Salary floor (local, annual) | `salary_floor_local` | Optional |
| Salary floor (remote, annual USD) | `salary_floor_remote_usd` | Optional |
| Seniority floor | `seniority_floor` | Optional |
| Geography preference | `geography` | Optional |
| Exclusions | `exclusions` | Optional |
| ATS rules path | `ats_rules_path` | Optional — defaults to `ATS_RULES.md` in this directory |

`experience_bank_path` is the single source of truth for all CV content. It can be a detailed
experience bank, a pre-formatted achievements file, or any document with verified bullets —
one file is enough. Never put a claim in the CV that isn't in this file.

---

## Inputs

### Per-run inputs (collected once at the start)

1. **JD** (required) — paste full text, a file path (`.md`, `.txt`), or a URL.
   If a URL, fetch the page content before proceeding.
2. **Personal angle** (optional) — a specific reason the user wants this company or role:
   recent news, a connection, mission fit. If skipped, synthesize from research in Phase 1.

### Configured inputs (read from USER_CONFIG.md)

All files listed in the Setup table above. Load them at the start of every run.
Do not ask the user for files that are already configured.

`experience_bank_path` serves as both the experience history and the achievements source.
Use it for all CV content — raw facts, formatted bullets, or both depending on what the user has.

---

## Outputs

All outputs are saved to: `{output_root}/{company-slug}-{role-slug}-{YYYY-MM-DD}/`

Use today's date for `{YYYY-MM-DD}`. Never hardcode. Slugs are lowercase with hyphens.
Example: `sessions/stripe-revenue-analyst-2026-07-29/`

| File | Contents |
|------|---------|
| `00-kit-summary.md` | Executive brief — fit score, ATS scores, contacts, preference flags, action checklist, interview tip, **total runtime** |
| `01-jd-analysis.md` | ATS keywords, top 3 responsibilities, unspoken pain points, 6-month success metric, semantic concepts, fit assessment, preference flags |
| `02-cv-optimization.md` | ATS Optimisation Report (baseline), before/after bullet table, revised tagline, ATS score after optimization |
| `{cv_name}.docx` | Tailored CV in DOCX format, ready to send (filename from `cv_name` config key) |
| `{cv_name}.pdf` | Tailored CV in PDF format, ready to send |
| `03-cover-letter.md` | Personalized cover letter + critique note |
| `04-outreach.md` | Confirmed contacts (verified source only) + LinkedIn message + email draft + approval gate |
| `run.log` | Phase-by-phase timing, commands run, errors encountered |

Write each file as its phase completes. Write `00-kit-summary.md` last (Phase 5).

---

## Step 0 — Collect inputs

If the JD was already provided in the triggering message, extract it directly — do not ask again.
If missing, ask once, in a single message:

1. **JD** — paste full text, file path, or URL
2. **Optional: personal angle** — why this company or role specifically?

Once the JD is in hand, load all configured inputs and proceed through all phases
without stopping.

**Terminal output — required throughout the run:**

Print this header when the run starts:
```
╔══════════════════════════════════════════════════════╗
║  /applyjob — Newave Pipeline                         ║
║  Company: {company}  ·  Role: {role}                 ║
║  Started: {YYYY-MM-DD HH:MM:SS}                      ║
╚══════════════════════════════════════════════════════╝
```

Before each phase: `[HH:MM:SS] → Phase {N}: {name}...`
After each phase:  `[HH:MM:SS] ✓ Phase {N} complete ({Xs}) — {one-line result}`

Record `START_TIME=$(date +%s)` at the beginning. Record `PHASE_START=$(date +%s)` and
`PHASE_END=$(date +%s)` around each phase to compute elapsed seconds.

Log all phase starts, completions, commands, and errors to `{output_root}/{slug}/run.log`.
Append to the log throughout — do not write it all at the end.

---

## Step 0.5 — Preflight check

Verify that the required files exist:
- `cv_template_path` — cannot proceed without this (also serves as the DOCX/PDF base)
- `cv_name` — cannot proceed without this (needed to name the output DOCX and PDF)
- `experience_bank_path` — cannot proceed without this
- `output_root` — cannot proceed without this
- `ats_rules_path` (or the bundled `ATS_RULES.md`) — cannot proceed without this

If any of these are missing, stop immediately and tell the user which is absent.
Do not run a partial kit.

Create the session folder and initialize `run.log`:
```bash
mkdir -p {output_root}/{slug}
echo "[$(date '+%Y-%m-%d %H:%M:%S')] RUN START — {company} · {role}" > {output_root}/{slug}/run.log
echo "[$(date '+%Y-%m-%d %H:%M:%S')] Config: cv_name={cv_name}, output={output_root}/{slug}" >> {output_root}/{slug}/run.log
START_TIME=$(date +%s)
```

Optional files (`positioning_path`, `cover_letter_template`) — if missing, note it and
proceed using what's available from the experience bank and the built-in cover letter structure.

If `cv_template_path` is missing: skip step 2e (DOCX/PDF), run all markdown phases normally.

Apply the **CV Writing Standards** section below when writing or optimizing any CV bullets.
If `references/*.md` are accessible, read them for full context — the standards below are the operative rules.

---

## CV Writing Standards

> Distilled from Harvard OCS, Stanford CDC, and Newave cv-golden-rules.

### Format
- **1 page** — expand margins before cutting content; min 1" margins / min 10pt font
- No picture, no charts or graphics, no personal pronouns (I, me, we)
- Final delivery format: PDF

### Language
- Specific rather than general; active not passive
- Written to express, not impress — no flowery language, no abbreviations
- Fact-based: quantify and qualify every claim
- Written for people who scan quickly — employers spend less than 30 seconds

### Bullet structure
**Strong Action Verb + Context/Scope + Quantifiable Result**
Prohibited openers: "Responsible for," "Tasked with," "Assisted," "Helped," "Worked on," any passive voice opener

### Action verbs

**Leadership / Management**
Accomplished · Achieved · Administered · Chaired · Consolidated · Coordinated · Delegated · Delivered · Directed · Established · Executed · Expanded · Headed · Impacted · Improved · Increased · Initiated · Launched · Led · Managed · Orchestrated · Organized · Oversaw · Planned · Prioritized · Produced · Reorganized · Scheduled · Spearheaded · Strengthened · Supervised · Surpassed

**Communication / Influence**
Addressed · Authored · Collaborated · Convinced · Delivered · Drafted · Formulated · Influenced · Liaised · Mediated · Negotiated · Persuaded · Presented · Promoted · Recommended · Synthesized · Translated · Wrote

**Research / Analysis**
Analyzed · Cataloged · Clarified · Collected · Concluded · Conducted · Critiqued · Derived · Diagnosed · Evaluated · Examined · Identified · Inspected · Investigated · Modeled · Monitored · Resolved · Reviewed · Surveyed · Tested

**Technical / Engineering**
Assembled · Built · Calculated · Computed · Designed · Devised · Engineered · Fabricated · Implemented · Maintained · Operated · Optimized · Overhauled · Programmed · Solved · Standardized · Streamlined · Upgraded

**Quantitative / Financial**
Allocated · Appraised · Audited · Balanced · Budgeted · Calculated · Estimated · Forecasted · Maximized · Minimized · Projected · Researched

**Organizational / Process**
Accelerated · Approved · Broadened · Centralized · Classified · Compiled · Completed · Controlled · Defined · Dispatched · Generated · Implemented · Inspected · Launched · Monitored · Processed · Reduced · Simplified · Structured · Systematized · Validated · Verified

---

## Phase 1 — JD Analysis

**Output file:** `01-jd-analysis.md`

### 1a. Role snapshot
- Company name, role title, seniority level, location / remote
- Function (e.g., Product Manager, Financial Analyst, RevOps)
- Sector / industry context (B2B SaaS, fintech, e-commerce, etc.)

### 1b. ATS keywords (10–15)
Extract verbatim phrases that an ATS will scan for, ranked by impact.
Label each as **Hard requirement** (must-have) or **Soft preference** (nice-to-have).
For each keyword: mark ✓ if already present in the user's CV, ✗ if absent.

### 1c. Top 3 responsibilities
The three highest-weight job duties — what this hire will spend most of their time on.

### 1d. Unspoken pain points
What problem is the company actually trying to solve by hiring for this role?
Go beyond the listing text. Infer from company context, role level, and what the
responsibilities imply. Write 2–3 sentences describing the underlying need.

### 1e. 6-month success metric
What does "winning" look like for this person in their first 6 months? State concretely.
Example: "shipped the first self-serve onboarding flow, reduced churn by 10%, owns the
data pipeline from CRM to finance."

### 1f. Semantic concepts (5–7)
Higher-order themes capturing the role's intent beyond keyword matching.
Examples: "revenue operations maturity", "data-to-decision pipeline ownership",
"cross-functional product delivery". These inform framing bridges in Phase 2.

### 1g. Fit assessment
Quick table: each key requirement mapped to the user's background.

| Requirement | User background | Match |
|-------------|----------------|-------|
| [from JD] | [from experience bank] | ✓ / ~ / ✗ |

Legend: ✓ strong match · ~ partial / reframeable · ✗ genuine gap

**Fit score: X/10** — one sentence rationale.

### 1h. Preferences check

Cross-reference the JD against the configured preferences. Raise flags for any mismatch.
This does not block the kit run — flags are surfaced in `00-kit-summary.md` and here.

| Check | Condition | Flag |
|-------|-----------|------|
| Salary | JD states salary below configured floor | `⚠ SALARY: stated {amount} — floor is {floor}` |
| Seniority | Role level appears below `seniority_floor` | `⚠ SENIORITY: role appears {level} — floor is {floor}` |
| Location | JD requires on-site/hybrid when preference is remote | `⚠ LOCATION: role is {on-site/hybrid} in {city}` |
| Exclusion | Company matches any name in `exclusions` list | `🚫 EXCLUDED: {company} is on your exclusion list — kit aborted` |
| Channel | Only channel is Easy Apply for a senior role | `⚠ CHANNEL: Easy Apply only — not recommended for senior roles` |

If any exclusion flag fires: **stop the kit immediately**. Do not generate further outputs.
For all other flags: note them prominently and continue.

---

## Phase 2 — CV Optimization

**Output file:** `02-cv-optimization.md`

### 2a. ATS Review — Baseline

Run the full ATS review on the CV at `cv_template_path` using the ATS keywords from Phase 1.
Apply all rules from `ATS_RULES.md` (or `ats_rules_path`).

Follow these six stages in order:

**Stage 1 — Keyword Coverage** (Rules § 1)
Map each Phase 1 keyword to a section/bullet in the CV.
- ✓ Placed — found (note section and role)
- ✗ Gap — missing (note whether genuine gap or resolvable via framing bridge)
Apply Rules 1.1–1.4: use verbatim phrasing, enforce density cap (>3× = stuffing flag),
distinguish hard vs. soft keywords.

**Stage 2 — Quantification Audit** (Rules § 3)
Per role: count bullets with concrete metrics (numbers, %, named clients, scale) vs. without.
Target: ≥70% of bullets quantified.

**Stage 3 — Verb Audit** (Rules § 2)
Flag weak openers using the prohibited list in Rule 2.1.
Confirm all bullets open with a verb from the strong verbs list.

**Stage 4 — Section Structure Audit** (Rules § 4–5)
Check section labels against Rule 4.1 (English) or 4.2 (Spanish).
Flag: mixed language, nested tables, non-standard characters.

**Stage 5 — Tagline / Profile Alignment** (Rules § 5)
Check JD keyword density in the opening profile statement.
Confirm ≤5 lines.

**Stage 6 — ATS Optimisation Report**
Output in the standard format from ATS_RULES.md § 6.1:

```
KEYWORDS PLACED: [list]
KEYWORDS MISSING (gaps): [list with gap type — genuine / resolvable]
QUANTIFICATION AUDIT: [per role]
VERB AUDIT: [summary]
SECTION COVERAGE: [list]
TAGLINE ANALYSIS: [keyword count, line count]
Overall ATS Readiness: pass / conditional / fail
```

Then derive a numeric **Baseline ATS Score: XX/100**:

| Dimension | Weight | Scoring |
|-----------|--------|---------|
| Keyword coverage | 40 pts | (keywords placed / total keywords) × 40 |
| Quantification | 20 pts | (roles with ≥1 metric / total roles) × 20 |
| Verb strength | 20 pts | (bullets with strong opener / total bullets) × 20 |
| Section structure | 10 pts | 10 pts; −3 per Rule 4.1 violation |
| Tagline alignment | 10 pts | up to 10 pts for JD keyword density in opening statement |

**Hard-rule cap:** any violation of ATS_RULES.md § 9 (keyword stuffing >3×, passive voice
opener, role with zero metrics, scope overclaim vs. experience bank) caps the score at 70.
Flag the violation explicitly.

### 2b. Bullet optimization

Apply the **CV Writing Standards** section (format, language, bullet structure, action verbs).

**Core principle — achievement orientation (from Newave 03-prompt-bullet-transformer):**
Every bullet must shift focus from **duties performed** to **impact made**.
Do not describe what the job was — describe how the candidate did it better than anyone else.
Ask for each bullet: *What changed because of their work? What would not have happened without them?*

The required structure is: **Strong Action Verb + Context/Scope + Quantifiable Result**
- Strong Action Verb: powerful, specific (Spearheaded, Orchestrated, Engineered, Delivered, Designed). Strictly prohibited as openers: "Responsible for," "Tasked with," "Assisted," "Helped," "Worked on"
- Context/Scope: scale, team size, asset volume, client type, geography — the frame that makes the result meaningful
- Quantifiable Result: number, %, $, named client, timeframe, or `[METRIC NEEDED]` if not in experience bank

For each CV bullet relevant to this role:
- Mirror JD keyword language (verbatim where it fits naturally)
- Strengthen weak verb openers using the strong verbs lists from ATS_RULES.md § 2.1 and Harvard/Stanford guidelines
- Add quantification if missing — source from experience bank only; write `[METRIC NEEDED]` if the number isn't in the bank
- Trim filler language and unnecessary adjectives
- No first-person pronouns (I, me, we)
- Written to express, not impress — cut flowery language

Present as a comparison table:

```
| Role | Original bullet | Optimized bullet | Metric needed |
|------|----------------|-----------------|---------------|
```

Do not change bullets that are already strong and keyword-aligned.
Do not invent metrics or claims not in the experience bank.

Also recommend bullets to add from the experience bank that are relevant to this JD
but not currently in the CV.

### 2c. Tagline optimization

If the opening profile/tagline doesn't embed the top 2–3 JD keywords, propose a revised version.
Keep to ≤5 lines. Show before/after.

### 2d. ATS Score — Optimized

Recompute the ATS score against the optimized content using the same rubric as 2a.

**Show as:** `Optimized ATS Score: XX/100 (+YY pts vs baseline)`

### 2e. CV DOCX + PDF generation

The CV DOCX is generated by **patching the canonical template** (`cv_template_path`) — not
built from scratch. This preserves the exact typography, spacing, and layout of the master CV.
The bundled `patch_cv.py` handles the XML replacement.

**Step 0 — List canonical bullets (required before building patches).**
Run this first to get the exact bullet texts from the canonical CV:
```bash
python3 {skill_dir}/patch_cv.py {cv_template_path} '{"patches":[]}' /dev/null --list
```
The `original` field in every patch must match one of these verbatim (no leading `•  `).

**Step 1 — Build patches JSON.**
Write `/tmp/cv_patches_{slug}.json` listing every bullet that changed in Phase 2b:

```json
{
  "patches": [
    {
      "original": "Exact original bullet text from --list output (no leading •  )",
      "replacement": "Optimized replacement text"
    }
  ],
  "add_bullets": []
}
```

Include only bullets that actually changed. Bullets not in the "patches" array stay untouched.

**Step 2 — Apply patches.**
```bash
python3 {skill_dir}/patch_cv.py \
  {cv_template_path} \
  /tmp/cv_patches_{slug}.json \
  {output_root}/{slug}/{cv_name}.docx
echo "[$(date '+%Y-%m-%d %H:%M:%S')] patch_cv.py: $? — output: {cv_name}.docx" >> {output_root}/{slug}/run.log
```

**Step 3 — Convert to PDF.**

Check `pdf_method` from USER_CONFIG. If absent or unset, default to `word`.
Use the matching path below.

---

**pdf_method: word (macOS — Desktop detour pattern)**

Word cannot write directly to arbitrary paths via JXA — save to Desktop first, then move.

```bash
DOCX="{output_root}/{slug}/{cv_name}.docx"
DESKTOP_PDF="$HOME/Desktop/{cv_name}.pdf"
SESSION_PDF="{output_root}/{slug}/{cv_name}.pdf"

# Step 1: Quit Word cleanly, then open the DOCX via shell (lets Word launch fully)
osascript -e 'tell application "Microsoft Word" to quit saving no' 2>/dev/null || true
sleep 5
open -a "Microsoft Word" "$DOCX"
sleep 10

# Step 2: JXA only calls saveAs — Word is already open with the document
cat > /tmp/word_to_pdf_{slug}.jxa << 'JXA'
ObjC.import("stdlib");
function run(args) {
  var word = Application("Microsoft Word");
  delay(2);
  var doc = word.activeDocument;
  doc.saveAs({fileName: args[0], fileFormat: "format PDF"});
  doc.close({saving: "no"});
  return "done";
}
JXA

osascript -l JavaScript /tmp/word_to_pdf_{slug}.jxa "$DESKTOP_PDF" && \
  cp "$DESKTOP_PDF" "$SESSION_PDF" && \
  rm "$DESKTOP_PDF" /tmp/word_to_pdf_{slug}.jxa
```

Key rules:
- Open DOCX via shell (`open -a "Microsoft Word"`) first and wait 10s — do NOT call `word.open()` inside JXA; that call times out (-1712) when Word is still launching
- JXA only does `saveAs` on the already-open `activeDocument`
- Use `"format PDF"` string, not a numeric constant
- Save to `$HOME/Desktop` first; Word's JXA cannot write directly to `/tmp` or arbitrary paths
- The two-step pattern (shell open → JXA saveAs) is more reliable than passing the path inside JXA

---

**pdf_method: libreoffice (Linux VPS / headless)**

LibreOffice reads the DOCX natively and produces a high-fidelity PDF without any intermediate
format. Preferred on servers where Microsoft Word is unavailable.

```bash
DOCX="{output_root}/{slug}/{cv_name}.docx"
SESSION_PDF="{output_root}/{slug}/{cv_name}.pdf"
OUTDIR="{output_root}/{slug}"

libreoffice --headless --convert-to pdf "$DOCX" --outdir "$OUTDIR"
# LibreOffice names the output {cv_name}.pdf in the same dir — verify:
if [ -f "$SESSION_PDF" ]; then
  echo "✓ PDF generated: $SESSION_PDF"
else
  echo "⚠ PDF not found at expected path — check libreoffice output above"
fi
```

Note: LibreOffice names the output file by replacing the `.docx` extension with `.pdf` and
placing it in `--outdir`. If `cv_name` contains spaces, quote all paths.

---

```bash
echo "[$(date '+%Y-%m-%d %H:%M:%S')] PDF: $? — {cv_name}.pdf" >> {output_root}/{slug}/run.log
```

Confirm output: `✓ CV ready: {cv_name}.docx + {cv_name}.pdf`

---

## Phase 3 — Cover Letter

**Output file:** `03-cover-letter.md`

If `cover_letter_template` is configured, read that file and follow its **exact structure**.
It is canonical — do not deviate.

If no template is configured, use this built-in structure (4 paragraphs + CTA):

**Opening paragraph — Hook**
- Lead with one specific, researched fact about the company: a product launch, funding round,
  market move, public statement, or strategic initiative. Never generic praise.
- Connect the fact to why this specific role excites the user.
- Close with a thesis: why they are the right candidate for this company's specific need.
- If the user provided a personal angle in Step 0, use it here.

**Body paragraph 1 — Most recent achievement**
- Select the most relevant achievement from the user's most recent role.
- Format: Strong Action Verb + Context/Scale + Quantifiable Result.
- The metric and the business impact are two distinct things — name both.
- Connect directly to one of the top 3 responsibilities from Phase 1.

**Body paragraph 2 — Previous achievement + bridge**
- Select a second achievement from a previous role.
- End with a transferable insight connecting to the JD's unspoken pain point.

**Closing paragraph — Unique Value Proposition + fit**
- Open with the Unique Value Proposition (UVP): *What do you bring that the typical candidate for this role does not?* Name it explicitly — not as modesty, not as enthusiasm, but as a factual differentiation.
- State what typical candidates have that the user also has — then sharply pivot to the one thing that sets them apart.
- Explain why this role is the logical next step (use positioning file if configured).
- Honest "why now" — career logic, not just enthusiasm.

**CTA (one sentence)**
- Invite a conversation. No "I look forward to your reply."

Rules (apply regardless of template):
- All claims sourced from experience bank. No invented metrics.
- No filler phrases ("I am writing to express my interest…").
- ≤1 page total.

After the letter, add a **Critique note** (3–5 bullets):
- What makes this letter work
- Specific data points that would strengthen it further

---

## Phase 4 — Contacts & Outreach

**Output file:** `04-outreach.md`

This phase has two parts: (A) find who to contact, (B) draft the messages.
Both live in the same file, structured as sections.

---

### Part A — Contact Research

**Core rule: confirmed contacts only.**
If a name, title, or URL cannot be verified from an actual source, it does not appear.
Do not speculate. Do not guess. "Not identified" is a valid and honest output.

LinkedIn blocks most indexing — stale results are common. A verified target title to
search manually is more useful than an unverified name.

**Step 1 — Check the JD source first.**
If the JD came from a URL (Greenhouse, Lever, Workable, etc.), re-fetch the page and look
for any named contact (recruiter name, "posted by", team attribution). If found and
verifiable: **Confirmed**.

**Step 2 — Web search.**
Search: `"{company}" "{role title}" recruiter OR "talent acquisition" site:linkedin.com`
Also: `"{company}" "head of" OR "director of" {function} site:linkedin.com`
If sector is known: add a sector-specific recruiter search (e.g., fintech, B2B SaaS).

For each result: can you verify the person's name and current title at this company?
- Yes → **Confirmed** — record it
- No → skip

Record only confirmed contacts:
```
Name:       [Full name as it appears in the source]
Title:      [Current title at this company]
LinkedIn:   [URL — verified]
Source:     [JD page / LinkedIn search / company website]
Confidence: High (named in JD) / Medium (title clearly owns this function)
```

If no contacts are confirmed:
```
No contact identified.
Suggested action: search LinkedIn for "[target title]" at {company} directly.
```

Referral check (always include):
```
[CHECK: do you know anyone at {company}? A warm referral is the most effective channel.]
```

---

### Part B — Outreach Drafts

Draft messages for each confirmed contact. If no contacts were confirmed, draft a
template with `[NAME]` placeholder — the user fills in the name manually.

**Never send without the user's approval.** End the file with the approval gate.

**LinkedIn message (≤300 chars)**
- Reference something specific: the role, a company initiative, a fact from Phase 1
- Brief positioning: who the user is and why it's relevant
- Low-friction ask: "Happy to share my background if useful"
- No generic opener ("Hi, I came across your profile…")
- Show character count after draft

**Email to recruiter / headhunter**
- Subject line suggestion included
- 3 paragraphs max:
  - Para 1: who the user is and why they're reaching out (reference the role or company)
  - Para 2: 1–2 achievements relevant to what this recruiter places; use metrics from experience bank
  - Para 3: clear, specific ask — respectful of their time

**Approval gate (mandatory — end of file)**
```
---
STATUS: DRAFT — awaiting approval before sending.
Next step: review above, then reply "send LinkedIn" or "send email" to proceed.
```

---

## Phase 5 — Kit Summary

**Output file:** `00-kit-summary.md`

Write this last. This is the first file the user reads.

Compute total runtime before writing this file:
```bash
END_TIME=$(date +%s)
TOTAL_SECS=$((END_TIME - START_TIME))
TOTAL_MIN=$((TOTAL_SECS / 60))
TOTAL_REM=$((TOTAL_SECS % 60))
echo "[$(date '+%Y-%m-%d %H:%M:%S')] RUN END — total ${TOTAL_SECS}s (${TOTAL_MIN}m ${TOTAL_REM}s)" >> {output_root}/{slug}/run.log
```

Then write `00-kit-summary.md`:

```markdown
# Application Kit — {Company} · {Role}
Date: {YYYY-MM-DD}

## Role snapshot
[Company · Role · Seniority · Remote/Location · Application URL or channel]

## Preferences flags
[Any ⚠ or 🚫 flags from Phase 1h — or "None" if all clear]

## Fit assessment
Fit score: X/10 — [1-sentence rationale]

## ATS scores
Baseline: XX/100 → Optimized: XX/100 (+YY pts)
Top 3 keyword gaps: [keyword], [keyword], [keyword]

## Key CV changes made
- [change 1]
- [change 2]
- [change 3]

## Contacts
[Name, Title — Source — Confidence] or "Not identified — see 04-outreach.md for search guidance"

## Action checklist
- [ ] Review CV optimizations → 02-cv-optimization.md
- [ ] CV ready to send → {cv_name}.docx / {cv_name}.pdf
- [ ] Approve cover letter → 03-cover-letter.md (MD only — no DOCX/PDF)
- [ ] Confirm contacts + approve outreach → 04-outreach.md
- [ ] Fill any [METRIC NEEDED] placeholders before applying
- [ ] Apply via [channel / URL]

## Interview prep tip
[One concrete tip on what to emphasize for this specific company, based on the unspoken
pain points from Phase 1]

## Runtime
Total: {TOTAL_MIN}m {TOTAL_REM}s ({TOTAL_SECS}s) — see run.log for phase breakdown
```

After writing `00-kit-summary.md`, print the final terminal summary:

```
══════════════════════════════════════════════════════════
✓ Kit complete in {TOTAL_MIN}m {TOTAL_REM}s
  {Company} · {Role}
  Fit: X/10 · ATS: XX→XX (+YY pts) · Contacts: [N confirmed]
  CV: {cv_name}.docx + {cv_name}.pdf
  Output: {output_root}/{slug}/
══════════════════════════════════════════════════════════
```

---

## Hard rules

1. **No invented facts.** All CV bullets and cover letter claims must be traceable to the
   experience bank. If a metric isn't there, write `[METRIC NEEDED]`.
2. **No invented contacts.** Phase 4 produces only verified contacts. If none found, say so.
3. **No sending.** Outreach is always a draft. The approval gate in Phase 4 Part B is mandatory.
4. **Honest gaps.** Genuine gaps (not in experience bank) are flagged, not hidden.
   Resolvable gaps (vocabulary mismatch) get a framing bridge using verbatim JD language.
5. **Verbatim ATS keywords.** ATS systems do string matching — use exact JD phrasing, not synonyms.
6. **Respect exclusions.** If the company is on the exclusions list, abort immediately.
7. **Write progressively.** Save each output file as its phase completes.
