# Shanghai Port FC (SIPG) Club-Grade Tactical R&D (v2.0)

Repository: `TL-tactics` (`Club_RnD_v2`)  
Scope: 2026-27 AFC Champions League Elite (MD1-MD6), Pohang Steelers 2-1 SIPG (Dec 1, 2026), 2026 CFA Cup Final vs Yunnan Yukun 5-1 (Dec 6, 2026), and 2026 CSL R19 @ Yuxi (Jul 17, 2026).

## Quickstart

```bash
pip install -r requirements.txt
python3 src/01_possession_regime_elasticity.py
python3 src/02_bernoulli_and_acle_mc_simulator.py
python3 src/03_muscat_3421_fit_matrix.py
python3 tests/verify_all.py
```

Running `tests/verify_all.py` executes all three analytical modules, regenerates the CSV/JSON outputs, and asserts zero code-to-text or JSON drift across the repository.

## Repository Map

```text
Club_RnD_v2/
├── README.md
├── METHODOLOGY.md
├── requirements.txt
├── reports/
│   ├── Part1_Game_Model_and_Video_Cues.md
│   ├── Part2_Recruitment_Fit_and_Model_Validation.md
│   └── Part3_Video_MicroPhases_and_Appendix.md
├── src/
│   ├── 01_possession_regime_elasticity.py
│   ├── 02_bernoulli_and_acle_mc_simulator.py
│   └── 03_muscat_3421_fit_matrix.py
├── data/
│   ├── sipg_acle_md1_md6_and_cup_telemetry.csv
│   ├── pohang_vs_sipg_shot_npxg_model.csv
│   ├── muscat_3421_recruitment_fit_matrix.csv
│   ├── video_indexed_micro_phases.json
│   └── club_rnd_v2_validation_summary.json
└── tests/
    └── verify_all.py
```

## Data Provenance Disclaimer

1. Match-level telemetry (`sipg_acle_md1_md6_and_cup_telemetry.csv`) is compiled from published Opta, FotMob, Sofascore, and Flashscore match records.
2. Shot-level inputs (`pohang_vs_sipg_shot_npxg_model.csv`) are event-matched reconstructions calibrated to published match totals (2.22 vs 0.72 npxG, 6 vs 0 Opta Big Chances, 9/4 vs 4/5 in/out-of-box splits), not raw optical `(x, y)` coordinates.
3. Player fit scores (`muscat_3421_recruitment_fit_matrix.csv`) use analyst-scored rubric baselines (0-100) anchored to 2026 season percentiles and observed positional roles, not raw Opta composite feeds.
4. Video cues (`video_indexed_micro_phases.json`) are derived from broadcast footage and official highlights; no optical tracking feed is available, so spatial and body-orientation observations are stated qualitatively.
