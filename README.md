# Nanobody Cyclic Peptide Research Toolkit

![workflow](assets/workflow.svg)

A research-style Python toolkit inspired by my MSc thesis:

**Grafting-based design of cyclic peptides from nanobodies for the molecular recognition of protein targets**

This repository demonstrates a reproducible structural-biology workflow for nanobody-derived cyclic peptide design using real thesis case studies.

## Real thesis case studies

| Case | Structure file | CDR3 region | CDR3-derived sequence | Target chain | Interface contacts ≤5 Å | BSA proxy |
|---|---|---|---|---|---:|---:|
| 1MEL | 1MEL_CDR3_99_109_full_antigen.pdb | A:99-109 | DSTIYASYYEC | L | 47 | 78 |
| 2I26 | 2I26_CDR3_88_93_full_antigen.pdb | N:88-93 | RYGSYD | L | 37 | 65 |
| 4U3X | 4U3X_for_PISA.pdb | A:87-96 | NA | B | 47 | 77 |

## Key features

- CDR3 detection by residue numbering
- CDR extraction from nanobody structures
- Nanobody–target interface analysis
- Residue distance calculation
- Hydrogen bond / salt bridge / hydrophobic contact prediction
- Approximate BSA proxy scoring
- Cyclic peptide candidate generation
- AlphaFold model organization
- PyMOL script generation
- ChimeraX script generation
- HTML report generation

## Repository structure

```text
src/ncp_design/              Python package
examples/1MEL/               Thesis case study 1
examples/2I26/               Thesis case study 2
examples/4U3X/               Thesis case study 3
docs/                        Documentation
tests/                       Unit tests
.github/workflows/           GitHub Actions test workflow
```

## Quick start

```bash
python -m pip install -e .
```

Analyze a case-study structure:

```bash
python -m ncp_design.cli analyze examples/1MEL/original/1MEL_CDR3_99_109_full_antigen.pdb
```

Detect CDR3:

```bash
python -m ncp_design.cli cdr3-detect examples/1MEL/original/1MEL_CDR3_99_109_full_antigen.pdb --chain N --start 99 --end 109
```

Run interface analysis:

```bash
python -m ncp_design.cli interface examples/1MEL/original/1MEL_CDR3_99_109_full_antigen.pdb --nanobody-chain N --antigen-chain L --cutoff 5
```

Generate an HTML report:

```bash
python -m ncp_design.cli html-report examples/1MEL/original/1MEL_CDR3_99_109_full_antigen.pdb --case 1MEL --chain-a N --chain-b L --out examples/1MEL/results/1MEL_report.html
```

## Scientific note

This toolkit is intentionally transparent and conservative. It does **not** replace PyMOL, ChimeraX, Rosetta, AlphaFold, AutoDock/Vina, PISA, FreeSASA, or molecular dynamics software.

The BSA calculation is a simple proxy score for ranking and demonstration; true solvent-accessible buried surface area should be calculated with validated structural biology tools.

## Suggested CV sentence

> Developed a Python-based structural biology toolkit from my MSc thesis to automate CDR3 extraction, nanobody–target interface analysis, cyclic peptide candidate generation, visualization scripts, and HTML report generation.

## License

MIT
