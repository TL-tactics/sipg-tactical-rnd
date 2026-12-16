# Shanghai Port FC (SIPG) Club-Grade Technical R&D Report (v2.0)
## Part 2: Muscat 3-4-2-1 Recruitment Fit Matrix & Out-of-Sample Model Validation

Prepared by: Tactical Analytics & R&D Portfolio (`TL-tactics`)  
Reference Date: December 15, 2026  
Codebase Reference: `src/01_possession_regime_elasticity.py`, `src/02_bernoulli_and_acle_mc_simulator.py`, `src/03_muscat_3421_fit_matrix.py`

## 4. Muscat 3-4-2-1 Player Replacement & Recruitment Fit Matrix

Using analyst-scored rubric baselines (0-100 scale) anchored to verified 2026 CSL, ACLE, and CFA Cup Final percentiles and observed match roles (`data/muscat_3421_recruitment_fit_matrix.csv`), 16 core squad and quota-relevant players are evaluated across five attributes: Progressive Passing (`Prog`), Open-Hip Build-Up (`OpenHip`), Defensive Duel & Aerial (`Duel/Air`), Half-Space Carry (`Carry`), and Transition Speed (`Speed`). Note that `Prog`, `OpenHip`, and `Carry` share ball-progression variance and are not statistically orthogonal.

Role-specific composite scores are defined as:
- Wide CB (Open-Hip Build & Recovery): `0.25*Prog + 0.35*OpenHip + 0.25*Duel/Air + 0.15*Speed`
- Double-8 Press-Resistant Pivot: `0.35*Prog + 0.30*OpenHip + 0.10*Duel/Air + 0.20*Carry + 0.05*Speed`
- Inside-10 Half-Space Creator: `0.15*Prog + 0.20*OpenHip + 0.40*Carry + 0.25*Speed`
- Wing-Back Valve: `0.20*Prog + 0.15*OpenHip + 0.20*Duel/Air + 0.20*Carry + 0.25*Speed`

### 4.1 Role-Fit Rankings & Sensitivity Verification

All rankings below are generated directly by `src/03_muscat_3421_fit_matrix.py`. Under both equal-weight baselines and +0.10 primary-weight perturbations, the top-3 ordering in every role remains stable.

| Role Archetype | Rank 1 (Score) | Rank 2 (Score) | Rank 3 (Score) | Rank 4 & 5 / Misfit Alert |
| :--- | :--- | :--- | :--- | :--- |
| **Wide CB (Open-Hip)** | Tyias Browning (82.25) | Yang Xi (Alex) (80.80) | Umidjan Yusup (80.40) | Jaume Grau (76.25), Miguel Campos (74.85); Kodjo Jean-Claude drops to **64.85** (OpenHip = 41) |
| **Double-8 Pivot** | Mateus Vital (84.40) | Oscar Melendo (83.85) | Yang Xi (Alex) (81.25) | Jaume Grau (78.85, ACLE-only bridge), Liu Zhurun (77.25) |
| **Inside-10 Pocket** | Prince Ampem (89.10) | Yang Xi (Alex) (84.55) | Mateus Vital (84.40) | Gabrielzinho (84.35, post-injury variance), Oscar Melendo (83.85) |
| **Wing-Back Valve** | Yang Xi (Alex) (82.35) | Umidjan Yusup (77.10) | Liu Zhurun (76.75) | Li Shuai (76.25), Jaume Grau (76.15); Li Shuai carries far-post aerial exposure |

- Positional Misfit Quantification: Deploying Kodjo Jean-Claude (a natural #6 destroyer) as Wide RCB in Pohang dropped his Wide-CB fit score to 64.85 (15.55 points behind Umidjan Yusup) and resulted in a 5.2 FotMob rating.
- 2027 Foreign-Quota Trade-Off (5 CSL Slots vs Unlimited ACLE): With Leonardo, Mateus Vital, Oscar Melendo, and Kodjo Jean-Claude occupying four CSL foreign slots, the fifth domestic slot pits Prince Ampem (89.10 Inside-10 fit, 8 ACLE goals in 6 matches, Dec 31 loan expiry) against Gabrielzinho (84.35 Inside-10 fit, returning from a summer ligament injury). Meanwhile, ACLE's uncapped foreign registration allows Miguel Campos (74.85 Wide-CB fit) and Jaume Grau (78.85 Double-8 Pivot fit) to provide continental-only depth.
- Veteran Load Management: Yan Junling (35), Wu Lei (35), Wang Shenchao (37), and Zhang Linpeng (37) face repeat-sprint decay in 120-hour turnarounds. Suzhou validated deploying Wu Lei as a 78th-minute box closer (12 minutes, 1 assist, 7.1 rating) while relying on Umidjan Yusup (22) and Yang Xi (21) for primary recovery sprints.

## 5. Out-of-Sample Model Validation, Calibration & Limitations

### 5.1 Possession-Elasticity Model Validation (`src/01_possession_regime_elasticity.py`)
Regressing `xG per 100 Passes` on `Sterility Delta (pp)` with Leave-One-Out Cross-Validation (LOOCV) and 2,000-iteration bootstrap confidence intervals:

| Dataset Slice | Sample Size (n) | In-Sample Slope (Delta xG_100p / pp) | In-Sample R^2 | LOOCV RMSE | LOOCV MAE | Bootstrap 95% CI (Slope) |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Multi-Competition Core** (ACLE MD1-6 + CFA SF/Final + Yuxi) | 9 | -0.0179 | 0.7595 | 0.1637 | 0.1434 | [-0.0236, -0.0072] |
| **ACLE-Only Subset** (MD1-MD6) | 6 | -0.0096 | 0.3753 | 0.1740 | 0.1623 | [-0.0260, +0.0060] |

The n = 9 in-sample R^2 (0.7595) is heavily leveraged by two domestic CFA Cup blowouts (Beijing Guoan 3.90 xG and Yunnan Yukun 3.84 xG). Restricted strictly to the n = 6 ACLE sample, R^2 falls to 0.3753 and the bootstrap 95% CI (`[-0.0260, +0.0060]`) crosses zero. Analysts should treat the ACLE-only slope as a directional signal rather than a standalone causal law until MD7-MD8 and 2027 CSL matches expand sample size (`n >= 20`). Additionally, opponent defensive block height confounds possession percentage, and Yuxi's 1,650m altitude suppresses second-half sprint recovery independently of possession.

### 5.2 Non-Homogeneous Bernoulli & 50,000-Trial ACLE Calibration (`src/02_bernoulli_and_acle_mc_simulator.py`)

- Pohang 2-1 Match Simulator (20,000 Trials): Using event-matched shot reconstructions calibrated to published totals (Pohang 2.22 npxG across 13 shots vs SIPG 0.72 npxG across 9 shots, `data/pohang_vs_sipg_shot_npxg_model.csv`), the simulation yields Pohang Win 75.07%, Draw 17.01%, SIPG Win 7.92%, and Pohang 3+ Goals 38.61%. Top exact scorelines are 2-0 (14.72%), 2-1 (11.74%), and 3-0 (10.71%). In-sample shot Brier score is 0.0789. Conditional shot independence ignores rebound clustering in six-yard scrambles.
- 2026-27 ACLE East Region Qualification Simulator (50,000 Trials, MD7-MD8): Using verified post-MD6 standings and Elo-Poisson match lambdas (+65 Elo home advantage), SIPG's overall Top-8 qualification probability is 94.42% (Top-4 seeded: 11.80%). By points scenario: 13 pts (1W-1L) qualifies 99.73%; 12 pts (2D) qualifies 97.70%; 10 pts (2L) drops to 36.46%.
- Conditional R16 Opponent Distribution (Uniform 1-4 vs 5-8 Seeded Draw, summing to 100.00%): Kashima Antlers (21.60%), Vissel Kobe (21.45%), Kashiwa Reysol (20.39%), Johor Darul Ta'zim (14.11%), Gamba Osaka (11.87%), Kyoto Sanga (5.10%), Jeonbuk Motors (2.40%), Gwangju/Other East qualifiers (Daejeon Citizen 1.49%, Beijing Guoan 1.15%, Cong An Ha Noi 0.40%, Buriram United 0.05%). Static pre-winter Elo ratings do not reflect January 2027 winter-window roster changes.
