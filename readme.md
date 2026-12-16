# Shanghai Port FC (SIPG) Club-Grade Tactical R&D (v2.0)

Repository: `TL-tactics` (`sipg-tactical-rnd`)\
Scope: 2026-27 AFC Champions League Elite (MD1-MD6), Pohang Steelers 2-1 SIPG (Dec 1, 2026), 2026 CFA Cup Final vs Yunnan Yukun 5-1 (Dec 6, 2026), 2026 CFA Cup Semifinal vs Beijing Guoan 2-0, and 2026 CSL R19 @ Yuxi (Jul 17, 2026).\
Methodology: [METHODOLOGY.md](METHODOLOGY.md) | Standalone Reports: [Part 1](https://www.google.com/search?q=reports%2FPart1_Game_Model_and_Video_Cues.md) | [Part 2](https://www.google.com/search?q=reports%2FPart2_Recruitment_Fit_and_Model_Validation.md) | [Part 3](https://www.google.com/search?q=reports%2FPart3_Video_MicroPhases_and_Appendix.md)

## Quickstart

```bash
pip install -r requirements.txt
python3 src/01_possession_regime_elasticity.py
python3 src/02_bernoulli_and_acle_mc_simulator.py
python3 src/03_muscat_3421_fit_matrix.py
python3 tests/verify_all.py
```

Running [verify_all.py](https://www.google.com/search?q=tests%2Fverify_all.py) executes all three analytical modules, regenerates the CSV/JSON outputs, and asserts zero code-to-text or JSON drift across the repository.

## Repository Map

```text
sipg-tactical-rnd/
├── .gitignore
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

1. Match-level telemetry ([sipg_acle_md1_md6_and_cup_telemetry.csv](https://www.google.com/search?q=data%2Fsipg_acle_md1_md6_and_cup_telemetry.csv)) is compiled from published Opta, FotMob, Sofascore, and Flashscore match records.
2. Shot-level inputs ([pohang_vs_sipg_shot_npxg_model.csv](https://www.google.com/search?q=data%2Fpohang_vs_sipg_shot_npxg_model.csv)) are event-matched reconstructions calibrated to published match totals (2.22 vs 0.72 npxG, 6 vs 0 Opta Big Chances, 9/4 vs 4/5 in/out-of-box splits), not raw optical `(x, y)` coordinates.
3. Player fit scores ([muscat_3421_recruitment_fit_matrix.csv](https://www.google.com/search?q=data%2Fmuscat_3421_recruitment_fit_matrix.csv)) use analyst-scored rubric baselines (0-100) anchored to 2026 season percentiles and observed positional roles, not raw Opta composite feeds.
4. Video cues ([video_indexed_micro_phases.json](https://www.google.com/search?q=data%2Fvideo_indexed_micro_phases.json)) are derived from broadcast footage and official highlights; no optical tracking feed is available, so spatial and body-orientation observations are stated qualitatively.

## Table of Contents

* [Part 1: Game-Model Decision Tools & Broadcast Video Cues](#part-1-game-model-decision-tools--broadcast-video-cues)
  * [Executive Brief](#executive-brief)
  * [1. Possession-Regime Split & The Sterility Delta](#1-possession-regime-split--the-sterility-delta)
  * [2. Actionable Game-Model Decision Tools](#2-actionable-game-model-decision-tools)
  * [3. Broadcast Biomechanics & The 120-Hour Controlled Comparison](#3-broadcast-biomechanics--the-120-hour-controlled-comparison)
* [Part 2: Muscat 3-4-2-1 Recruitment Fit Matrix & Out-of-Sample Model Validation](#part-2-muscat-3-4-2-1-recruitment-fit-matrix--out-of-sample-model-validation)
  * [4. Muscat 3-4-2-1 Player Replacement & Recruitment Fit Matrix](#4-muscat-3-4-2-1-player-replacement--recruitment-fit-matrix)
  * [5. Out-of-Sample Model Validation, Calibration & Limitations](#5-out-of-sample-model-validation-calibration--limitations)
* [Part 3: Video-Indexed Micro-Phase Log & Technical Appendix](#part-3-video-indexed-micro-phase-log--technical-appendix)
  * [6. Video-Indexed Micro-Phase Sequence Log (Coaching, Scouting & Analytics)](#6-video-indexed-micro-phase-sequence-log-coaching-scouting--analytics)
  * [7. Reproducible Codebase Architecture & Data Dictionary](#7-reproducible-codebase-architecture--data-dictionary)

## Part 1: Game-Model Decision Tools & Broadcast Video Cues

Prepared by: Tactical Analytics & R&D Portfolio (`TL-tactics`)\
Reference Date: December 15, 2026\
Scope: 2026-27 AFC Champions League Elite (MD1-MD6), 2026 CFA Cup Final (Suzhou 5-1), 2026 CFA Cup Semifinal (Guoan 2-0), and 2026 CSL R19 (Yuxi 2-2)

## Executive Brief

Shanghai Port FC's (SIPG) late-2026 schedule produced a sharp five-day tactical contrast. On December 1, SIPG lost 1-2 away at Pohang Steelers despite holding 60% possession (0 Opta Big Chances, 0.72 npxG). Five days later in Suzhou, the same coaching staff and core squad defeated Yunnan Yukun 5-1 in the CFA Cup Final on 57% possession (7 Big Chances, 3.84 xG). Across MD1-MD6 of the 2026-27 ACLE league phase, SIPG scored 17 goals and conceded 13 (3W-1D-2L, 10 points, +4 GD, 0 clean sheets).

Part 1 isolates the spatial and body-orientation cues separating SIPG's productive transition matches from its high-possession stalemates, translating those patterns into touchline and training-ground decision rules.

## 1. Possession-Regime Split & The Sterility Delta

Across MD1-MD6 of the 2026-27 ACLE, SIPG's attacking efficiency did not scale with ball possession. We define the Sterility Delta as:

`Sterility Delta (pp) = Possession (%) - Box-Touch Share (%)`

where `Box-Touch Share = SIPG Box Touches / (SIPG Box Touches + Opponent Box Touches) * 100`. Grouping the six continental matches by possession tier reveals a stark performance split between matches at or below 55.0% possession and matches at or above 60.0% possession:

| Regime | Matches (n) | Record & Points | Avg Poss. | Total Passes | Box Touches | Passes / Box Touch | Passes / Goal | Big Chances | Avg Sterility Delta |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **<= 55.0% Vertical Transition** | 3 (MD1, MD4, MD5) | 3W-0D-0L (9/9 pts) | 51.67% | 1,480 | 67 | 22.09 | 113.85 | 13 | \-2.77 pp |
| **>= 60.0% Sterility Trap** | 3 (MD2, MD3, MD6) | 0W-1D-2L (1/9 pts) | 63.00% | 1,654 | 60 | 27.57 | 413.50 | 6 | +16.10 pp |

Moving from the <= 55.0% regime into the >= 60.0% regime inflated SIPG's circulation cost from 113.85 passes per goal to 413.50 passes per goal (a 3.63x increase), while points per match dropped from 3.00 to 0.33.

Against K League 1 mid-blocks (Daejeon Hana Citizen on MD2, 64% possession, 1-1; Pohang Steelers on MD6, 60% possession, 1-2), SIPG averaged 62.0% possession and completed 919 of 1,084 passes. Yet Sterility Delta climbed to +18.6 pp against Daejeon (exact: +18.55 pp) and +18.3 pp at Pohang (exact: +18.33 pp), with 61.4% of accurate passes in Pohang (261 of 425) occurring inside SIPG's own half.

## 2. Actionable Game-Model Decision Tools

Because proprietary optical tracking is unavailable for these fixtures, the decision rules below rely strictly on event-feed thresholds and broadcast-observable spatial cues.

| Tactical Dimension | Green-Zone Target | Red-Flag Trigger | Live Staff / Pitch Action |
| :--- | :--- | :--- | :--- |
| **Own-Half Pass Share** | At or below 45% of accurate passes in own half (Suzhou: 39.5%) | Above 55% own-half pass share by 25' (Pohang: 61.4%) | Drop one Inside-10 (Liu Zhurun or Vital) into the half-space pocket to break central cover shadows. |
| **Circulation Cost** | At or below 22.0 passes per box touch (Suzhou: 10.30) | Above 28.0 passes per box touch (Pohang: 33.53; Daejeon: 38.73) | Break U-shaped circulation with direct diagonal progression behind the opposing wing-back. |
| **Sterility Delta** | At or below +5.0 pp | Above +15.0 pp sustained through 30' (Pohang: +18.3 pp) | Shift flat 3-4-3 front three into 3-4-2-1 box midfield; push wing-backs onto the opposing last line. |
| **Rest-Defense Band** | Compact 3+2 or 2+3 central shield behind ball | Single-CB isolation with wide unguarded channel void (Pohang 23') | Anchor a natural #6 (Zhang Yuan or Jean-Claude in DM) behind the advancing #8 (Vital or Melendo). |
| **2nd-Phase Set-Piece Edge** | Weak-side wing-back closes corner-arc rebounder immediately | Wide unpressed flank pocket after clearance (Pohang 18') | Assign ball-far #10 or #8 to sprint-close the corner-arc receiver before cross delivery. |
| **Booked-Pivot Exploit** | Immediate Zone 14 vertical feed after opposing #6 caution | Failure to test booked #6 in central corridor | Instruct Vital and Melendo to receive head-up in Zone 14 and trigger blind-side runs (Suzhou 32'). |

## 3. Broadcast Biomechanics & The 120-Hour Controlled Comparison

### 3.1 Closed-Hip Reception Vulnerability (Pohang 21:54-22:03, Goal 2)

Broadcast footage of Pohang's second goal illustrates the structural risk of deploying central defensive midfielder Kodjo Jean-Claude (5.2 FotMob rating) as an emergency right centre-back in a high line. Specialist outside centre-backs (Tyias Browning, Umidjan Yusup, Wei Zhen) typically drop half a step before receiving a square pass so their hips open downfield, keeping both the touchline wing-back and the interior pivot in peripheral view. At 21:54, Jean-Claude stepped toward the ball with a closed, touchline-facing hip posture and no forward sightline. Pohang midfielder Kento Nishiya read the closed body shape, stepped out of the flat four to intercept the interior pass, and triggered a 3v1 break down the unguarded right defensive channel.

### 3.2 Weak-Side Blind-Shoulder Failure (Pohang 17:49-17:56, Goal 1)

Five minutes earlier (17:49), after a second-phase set-piece clearance, six SIPG defenders collapsed toward the penalty spot while RWB Yang Xi tucked narrow, leaving Wanderson unpressed in a wide left-flank pocket. At 17:53, Jeon Min-kwang attacked LWB Li Shuai's blind shoulder at the far post while central defenders Wei Zhen and Umidjan squared their chests toward the ball without scanning behind them, allowing An Jae-joon to head home unmarked.

### 3.3 The 120-Hour Controlled Comparison (Dec 1 Pohang vs Dec 6 Suzhou)

| Controlled Dimension (120h Apart) | Dec 1: Pohang 2-1 SIPG (ACLE MD6) | Dec 6: SIPG 5-1 Yunnan (CFA Cup Final) | Structural Shift |
| :--- | :---: | :---: | :--- |
| **Base Shape & Back Three** | Flat 3-4-3 (Jean Claude, Wei, Umidjan) | Box 3-4-2-1 (Wei, Browning, Umidjan) | Natural CBs restored open-hip progression and central sweep cover |
| **Zone 14 / Half-Space Engine** | Front 3 pinned 3v5; Zone 14 empty | Liu Zhurun (8.9) + Ampem (8.5) inside-10s | Unlocked Vital (9.0) and Melendo (8.5) vertical feeds |
| **Possession & Total Passes** | 60% (503 passes, 425 acc, 84%) | 57% (443 passes, 392 acc, 88%) | 60 fewer passes; +4 pp higher pass accuracy |
| **Own-Half vs Opp-Half Passes** | 261 Own (61.4%) / 164 Opp (38.6%) | 155 Own (39.5%) / 237 Opp (60.5%) | +21.9 pp territorial shift into opposition half |
| **Long-Ball Accuracy & Box Touches** | 55% long balls / 15 box touches | 73% long balls / 43 box touches | 33.53 to 10.30 passes per box touch (3.26x faster) |
| **Shots (In Box) & Big Chances** | 9 shots (4 in) / 0-6 Big Chances | 27 shots (19 in) / 7-0 Big Chances | +13 net Big Chance swing in five days |

## Part 2: Muscat 3-4-2-1 Recruitment Fit Matrix & Out-of-Sample Model Validation

Prepared by: Tactical Analytics & R&D Portfolio (`TL-tactics`)\
Reference Date: December 15, 2026\
Codebase Reference: [01_possession_regime_elasticity.py](https://www.google.com/search?q=src%2F01_possession_regime_elasticity.py), [02_bernoulli_and_acle_mc_simulator.py](https://www.google.com/search?q=src%2F02_bernoulli_and_acle_mc_simulator.py), [03_muscat_3421_fit_matrix.py](https://www.google.com/search?q=src%2F03_muscat_3421_fit_matrix.py)

## 4. Muscat 3-4-2-1 Player Replacement & Recruitment Fit Matrix

Using analyst-scored rubric baselines (0-100 scale) anchored to verified 2026 CSL, ACLE, and CFA Cup Final percentiles and observed match roles ([muscat_3421_recruitment_fit_matrix.csv](https://www.google.com/search?q=data%2Fmuscat_3421_recruitment_fit_matrix.csv)), 16 core squad and quota-relevant players are evaluated across five attributes: Progressive Passing (`Prog`), Open-Hip Build-Up (`OpenHip`), Defensive Duel & Aerial (`Duel/Air`), Half-Space Carry (`Carry`), and Transition Speed (`Speed`). Note that `Prog`, `OpenHip`, and `Carry` share ball-progression variance and are not statistically orthogonal.

Role-specific composite scores are defined as:

* Wide CB (Open-Hip Build & Recovery): `0.25*Prog + 0.35*OpenHip + 0.25*Duel/Air + 0.15*Speed`
* Double-8 Press-Resistant Pivot: `0.35*Prog + 0.30*OpenHip + 0.10*Duel/Air + 0.20*Carry + 0.05*Speed`
* Inside-10 Half-Space Creator: `0.15*Prog + 0.20*OpenHip + 0.40*Carry + 0.25*Speed`
* Wing-Back Valve: `0.20*Prog + 0.15*OpenHip + 0.20*Duel/Air + 0.20*Carry + 0.25*Speed`

### 4.1 Role-Fit Rankings & Sensitivity Verification

All rankings below are generated directly by [03_muscat_3421_fit_matrix.py](https://www.google.com/search?q=src%2F03_muscat_3421_fit_matrix.py). Under both equal-weight baselines and +0.10 primary-weight perturbations, the top-3 ordering in every role remains stable.

| Role Archetype | Rank 1 (Score) | Rank 2 (Score) | Rank 3 (Score) | Rank 4 & 5 / Misfit Alert |
| :--- | :--- | :--- | :--- | :--- |
| **Wide CB (Open-Hip)** | Tyias Browning (82.25) | Yang Xi (Alex) (80.80) | Umidjan Yusup (80.40) | Jaume Grau (76.25), Miguel Campos (74.85); Kodjo Jean-Claude drops to **64.85** (OpenHip = 41) |
| **Double-8 Pivot** | Mateus Vital (84.40) | Oscar Melendo (83.85) | Yang Xi (Alex) (81.25) | Jaume Grau (78.85, ACLE-only bridge), Liu Zhurun (77.25) |
| **Inside-10 Pocket** | Prince Ampem (89.10) | Yang Xi (Alex) (84.55) | Mateus Vital (84.40) | Gabrielzinho (84.35, post-injury variance), Oscar Melendo (83.85) |
| **Wing-Back Valve** | Yang Xi (Alex) (82.35) | Umidjan Yusup (77.10) | Liu Zhurun (76.75) | Li Shuai (76.25), Jaume Grau (76.15); Li Shuai carries far-post aerial exposure |

* Positional Misfit Quantification: Deploying Kodjo Jean-Claude (a natural #6 destroyer) as Wide RCB in Pohang dropped his Wide-CB fit score to 64.85 (15.55 points behind Umidjan Yusup) and resulted in a 5.2 FotMob rating.
* 2027 Foreign-Quota Trade-Off (5 CSL Slots vs Unlimited ACLE): With Leonardo, Mateus Vital, Oscar Melendo, and Kodjo Jean-Claude occupying four CSL foreign slots, the fifth domestic slot pits Prince Ampem (89.10 Inside-10 fit, 8 ACLE goals in 6 matches, Dec 31 loan expiry) against Gabrielzinho (84.35 Inside-10 fit, returning from a summer ligament injury). Meanwhile, ACLE's uncapped foreign registration allows Miguel Campos (74.85 Wide-CB fit) and Jaume Grau (78.85 Double-8 Pivot fit) to provide continental-only depth.
* Veteran Load Management: Yan Junling (35), Wu Lei (35), Wang Shenchao (37), and Zhang Linpeng (37) face repeat-sprint decay in 120-hour turnarounds. Suzhou validated deploying Wu Lei as a 78th-minute box closer (12 minutes, 1 assist, 7.1 rating) while relying on Umidjan Yusup (22) and Yang Xi (21) for primary recovery sprints.

## 5. Out-of-Sample Model Validation, Calibration & Limitations

### 5.1 Possession-Elasticity Model Validation ([01_possession_regime_elasticity.py](https://www.google.com/search?q=src%2F01_possession_regime_elasticity.py))

Regressing `xG per 100 Passes` on `Sterility Delta (pp)` with Leave-One-Out Cross-Validation (LOOCV) and 2,000-iteration bootstrap confidence intervals:

| Dataset Slice | Sample Size (n) | In-Sample Slope (Delta xG_100p / pp) | In-Sample R^2 | LOOCV RMSE | LOOCV MAE | Bootstrap 95% CI (Slope) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Multi-Competition Core** (ACLE MD1-6 + CFA SF/Final + Yuxi) | 9 | \-0.0179 | 0.7595 | 0.1637 | 0.1434 | \[-0.0236, -0.0072\] |
| **ACLE-Only Subset** (MD1-MD6) | 6 | \-0.0096 | 0.3753 | 0.1740 | 0.1623 | \[-0.0260, +0.0060\] |

The n = 9 in-sample R^2 (0.7595) is heavily leveraged by two domestic CFA Cup blowouts (Beijing Guoan 3.90 xG and Yunnan Yukun 3.84 xG). Restricted strictly to the n = 6 ACLE sample, R^2 falls to 0.3753 and the bootstrap 95% CI (`[-0.0260, +0.0060]`) crosses zero. Analysts should treat the ACLE-only slope as a directional signal rather than a standalone causal law until MD7-MD8 and 2027 CSL matches expand sample size (`n >= 20`). Additionally, opponent defensive block height confounds possession percentage, and Yuxi's 1,650m altitude suppresses second-half sprint recovery independently of possession.

### 5.2 Non-Homogeneous Bernoulli & 50,000-Trial ACLE Calibration ([02_bernoulli_and_acle_mc_simulator.py](https://www.google.com/search?q=src%2F02_bernoulli_and_acle_mc_simulator.py))

* Pohang 2-1 Match Simulator (20,000 Trials): Using event-matched shot reconstructions calibrated to published totals (Pohang 2.22 npxG across 13 shots vs SIPG 0.72 npxG across 9 shots, [pohang_vs_sipg_shot_npxg_model.csv](https://www.google.com/search?q=data%2Fpohang_vs_sipg_shot_npxg_model.csv)), the simulation yields Pohang Win 75.07%, Draw 17.01%, SIPG Win 7.92%, and Pohang 3+ Goals 38.61%. Top exact scorelines are 2-0 (14.72%), 2-1 (11.74%), and 3-0 (10.71%). In-sample shot Brier score is 0.0789. Conditional shot independence ignores rebound clustering in six-yard scrambles.
* 2026-27 ACLE East Region Qualification Simulator (50,000 Trials, MD7-MD8): Using verified post-MD6 standings and Elo-Poisson match lambdas (+65 Elo home advantage), SIPG's overall Top-8 qualification probability is 94.42% (Top-4 seeded: 11.80%). By points scenario: 13 pts (1W-1L) qualifies 99.73%; 12 pts (2D) qualifies 97.70%; 10 pts (2L) drops to 36.46%.
* Conditional R16 Opponent Distribution (Uniform 1-4 vs 5-8 Seeded Draw, summing to 100.00%): Kashima Antlers (21.60%), Vissel Kobe (21.45%), Kashiwa Reysol (20.39%), Johor Darul Ta'zim (14.11%), Gamba Osaka (11.87%), Kyoto Sanga (5.10%), Jeonbuk Motors (2.40%), Gwangju/Other East qualifiers (Daejeon Citizen 1.49%, Beijing Guoan 1.15%, Cong An Ha Noi 0.40%, Buriram United 0.05%). Static pre-winter Elo ratings do not reflect January 2027 winter-window roster changes.

## Part 3: Video-Indexed Micro-Phase Log & Technical Appendix

Prepared by: Tactical Analytics & R&D Portfolio (`TL-tactics`)\
Reference Date: December 15, 2026\
Machine-Readable Logs: [video_indexed_micro_phases.json](https://www.google.com/search?q=data%2Fvideo_indexed_micro_phases.json), [club_rnd_v2_validation_summary.json](https://www.google.com/search?q=data%2Fclub_rnd_v2_validation_summary.json)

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

All quantitative metrics in Parts 1-3 are generated deterministically from three standalone Python scripts and verified via [verify_all.py](https://www.google.com/search?q=tests%2Fverify_all.py):

| File Path | Format | Role & Deterministic Output |
| :--- | :---: | :--- |
| [01_possession_regime_elasticity.py](https://www.google.com/search?q=src%2F01_possession_regime_elasticity.py) | `.py` | Computes Sterility Delta, circulation cost, LOOCV RMSE (0.1637), and 2,000-iter bootstrap 95% CIs. |
| [02_bernoulli_and_acle_mc_simulator.py](https://www.google.com/search?q=src%2F02_bernoulli_and_acle_mc_simulator.py) | `.py` | Runs 20,000-trial Pohang Bernoulli simulation (75.07% / 17.01% / 7.92%) and 50,000-trial ACLE MC (94.42% Top-8). |
| [03_muscat_3421_fit_matrix.py](https://www.google.com/search?q=src%2F03_muscat_3421_fit_matrix.py) | `.py` | Scores 16 players across 4 Muscat 3-4-2-1 roles, runs weight-sensitivity checks, and exports `quota_decision_summary`. |
| [sipg_acle_md1_md6_and_cup_telemetry.csv](https://www.google.com/search?q=data%2Fsipg_acle_md1_md6_and_cup_telemetry.csv) | `.csv` | Raw 9-match telemetry CSV (stored raw so `3-4-3` is never coerced into a date). |
| [pohang_vs_sipg_shot_npxg_model.csv](https://www.google.com/search?q=data%2Fpohang_vs_sipg_shot_npxg_model.csv) | `.csv` | 22-shot event-matched npxG reconstruction table (2.22 vs 0.72 npxG). |
| [muscat_3421_recruitment_fit_matrix.csv](https://www.google.com/search?q=data%2Fmuscat_3421_recruitment_fit_matrix.csv) | `.csv` | 16-player analyst-rubric attribute and weighted role-fit matrix. |
| [video_indexed_micro_phases.json](https://www.google.com/search?q=data%2Fvideo_indexed_micro_phases.json) | `.json` | 10-sequence broadcast-observable video log (Pohang 1-2 & Suzhou 5-1). |
| [club_rnd_v2_validation_summary.json](https://www.google.com/search?q=data%2Fclub_rnd_v2_validation_summary.json) | `.json` | Consolidated validation, calibration, and sensitivity JSON output. |
| [verify_all.py](https://www.google.com/search?q=tests%2Fverify_all.py) | `.py` | Executes all 3 scripts, rebuilds consolidated JSON, and asserts zero code-to-text/JSON drift. |