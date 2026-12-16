# Shanghai Port FC (SIPG) Club-Grade Technical R&D Report (v2.0)
## Part 3: Video-Indexed Micro-Phase Log & Technical Appendix

Prepared by: Tactical Analytics & R&D Portfolio (`TL-tactics`)  
Reference Date: December 15, 2026  
Machine-Readable Logs: `data/video_indexed_micro_phases.json`, `data/club_rnd_v2_validation_summary.json`

## 6. Video-Indexed Micro-Phase Sequence Log (Coaching, Scouting & Analytics)

The table below indexes 10 high-leverage sequences across Pohang Steelers 2-1 SIPG (2026-12-01) and the Suzhou 5-1 CFA Cup Final (2026-12-06). All body-orientation and spacing observations reflect broadcast-observable qualitative cues rather than optical tracking coordinates.

| Match & Official Min | Video Window | Phase Type & Spatial Zone | Body-Orientation & Rest-Defense Cue | Pressing Trigger & Outcome | Staff Action Tag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Pohang 18'** | 17:49-17:56 | 2nd-Phase Set-Piece Defense (Left Flank to 6yd Box) | Central CBs squared chest-to-ball with no shoulder scan; wide unpressed flank pocket | Missed trigger: Yang Xi tucked narrow, Wu Lei stayed high; 0-1 An Jae-joon | Coaching/Set-Piece: Assign weak-side corner-arc trap and blind-shoulder scan |
| **Pohang 23'** | 21:54-22:03 | Build-Up Turnover to 3v1 (Right Circle to Channel) | Closed-hip touchline-facing reception (Jean Claude); wide unguarded right channel | Nishiya jumped interior pass off closed hip; 0-2 An Jae-joon | Analytics/Recruitment: Avoid DM-to-RCB shoehorning against mid-block jumps |
| **Pohang 25'-26'** | 24:40-26:15 | Emergency Goal-Line & Box Recovery (6yd Box) | Late lateral recovery sprint; collapsed six-yard scramble | Post-turnover drop; Umidjan line clearance and Yan 1v1 save | Scouting/GK: Preserved +4 ACLE GD tiebreaker cushion |
| **Pohang 41'-48'** | 40:50-48:10 | Zone 14 Cover-Shadow Squeeze (Zone 14 / Half-Spaces) | Square or back-to-goal receptions facing compact 5-4-1; 61.4% own-half passes | Ki and Nishiya held passive cover-shadow screen; 3 yellows (41', 42', 48') | Coaching/Tactics: Use dual inside-10s (3-4-2-1) to break Zone 14 cover shadows |
| **Pohang 46'-66'** | 46:00-66:30 | Single-Pivot Stabilization (Central Pivot to R Touchline) | Open-hip forward pivot orientation (Zhang Yuan) behind ball-side #8 | 62' Vital 22-yard shot (first SOT); 66' Grau late box-arrival | Coaching/Load: Zhang Yuan anchor + Grau ACLE-only Box-8 profile |
| **Pohang 78'-90+1'** | 77:40-90:55 | Late Turnover vs Half-Space Cutback (Circle to R Box) | Open interior reception by Liu Zhurun (90+1'); 78' Campos central turnover | 78' Yan save; 90+1' Liu pinned 2 CBs to assist 1-2 Grau | Coaching/Video: 90+1' triangle previewed Suzhou 3-4-2-1 blueprint |
| **Suzhou 14'** | 13:35-14:05 | Box-Midfield Overload (R Byline to Far-Post LHS) | Open-hip overlap by Yang Xi; full-width stretch opened gaps across Yunnan back-4 | Liu Zhurun byline drive + Yang Xi overlap to 1-0 Li Shuai | Coaching/Game Model: Width-to-half-space overload benchmark |
| **Suzhou 31'-32'** | 30:45-32:10 | Yellow-Card Shadow Collapse (Zone 14 to Central Channel) | Head-up open Zone 14 posture (Vital); back-3 + double-pivot locked behind | 31' Xu Xin yellow forced passive step-off gap at 32' to 3-0 Liu Zhurun | Analytics/Tactics: Target booked opposing #6 within 60s via Zone 14 |
| **Suzhou 2H (4-1)** | 2H (exact minute unverified on broadcast log) | Two-Pass Vertical Counter (Center Circle to Open LHS) | Open half-turn in center circle (Leonardo); open grass behind high Yunnan line | Leonardo dragged CB out and split lane to 4-1 Ampem | Scouting/Recruitment: Validates Ampem's top transition-speed profile |
| **Suzhou 80'-81'** | 79:40-80:30 | Back-to-Goal Pin & Lay-Off (Penalty Spot to Box Lane) | Shielded back-to-goal pin absorbing two CBs (Wu Lei, 78' sub) | Absorbed contact rather than forcing turn to 5-1 Liu Zhurun | Load/Sports Science: 35yo Wu Lei 78' closer template for Feb 2027 |

## 7. Reproducible Codebase Architecture & Data Dictionary

All quantitative metrics in Parts 1-3 are generated deterministically from three standalone Python scripts and verified via `tests/verify_all.py`:

| File Path | Format | Role & Deterministic Output |
| :--- | :---: | :--- |
| `src/01_possession_regime_elasticity.py` | `.py` | Computes Sterility Delta, circulation cost, LOOCV RMSE (0.1637), and 2,000-iter bootstrap 95% CIs. |
| `src/02_bernoulli_and_acle_mc_simulator.py` | `.py` | Runs 20,000-trial Pohang Bernoulli simulation (75.07% / 17.01% / 7.92%) and 50,000-trial ACLE MC (94.42% Top-8). |
| `src/03_muscat_3421_fit_matrix.py` | `.py` | Scores 16 players across 4 Muscat 3-4-2-1 roles, runs weight-sensitivity checks, and exports `quota_decision_summary`. |
| `data/sipg_acle_md1_md6_and_cup_telemetry.csv` | `.csv` | Raw 9-match telemetry CSV (stored raw so `3-4-3` is never coerced into a date). |
| `data/pohang_vs_sipg_shot_npxg_model.csv` | `.csv` | 22-shot event-matched npxG reconstruction table (2.22 vs 0.72 npxG). |
| `data/muscat_3421_recruitment_fit_matrix.csv` | `.csv` | 16-player analyst-rubric attribute and weighted role-fit matrix. |
| `data/video_indexed_micro_phases.json` | `.json` | 10-sequence broadcast-observable video log (Pohang 1-2 & Suzhou 5-1). |
| `data/club_rnd_v2_validation_summary.json` | `.json` | Consolidated validation, calibration, and sensitivity JSON output. |
| `tests/verify_all.py` | `.py` | Executes all 3 scripts, rebuilds consolidated JSON, and asserts zero code-to-text/JSON drift. |
