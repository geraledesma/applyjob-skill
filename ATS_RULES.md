# ATS Optimization Rules

This rulebook defines how to optimize a CV for ATS (Applicant Tracking System) passage while maintaining honesty and impact. These rules are applied in Stage 3 of the skill's workflow, after content selection but before DOCX generation.

---

## 1. Keyword Rules

### Rule 1.1: Hard-Requirement Keyword Placement
**Every hard-requirement keyword from the JD must appear at least once in the final CV**, either in a bullet, tagline, or skills section.

- Hard requirements = skills/tools/certs explicitly stated as "required" or "must have"
- Placement method: Prefer verbatim phrasing (ATS does string matching, not semantic matching)
- Example: If JD says "portfolio governance," rewrite bullets to use that exact phrase, not "portfolio management" or "governance workflows"

### Rule 1.2: Verbatim Keyword Matching
When a JD uses domain-specific terminology, use the exact phrase in the CV.

| JD Phrasing | Experience Bank Phrasing | CV Rewrite |
|---|---|---|
| "multi-asset risk management" | "risk and return analysis across equities and fixed income" | "multi-asset risk management across equities and fixed income" |
| "portfolio construction" | "building institutional portfolios" | "portfolio construction for institutional mandates" |
| "factor investing" | "leveraging factor models" | "factor investing and multi-factor models" |

### Rule 1.3: Keyword Density Cap
**No keyword should appear more than 3 times** in the CV (across all sections).

- Count includes tagline, all bullets, and skills section
- Exceeding 3 appearances triggers ATS stuffing detection
- If a keyword is critical, distribute across sections: once in tagline, once in a bullet, once in skills

### Rule 1.4: Soft Keyword Insertion
**Soft keywords** (preferred vocabulary, methodologies, industry jargon) should appear naturally in bullets and skills, not forced.

- Example: JD emphasizes "institutional client coverage" → Include this in bullets about client roles, not in skills
- Natural placement beats forced insertion

---

## 2. Verb Rules

### Rule 2.1: Strong Action Verbs Required
All bullets must open with a strong, active verb. **Weak openers are prohibited as the first word.**

**Strong verbs** (use these):
```
Led, Built, Designed, Delivered, Launched, Managed, Developed, Presented, 
Drove, Reduced, Improved, Established, Orchestrated, Executed, Structured, 
Optimized, Scaled, Governed, Implemented, Administered
```

**Weak verbs** (prohibited as openers):
```
Responsible for, Helped, Assisted, Supported, Contributed to, Involved in, 
Worked on, Participated in, Oversaw (use "Led" or "Managed" instead)
```

### Rule 2.2: Weak Verbs in Mid-Sentence (Allowed)
Weak verbs are allowed after the opening phrase.

**Good:**
- "Led client roadshows, supported by research analysts and product specialists"
- "Managed portfolio construction; assisted the CRO with risk reviews"

**Bad:**
- "Assisted in building the portfolio construction framework"
- "Helped deliver client presentations"

### Rule 2.3: Tense Rules
- **Past roles**: Past tense only ("Led", "Built", "Designed")
- **Current role**: Present tense for ongoing responsibilities ("Lead", "Build", "Design")
- **Completed projects within a current role**: Past tense ("Built the framework that now powers...")
- **Do NOT mix tenses within a single bullet**

**Good:**
- "Lead quarterly portfolio reviews for institutional clients" (current, present tense)
- "Built and maintained Python automation for multi-asset risk analytics" (past role, past tense)
- "Led the architecture redesign (completed Jun 2024), which improved system latency by 40%" (current role, mixed but justified)

**Bad:**
- "Lead 100+ institutional mandates and built the portfolio construction framework" (present + past in same bullet)

### Rule 2.4: Passive Voice Prohibition
**No passive voice as the opening structure of a bullet.**

**Bad:**
- "Was responsible for designing the portfolio construction methodology"
- "Risk models were developed by the analytics team"

**Good:**
- "Designed the portfolio construction methodology used across 100+ institutional mandates"
- "Developed risk models for multi-asset portfolio optimization"

---

## 3. Quantification Rules

### Rule 3.1: Minimum Quantification Per Role
**Every role must have at least one quantified bullet.** A quantified bullet contains a number, scale, percentage, timeframe, or named client.

**Good quantification:**
```
- 100+ index portfolios
- $500M+ in client assets
- 900+ institutional mandates
- 15-person team
- 40% latency reduction
- 1,000+ equity indexes
- Named clients: Franklin Templeton, Invesco, General Motors
- Quarterly rebalancing cycles
```

**Poor quantification (avoid):**
```
- "Many portfolios" → Rewrite to "100+ institutional mandates"
- "Significant clients" → Rewrite to "global institutional clients including Franklin Templeton, Invesco"
- "Large Python ecosystem" → Rewrite to "100+ daily automated reports"
```

### Rule 3.2: Preserve Exact Figures from Experience Bank
If the experience bank already contains quantified bullets, **do not estimate or generalize**. Use the exact figure.

**Good:**
- Experience bank: "900+ institutional mandates"
- CV: "Managed portfolio construction and governance for 900+ institutional mandates"

**Bad:**
- Experience bank: "900+ institutional mandates"
- CV: "Managed portfolio construction for many institutional clients"

### Rule 3.3: Infer Quantification from Context
If the experience bank has an unquantified bullet but the company/role implies scale, you may add conservative quantification if verifiable.

**Example:**
- Experience bank: "Governed index rebalancing cycles"
- If MSCI IRD manages 1000+ indexes, CV: "Governed quarterly rebalancing cycles across 1,000+ index methodologies"
- **Only if this scale is documented in the experience bank or is public knowledge**

---

## 4. Section Naming Rules

### Rule 4.1: ATS-Standard Section Labels (English)

| Use This | Not This | Reason |
|---|---|---|
| Professional Experience | Work History, Experience, Career | ATS parsers recognize "Professional Experience" |
| Education | Academic Background, Schooling | Standard ATS label |
| Certifications | Credentials, Licenses, Certifications & Licenses | Use singular or specific term |
| Languages & Technical Skills | Competencies, Skills, Technical Proficiencies | "Technical Skills" alone is vague; include Languages if multilingual |
| Projects | Personal Projects, Side Projects | Optional; include only if JD values them |
| Speaking Engagements | Conferences, Talks, Publications | Optional; include only if JD values them |

### Rule 4.2: ATS-Standard Section Labels (Spanish)

| Use This (ES) | Not This (ES) | English Equivalent |
|---|---|---|
| Experiencia Profesional | Historial Laboral, Experiencia | Professional Experience |
| Educación | Formación Académica, Estudios | Education |
| Certificaciones | Credenciales, Licencias | Certifications |
| Idiomas y Habilidades Técnicas | Competencias, Habilidades | Languages & Technical Skills |
| Proyectos | Proyectos Personales | Projects |
| Conferencias y Presentaciones | Charlas, Publicaciones | Speaking Engagements |

### Rule 4.3: Consistency Within CV
Do not mix naming conventions. If the CV is in English, all section labels must be English. If it's in Spanish, all must be Spanish.

---

## 5. ATS Anti-Patterns (Formatting)

### Rule 5.1: No Nested Tables or Complex Structures in Bullets
ATS systems cannot parse tables embedded within bullet points. Never use a mini-table as a bullet.

**Bad:**
```
- Key metrics:
  | Metric | Value |
  | AVG Return | 12% |
```

**Good:**
```
- Delivered 12% average returns across 100+ institutional mandates with 40% outperformance vs. benchmark
```

### Rule 5.2: Limited Special Characters
Allowed in bullets:
- Em dash (`–`) as bullet prefix
- Commas, periods, parentheses
- Forward slash (/) for alternatives: "Python/SQL expertise"
- Ampersand (&) only if part of official name: "M&A advisory"
- Middle dot (·) as separator in skills section only

**Avoid:**
- Asterisks (*) as emphasis — use bold formatting in DOCX instead
- Multiple exclamation marks
- Emoticons or symbols other than above
- Unusual Unicode characters

### Rule 5.3: One Sentence Per Bullet (Max Two Short Sentences)
Long, rambling bullets are hard for both ATS and human readers.

**Good:**
- "Led portfolio construction and risk governance for 900+ institutional mandates"
- "Built Python automation for index rebalancing; reduced manual processing time by 60%"

**Bad:**
- "In my role at MSCI, I worked on portfolio construction and also handled governance tasks for many institutional clients across different asset classes and geographies, which was a complex and multifaceted responsibility that required strong attention to detail and collaboration with many teams"

### Rule 5.4: Acronyms: Full Form on First Use (If JD Spells It Out)
If the JD spells out an acronym, do the same in the CV. If the JD uses only the acronym, use only the acronym.

**Rule:** Match the JD's usage preference.

**Example:**
- JD says "Value at Risk (VaR)" → CV: "Value at Risk (VaR) models"
- JD says "VaR metrics" → CV: "VaR metrics"

---

## 6. Gap Reporting

### Rule 6.1: ATS Gap Report Format

**Print to stdout before DOCX generation:**

```
╔════════════════════════════════════════════════════════╗
║              ATS GAP ANALYSIS                          ║
╚════════════════════════════════════════════════════════╝

KEYWORDS PLACED:
  ✓ portfolio governance
  ✓ multi-asset risk management
  ✓ Python
  ✓ institutional clients
  ✓ quantitative finance

KEYWORDS MISSING (gaps):
  ✗ Bloomberg Terminal — Not in experience bank (genuine gap)
  ✗ CFA Charter — Not held (genuine gap)

QUANTIFICATION AUDIT:
  ✓ 4/4 Professional Experience roles have ≥1 quantified bullet
  ✓ Education and Certifications: N/A (no quantification expected)

VERB AUDIT:
  ✓ All bullets open with strong action verbs
  ✓ No passive-voice openers detected

SECTION COVERAGE:
  → Professional Experience  (Page 1)
  → Education               (Page 2)
  → Certifications          (Page 2)
  → Languages & Technical Skills (Page 2)

TAGLINE ANALYSIS:
  • Length: 4 lines (within 5-line limit ✓)
  • JD keywords embedded: 3 (strong alignment)

SPECIAL NOTES:
  ⚠  "Projects" section excluded due to page-limit constraint
     (included 3 key experience bullets instead)

══════════════════════════════════════════════════════════
Generating DOCX...
```

### Rule 6.2: Genuine vs. Resolvable Gaps
- **Genuine gap**: JD requires something not in your experience bank (e.g., "5+ years of Snowflake experience" but you've never used Snowflake)
  - Flag in report; consider whether you can honestly disclose it or need to find a different role
- **Resolvable gap**: JD uses phrasing you haven't used, but you have the underlying skill
  - Example: JD says "portfolio governance" but experience bank says "portfolio construction and management" → Reframe to match JD phrasing; no gap flagged

---

## 7. Honest Framing Rules

### Rule 7.1: Never Claim Ownership of Work You Didn't Do
If the experience bank says "(passive observer role)" or "(co-owned with 2 others)," respect that in the CV.

**Good:**
- Experience bank: "Evaluated AI asset classification system (passive observer, supervised by research lead)"
- CV: "Evaluated AI-driven asset classification systems and interpretability standards in portfolio construction workflows"

**Bad:**
- Experience bank: "Evaluated... (passive observer)"
- CV: "Developed AI asset classification frameworks"

### Rule 7.2: Scope Honesty
Do not generalize scope beyond what the experience bank states.

**Good:**
- Experience bank: "Led quarterly portfolio reviews with 3 major Afore clients"
- CV: "Conducted quarterly portfolio reviews for institutional clients"

**Bad:**
- Experience bank: "Led quarterly portfolio reviews with 3 major Afore clients"
- CV: "Managed institutional client relationships across Mexico and Latin America"

### Rule 7.3: Dates and Tenure Honesty
Use exact dates from experience bank. Do not round or generalize.

**Good:** "Jan 2022 – Nov 2025" (from experience bank)
**Bad:** "2022–2026" (inaccurate)

---

## 8. Application: When ATS Rules Conflict with Brevity

**Priority order:**
1. Honesty (Rule 7) — never compromise
2. Quantification (Rule 3) — required per role
3. Keyword placement (Rule 1) — required for hard keywords
4. Verb strength (Rule 2) — required for openers
5. Formatting (Rule 5) — required for ATS parsing
6. Elaboration/tone — negotiable; cut to fit page limit if needed

**Example:** If page limit forces a choice between including a quantified bullet or a softer competency bullet, keep the quantified bullet.

---

## 9. Testing the ATS Output

After applying all rules, verify:

- ✓ Every hard JD keyword appears ≥1 time
- ✓ No keyword appears >3 times
- ✓ Every role has ≥1 quantified bullet
- ✓ All bullet openers are strong verbs
- ✓ No passive-voice openers
- ✓ Section labels are ATS-standard
- ✓ No nested tables in bullets
- ✓ No weak verbs as opening words
- ✓ Dates are exact (not rounded)
- ✓ Tone is honest (no overclaiming)

If all checks pass, the CV is ATS-optimized and ready for generation.
