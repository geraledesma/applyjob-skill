# /applyjob — Pipeline Diagram

```mermaid
flowchart TD
    subgraph ENTRY["Puntos de entrada"]
        FULL(["/applyjob"])
        JD_CMD(["/applyjob jd"])
        CV_CMD(["/applyjob cv"])
        COV_CMD(["/applyjob cover"])
        OUT_CMD(["/applyjob outreach"])
    end

    FULL --> S0
    JD_CMD --> P1
    CV_CMD --> P2
    COV_CMD --> P3
    OUT_CMD --> P4

    S0["Step 0 — Recolectar inputs\nJD · Ángulo personal (opcional)"] --> S05

    S05["Step 0.5 — Preflight\nLeer USER_CONFIG.md\nVerificar archivos requeridos\nCrear session folder + run.log"] --> PF{¿Archivos OK?}

    PF -- No --> ABORT1(["❌ Abort\narchivo faltante"])
    PF -- Yes --> REFS

    REFS["📚 CV Writing Standards\nbakeadas en SKILL.md\n─────────────────\nformato · verbos · bullet structure\nOptional: references/*.md\ncv-golden-rules · harvard · stanford"] --> P1

    REFS -.->|"verbos · métricas · formato"| P2

    P1["Phase 1 — JD Analysis\n1a Role snapshot · 1b ATS keywords 10-15\n1c Top 3 responsabilidades · 1d Pain points\n1e Success metric a 6 meses · 1f Semantic concepts\n1g Fit assessment + score X/10 · 1h Preferences check"] --> EX{¿Exclusión\nmatch?}

    EX -- Sí --> ABORT2(["🚫 Abort\nempresa en lista de exclusiones"])
    EX -- No --> F1[/"📄 01-jd-analysis.md"/]
    F1 --> P2

    P2["Phase 2 — CV Optimization\n2a ATS baseline score · 2b Bullet optimization\n2c Tagline · 2d ATS score optimizado\n2e DOCX patch via patch_cv.py + PDF export"] --> F2[/"📄 02-cv-optimization.md\n📎 {cv_name}.docx · 📎 {cv_name}.pdf"/]
    F2 --> P3

    P3["Phase 3 — Cover Letter\nHook con dato investigado · Body 1 logro reciente\nBody 2 logro previo + bridge · Closing UVP + why now\nCTA · Critique note 3-5 bullets"] --> F3[/"📄 03-cover-letter.md"/]
    F3 --> P4

    P4["Phase 4 — Contacts & Outreach\nA: Research de contactos confirmados únicamente\nB: LinkedIn msg ≤300 chars + Email draft\n⚠ Approval gate — nunca enviar sin aprobación"] --> F4[/"📄 04-outreach.md"/]
    F4 --> P5

    P5["Phase 5 — Kit Summary\nFit score · ATS delta · Preference flags\nAction checklist · Interview tip · Runtime total"] --> F5[/"📄 00-kit-summary.md\n📋 run.log finalizado"/]
    F5 --> DONE(["✓ Terminal summary impreso"])
```
