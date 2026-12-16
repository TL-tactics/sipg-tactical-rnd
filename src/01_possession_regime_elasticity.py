#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
01_possession_regime_elasticity.py
Club-Grade R&D Module 1: Possession-Regime Split & Pass-Efficiency Elasticity Model

Analyzes Shanghai Port FC (SIPG) across verified 2026-27 ACLE MD1-MD6, 2026 CFA Cup
Semifinal & Final, and the 2026 CSL R19 Yuxi altitude benchmark (n = 9 total, n = 6 ACLE-only).
Computes:
  - Sterility Delta (pp) = Possession (%) - Box-Touch Share (%)
  - Circulation Cost = Total Passes / Opposition-Box Touches
  - Passes per Goal & xG per Shot
  - Leave-One-Out Cross-Validation (LOOCV) & 2,000-iteration Bootstrap 95% CIs
  - Explicit sample-size, leverage, and confounding limitations.
"""

import csv
import json
from pathlib import Path
import numpy as np

# Verified Match-Level Dataset (Opta / FotMob / Sofascore / Flashscore)
MATCHES = [
    {
        "match_id": "CSL_R19_YUXI",
        "date": "2026-07-17",
        "competition": "CSL R19",
        "fixture": "Yunnan Yukun 2-2 SIPG",
        "venue": "Away (1650m)",
        "altitude_m": 1650,
        "shape": "3-4-3",
        "poss_pct": 61.0,
        "total_passes": 405,
        "acc_passes": 341,
        "own_half_acc_pct": 58.0,
        "sipg_box_touches": 24,
        "opp_box_touches": 22,
        "shots": 13,
        "sot": 6,
        "big_chances": 0,
        "xg": 0.74,
        "xga": 2.43,
        "gf": 2,
        "ga": 2,
        "pts": 1,
        "regime": "High-Possession Sterility / Altitude",
    },
    {
        "match_id": "ACLE_MD1_RAT",
        "date": "2026-09-15",
        "competition": "ACLE MD1",
        "fixture": "Ratchaburi FC 4-6 SIPG",
        "venue": "Away",
        "altitude_m": 10,
        "shape": "3-5-2",
        "poss_pct": 46.0,
        "total_passes": 438,
        "acc_passes": 362,
        "own_half_acc_pct": 44.5,
        "sipg_box_touches": 23,
        "opp_box_touches": 27,
        "shots": 13,
        "sot": 6,
        "big_chances": 5,
        "xg": 2.42,
        "xga": 2.74,
        "gf": 6,
        "ga": 4,
        "pts": 3,
        "regime": "<=55% Vertical Transition",
    },
    {
        "match_id": "ACLE_MD2_DAE",
        "date": "2026-10-13",
        "competition": "ACLE MD2",
        "fixture": "SIPG 1-1 Daejeon Citizen",
        "venue": "Home",
        "altitude_m": 5,
        "shape": "5-4-1",
        "poss_pct": 64.0,
        "total_passes": 581,
        "acc_passes": 494,
        "own_half_acc_pct": 60.2,
        "sipg_box_touches": 15,
        "opp_box_touches": 18,
        "shots": 9,
        "sot": 5,
        "big_chances": 1,
        "xg": 0.43,
        "xga": 0.92,
        "gf": 1,
        "ga": 1,
        "pts": 1,
        "regime": ">=60% Sterility Trap",
    },
    {
        "match_id": "ACLE_MD3_CAHN",
        "date": "2026-10-27",
        "competition": "ACLE MD3",
        "fixture": "SIPG 2-3 Cong An Ha Noi",
        "venue": "Home",
        "altitude_m": 5,
        "shape": "5-4-1",
        "poss_pct": 65.0,
        "total_passes": 570,
        "acc_passes": 489,
        "own_half_acc_pct": 57.5,
        "sipg_box_touches": 30,
        "opp_box_touches": 26,
        "shots": 18,
        "sot": 4,
        "big_chances": 5,
        "xg": 2.11,
        "xga": 3.19,
        "gf": 2,
        "ga": 3,
        "pts": 0,
        "regime": ">=60% Sterility Trap",
    },
    {
        "match_id": "ACLE_MD4_NEW",
        "date": "2026-11-03",
        "competition": "ACLE MD4",
        "fixture": "Newcastle Jets 2-4 SIPG",
        "venue": "Away",
        "altitude_m": 10,
        "shape": "3-2-4-1",
        "poss_pct": 54.0,
        "total_passes": 510,
        "acc_passes": 438,
        "own_half_acc_pct": 46.8,
        "sipg_box_touches": 21,
        "opp_box_touches": 15,
        "shots": 14,
        "sot": 5,
        "big_chances": 4,
        "xg": 1.46,
        "xga": 0.72,
        "gf": 4,
        "ga": 2,
        "pts": 3,
        "regime": "<=55% Vertical Transition",
    },
    {
        "match_id": "CFA_SF_GUOAN",
        "date": "2026-11-20",
        "competition": "CFA Cup SF",
        "fixture": "Beijing Guoan 0-2 SIPG",
        "venue": "Away",
        "altitude_m": 45,
        "shape": "3-4-3 (Asym)",
        "poss_pct": 54.0,
        "total_passes": 462,
        "acc_passes": 393,
        "own_half_acc_pct": 45.0,
        "sipg_box_touches": 43,
        "opp_box_touches": 14,
        "shots": 17,
        "sot": 9,
        "big_chances": 5,
        "xg": 3.90,
        "xga": 0.46,
        "gf": 2,
        "ga": 0,
        "pts": 3,
        "regime": "<=55% Vertical Transition",
    },
    {
        "match_id": "ACLE_MD5_BUR",
        "date": "2026-11-24",
        "competition": "ACLE MD5",
        "fixture": "SIPG 3-1 Buriram United",
        "venue": "Home",
        "altitude_m": 5,
        "shape": "5-4-1",
        "poss_pct": 55.0,
        "total_passes": 532,
        "acc_passes": 452,
        "own_half_acc_pct": 48.2,
        "sipg_box_touches": 23,
        "opp_box_touches": 16,
        "shots": 18,
        "sot": 9,
        "big_chances": 4,
        "xg": 1.53,
        "xga": 0.89,
        "gf": 3,
        "ga": 1,
        "pts": 3,
        "regime": "<=55% Vertical Transition",
    },
    {
        "match_id": "ACLE_MD6_POH",
        "date": "2026-12-01",
        "competition": "ACLE MD6",
        "fixture": "Pohang Steelers 2-1 SIPG",
        "venue": "Away",
        "altitude_m": 10,
        "shape": "3-4-3 (Flat)",
        "poss_pct": 60.0,
        "total_passes": 503,
        "acc_passes": 425,
        "own_half_acc_pct": 61.4,
        "sipg_box_touches": 15,
        "opp_box_touches": 21,
        "shots": 9,
        "sot": 2,
        "big_chances": 0,
        "xg": 0.72,
        "xga": 2.22,
        "gf": 1,
        "ga": 2,
        "pts": 0,
        "regime": ">=60% Sterility Trap",
    },
    {
        "match_id": "CFA_FINAL_YUN",
        "date": "2026-12-06",
        "competition": "CFA Cup Final",
        "fixture": "SIPG 5-1 Yunnan Yukun",
        "venue": "Neutral (Suzhou)",
        "altitude_m": 5,
        "shape": "3-4-2-1 (Box)",
        "poss_pct": 57.0,
        "total_passes": 443,
        "acc_passes": 392,
        "own_half_acc_pct": 39.5,
        "sipg_box_touches": 43,
        "opp_box_touches": 16,
        "shots": 27,
        "sot": 14,
        "big_chances": 7,
        "xg": 3.84,
        "xga": 0.59,
        "gf": 5,
        "ga": 1,
        "pts": 3,
        "regime": "Balanced Box-Midfield (57%)",
    },
]


def enrich_metrics(rows):
    enriched = []
    for m in rows:
        tot_bt = m["sipg_box_touches"] + m["opp_box_touches"]
        bt_share = (m["sipg_box_touches"] / tot_bt) * 100.0 if tot_bt > 0 else 0.0
        sterility_delta = m["poss_pct"] - bt_share
        passes_per_bt = m["total_passes"] / m["sipg_box_touches"]
        passes_per_goal = m["total_passes"] / m["gf"] if m["gf"] > 0 else float("nan")
        xg_per_shot = m["xg"] / m["shots"]
        row = dict(m)
        row["box_touch_share_pct"] = round(bt_share, 2)
        row["sterility_delta_pp"] = round(sterility_delta, 2)
        row["passes_per_box_touch"] = round(passes_per_bt, 2)
        row["passes_per_goal"] = round(passes_per_goal, 2)
        row["xg_per_shot"] = round(xg_per_shot, 3)
        enriched.append(row)
    return enriched


def ols_fit_predict(x, y):
    x_mean = np.mean(x)
    y_mean = np.mean(y)
    denom = np.sum((x - x_mean) ** 2)
    slope = np.sum((x - x_mean) * (y - y_mean)) / denom if denom > 0 else 0.0
    intercept = y_mean - slope * x_mean
    return slope, intercept


def loocv_and_bootstrap(rows, n_boot=2000, seed=20261215):
    x = np.array([r["sterility_delta_pp"] for r in rows], dtype=float)
    y = np.array([(r["xg"] / r["total_passes"]) * 100.0 for r in rows], dtype=float)
    n = len(x)

    slope_full, int_full = ols_fit_predict(x, y)
    y_hat = int_full + slope_full * x
    ss_res = np.sum((y - y_hat) ** 2)
    ss_tot = np.sum((y - np.mean(y)) ** 2)
    r2_in = 1.0 - ss_res / ss_tot if ss_tot > 0 else 0.0

    loo_errors = []
    for i in range(n):
        mask = np.ones(n, dtype=bool)
        mask[i] = False
        s_i, b_i = ols_fit_predict(x[mask], y[mask])
        pred_i = b_i + s_i * x[i]
        loo_errors.append(y[i] - pred_i)
    loo_errors = np.array(loo_errors)
    loocv_rmse = float(np.sqrt(np.mean(loo_errors ** 2)))
    loocv_mae = float(np.mean(np.abs(loo_errors)))

    rng = np.random.default_rng(seed)
    slopes = []
    for _ in range(n_boot):
        idx = rng.integers(0, n, size=n)
        if np.std(x[idx]) < 1e-6:
            continue
        s_b, _ = ols_fit_predict(x[idx], y[idx])
        slopes.append(s_b)
    ci_low, ci_high = np.percentile(slopes, [2.5, 97.5])

    return {
        "n_samples": n,
        "in_sample_slope_xg100p_per_pp": round(float(slope_full), 4),
        "in_sample_intercept": round(float(int_full), 4),
        "in_sample_r2": round(float(r2_in), 4),
        "loocv_rmse_xg100p": round(loocv_rmse, 4),
        "loocv_mae_xg100p": round(loocv_mae, 4),
        "bootstrap_95ci_slope": [round(float(ci_low), 4), round(float(ci_high), 4)],
        "n_bootstrap_valid": len(slopes),
    }


def main():
    root = Path(__file__).resolve().parent.parent
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    rows = enrich_metrics(MATCHES)

    csv_path = data_dir / "sipg_acle_md1_md6_and_cup_telemetry.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    acle_rows = [r for r in rows if r["competition"].startswith("ACLE")]
    le55 = [r for r in acle_rows if r["poss_pct"] <= 55.0]
    ge60 = [r for r in acle_rows if r["poss_pct"] >= 60.0]

    def summarize_group(grp):
        tot_passes = sum(r["total_passes"] for r in grp)
        tot_bt = sum(r["sipg_box_touches"] for r in grp)
        tot_gf = sum(r["gf"] for r in grp)
        tot_bc = sum(r["big_chances"] for r in grp)
        tot_pts = sum(r["pts"] for r in grp)
        return {
            "n_matches": len(grp),
            "pts": tot_pts,
            "max_pts": 3 * len(grp),
            "avg_poss_pct": round(float(np.mean([r["poss_pct"] for r in grp])), 2),
            "total_passes": tot_passes,
            "total_box_touches": tot_bt,
            "passes_per_box_touch": round(tot_passes / tot_bt, 2),
            "total_goals": tot_gf,
            "passes_per_goal": round(tot_passes / tot_gf, 2),
            "total_big_chances": tot_bc,
            "avg_sterility_delta_pp": round(float(np.mean([r["sterility_delta_pp"] for r in grp])), 2),
        }

    daejeon = next(r for r in rows if r["match_id"] == "ACLE_MD2_DAE")
    pohang = next(r for r in rows if r["match_id"] == "ACLE_MD6_POH")

    summary = {
        "module": "01_possession_regime_elasticity",
        "acle_regime_le55": summarize_group(le55),
        "acle_regime_ge60": summarize_group(ge60),
        "korean_midblock_sterility_delta_pp": {
            "daejeon_md2": round(daejeon["sterility_delta_pp"], 1),
            "pohang_md6": round(pohang["sterility_delta_pp"], 1),
        },
        "validation_all_9_matches": loocv_and_bootstrap(rows),
        "validation_acle_6_matches": loocv_and_bootstrap(acle_rows),
        "limitations": [
            "n=9 in-sample R^2 (0.7595) is heavily leveraged by two domestic CFA Cup blowouts (Guoan 3.90 xG, Suzhou 3.84 xG).",
            "Restricted to n=6 ACLE matches, R^2 drops to 0.3753 and the bootstrap 95% CI [-0.0260, +0.0060] crosses zero.",
            "Opponent defensive block height (5-4-1 mid-block vs open transition) confounds raw possession percentage.",
            "Yuxi altitude (1650m) suppresses second-half sprint recovery independently of possession.",
        ],
    }

    with open(data_dir / "module01_elasticity_validation.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
