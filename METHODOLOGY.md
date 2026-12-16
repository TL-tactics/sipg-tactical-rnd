# Methodology, Provenance & Limitations

## 1. Observable Data vs Optical Tracking Boundaries

This repository separates what is directly observable from public event feeds and broadcast video from metrics that require proprietary optical tracking:

- **Directly Observable (Event Feeds & Broadcast):** Match scores, possession share, total/accurate passes, own-half vs opposition-half pass splits, shots, shots on target, Opta Big Chances, penalty-area touches, match-level xG/npxG, and qualitative video cues (closed-hip vs open-hip body posture at reception, weak-side flank gaps, passive cover-shadow screening, and transition channel voids).
- **Not Available (Excluded in v2.0):** Exact optical `(x, y)` pitch coordinates, sub-second reaction times, exact hip angles in degrees, and exact defender-to-attacker distances in meters. Earlier v1.0 approximations of angles, meters, and sub-second delays have been replaced with broadcast-observable qualitative cues.

## 2. Model Specifications & Known Limitations

### Module 1: Possession-Regime & Pass-Efficiency Elasticity (`src/01_possession_regime_elasticity.py`)
- **Metric:** `Sterility Delta (pp) = Possession (%) - Box-Touch Share (%)`, where `Box-Touch Share = SIPG Box Touches / (SIPG Box Touches + Opponent Box Touches) * 100`.
- **Sample Size & Leverage:** Across `n = 9` multi-competition matches, OLS regression of `xG per 100 passes` on `Sterility Delta` yields `R^2 = 0.7595` and LOOCV RMSE `= 0.1637`, with a 2,000-iteration bootstrap 95% CI of `[-0.0236, -0.0072]`. However, this `n = 9` fit is heavily leveraged by two domestic CFA Cup blowouts (Beijing Guoan `3.90` xG, Yunnan Yukun `3.84` xG). Restricted to the `n = 6` ACLE-only subset, `R^2` drops to `0.3753` and the bootstrap 95% CI crosses zero (`[-0.0260, +0.0060]`).
- **Confounders:** Opponent defensive block height (5-4-1 mid-block vs open transition) drives both higher SIPG possession and lower `xG per 100 passes`. Yuxi's 1,650m altitude suppresses second-half sprint recovery independently of possession.

### Module 2: Bernoulli & ACLE Monte Carlo Simulators (`src/02_bernoulli_and_acle_mc_simulator.py`)
- **Pohang 2-1 Bernoulli Simulator (`N = 20,000`):** Uses event-matched shot reconstructions calibrated to published totals. `in_sample_shot_brier_score` (`0.0789`) is evaluated in-sample on the same 22 reconstructed shots. Conditional shot independence ignores rebound clustering in six-yard scrambles. Opta's `opta_big_chance` tag reflects qualitative clear-cut chance definitions rather than a strict `npxG` cutoff.
- **2026-27 ACLE MD7-MD8 Simulator (`N = 50,000`):** Uses verified post-MD6 standings and static pre-winter Elo ratings with a fixed `+65` Elo home advantage. R16 opponent frequencies assume a uniform seeded draw pairing Ranks 1-4 against Ranks 5-8 and sum to `100.00%` across all non-zero opponents. Winter transfers and injuries will shift true match lambdas.

### Module 3: Muscat 3-4-2-1 Recruitment Fit Matrix (`src/03_muscat_3421_fit_matrix.py`)
- **Inputs:** 16 players scored on a `0-100` analyst rubric across 5 attributes (`prog_pass_score`, `open_hip_build`, `def_duel_aerial`, `half_space_carry`, `transition_speed`) anchored to 2026 season percentiles and observed match roles.
- **Collinearity & Sensitivity:** `prog_pass_score`, `open_hip_build`, and `half_space_carry` share ball-progression variance and are not statistically orthogonal. A weight-sensitivity check comparing role-weighted scores against equal-weight baselines and `+0.10` primary-weight perturbations confirms rank stability across the top 3 candidates in each role.
