# Shanghai Port FC (SIPG) Tactical R&D (TL-tactics)

Reproducible tactical analytics, game-model diagnostics, Monte Carlo qualification modeling, and recruitment-fit studies for Shanghai Port FC (SIPG), built strictly from public event telemetry and broadcast-observable video cues. Each match or tournament cycle lives as a self-contained study under `studies/` with its own reports, Python models, datasets, and automated verification suite.

Shared standards for data provenance, statistical calibration, and broadcast vs optical tracking boundaries are documented in `METHODOLOGY.md`.

## Quickstart

```bash
pip install -r requirements.txt
cd studies/2026-12_pohang_and_cup
python3 tests/verify_all.py
```

## Published Studies

| Study Folder | Scope & Fixtures | Key Models & Outputs | Report |
| :--- | :--- | :--- | :--- |
| `2026-12_pohang_and_cup` | 2026-27 ACLE (MD1-MD6), Pohang 2-1 SIPG (Dec 1), CFA Cup Final 5-1 (Dec 6), CFA Cup SF 2-0, CSL R19 @ Yuxi | Sterility Delta OLS/LOOCV, 20k Pohang Bernoulli & 50k ACLE MC, Muscat 3-4-2-1 16-player fit matrix, 10-cue video log | [Full 3-Part Report](studies/2026-12_pohang_and_cup/README.md) |

## Repository Structure

```text
sipg-tactical-rnd/
├── .gitignore
├── README.md
├── METHODOLOGY.md
├── requirements.txt
└── studies/
    └── 2026-12_pohang_and_cup/
        ├── README.md
        ├── reports/
        ├── src/
        ├── data/
        └── tests/
```
