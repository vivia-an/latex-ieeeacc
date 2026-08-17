# Admission Ledger — IEEE Access Manuscript

Target journal: **IEEE Access** (fast peer review; Gold OA APC).

This repository is **standalone** (not inside `Ubi_Data_Service`). It is intended for:

1. GitHub hosting
2. Overleaf sync (GitHub / Git bridge)

## Build locally

```bash
# regenerate vector figures
python3 scripts/generate_figures.py

# compile (tectonic or pdflatex)
tectonic main.tex
# or: pdflatex main.tex && bibtex main && pdflatex main.tex && pdflatex main.tex
```

## Overleaf sync

1. Push this repo to GitHub.
2. Overleaf → New Project → Import from GitHub → select this repo.
3. Set main document to `main.tex`.
4. Later: Overleaf Menu → Git → Pull/Push, or keep GitHub as source of truth.

## Layout

| Path | Role |
|------|------|
| `main.tex` | Full first draft (IEEEtran) |
| `refs.bib` | Bibliography |
| `figures/*.pdf` | Claim-linked figures (matplotlib → PDF) |
| `scripts/generate_figures.py` | Figure generator |
| `JOURNAL.md` | Venue rationale |

## Claims ↔ figures

| Claim | Figure |
|-------|--------|
| Architecture | `fig1_architecture.pdf` |
| Ledger FSM | `fig2_admission_fsm.pdf` |
| Status plane | `fig3_status_plane.pdf` |
| Queue / resume | `fig4_queue_and_resume.pdf` |
| Consistency | `fig5_status_consistency.pdf` |
| Incident | `fig6_incident_timeline.pdf` |
| Phase pipeline | `fig7_phase_pipeline.pdf` |

## Author TODO before submit

- [ ] Fill real author names / affiliations / emails
- [ ] Replace synthetic E1 curves with measured runs if available
- [ ] IEEE Access online template checklist (copyright, bios if required)
- [ ] Pay APC after acceptance (~USD 2160; member discounts may apply)
