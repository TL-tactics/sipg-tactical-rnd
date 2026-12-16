#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
02_bernoulli_and_acle_mc_simulator.py
Club-Grade R&D Module 2:
  Part A: Non-Homogeneous Bernoulli Shot-xG Simulator for Pohang 2-1 SIPG (20,000 trials).
          Uses event-matched shot reconstructions calibrated to published Sofascore/Opta
          totals (2.22 vs 0.72 npxG, 6 vs 0 Big Chances, 9/4 vs 4/5 in/out-of-box splits),
          NOT optical (x, y) tracking coordinates. Brier score is in-sample.
  Part B: Schedule-Exact Poisson-Elo Monte Carlo Simulator for 2026-27 ACLE East Region
          MD7 & MD8 (50,000 trials), outputting full R16 opponent distributions (summing
          to 100%) under a uniform 1-4 vs 5-8 seeded draw assumption.
"""

import csv
import json
from pathlib import Path
import numpy as np

# Event-matched shot reconstructions calibrated to Opta/Sofascore totals:
# Pohang: 13 shots, 2.22 npxG, 9 in box / 4 out, 6 Opta Big Chances.
# SIPG:   9 shots, 0.72 npxG, 4 in box / 5 out, 0 Opta Big Chances.
# Note: Opta's Big Chance tag reflects qualitative clear-cut chance criteria (e.g. Pohang 88'
# central header/shot vs SIPG 91' cutback), not a strict npxG >= threshold cutoff.
POHANG_SHOTS = [
    {"team": "Pohang Steelers", "shot_id": 1,  "minute": 12, "zone": "Out-of-Box", "opta_big_chance": 0, "npxg": 0.04, "source_type": "Event-Matched Reconstruction", "outcome": "Saved/Off"},
    {"team": "Pohang Steelers", "shot_id": 2,  "minute": 18, "zone": "Six-Yard Box", "opta_big_chance": 1, "npxg": 0.42, "source_type": "Event-Matched Reconstruction", "outcome": "Goal (An Jae-joon)"},
    {"team": "Pohang Steelers", "shot_id": 3,  "minute": 23, "zone": "Central Box", "opta_big_chance": 1, "npxg": 0.36, "source_type": "Event-Matched Reconstruction", "outcome": "Goal (An Jae-joon)"},
    {"team": "Pohang Steelers", "shot_id": 4,  "minute": 25, "zone": "Six-Yard Box", "opta_big_chance": 1, "npxg": 0.34, "source_type": "Event-Matched Reconstruction", "outcome": "Cleared off line (Umidjan)"},
    {"team": "Pohang Steelers", "shot_id": 5,  "minute": 26, "zone": "Central Box", "opta_big_chance": 1, "npxg": 0.29, "source_type": "Event-Matched Reconstruction", "outcome": "Saved (Yan Junling)"},
    {"team": "Pohang Steelers", "shot_id": 6,  "minute": 34, "zone": "Out-of-Box", "opta_big_chance": 0, "npxg": 0.03, "source_type": "Event-Matched Reconstruction", "outcome": "Off target"},
    {"team": "Pohang Steelers", "shot_id": 7,  "minute": 41, "zone": "Inside Box (Wide)", "opta_big_chance": 0, "npxg": 0.08, "source_type": "Event-Matched Reconstruction", "outcome": "Blocked"},
    {"team": "Pohang Steelers", "shot_id": 8,  "minute": 53, "zone": "Out-of-Box", "opta_big_chance": 0, "npxg": 0.04, "source_type": "Event-Matched Reconstruction", "outcome": "Off target"},
    {"team": "Pohang Steelers", "shot_id": 9,  "minute": 61, "zone": "Inside Box", "opta_big_chance": 0, "npxg": 0.09, "source_type": "Event-Matched Reconstruction", "outcome": "Blocked"},
    {"team": "Pohang Steelers", "shot_id": 10, "minute": 70, "zone": "Inside Box", "opta_big_chance": 0, "npxg": 0.07, "source_type": "Event-Matched Reconstruction", "outcome": "Off target"},
    {"team": "Pohang Steelers", "shot_id": 11, "minute": 75, "zone": "Out-of-Box", "opta_big_chance": 0, "npxg": 0.03, "source_type": "Event-Matched Reconstruction", "outcome": "Saved"},
    {"team": "Pohang Steelers", "shot_id": 12, "minute": 78, "zone": "Central Box (1v1)", "opta_big_chance": 1, "npxg": 0.28, "source_type": "Event-Matched Reconstruction", "outcome": "Saved (Yan Junling)"},
    {"team": "Pohang Steelers", "shot_id": 13, "minute": 88, "zone": "Central Box", "opta_big_chance": 1, "npxg": 0.15, "source_type": "Event-Matched Reconstruction", "outcome": "Missed"},
]

SIPG_SHOTS = [
    {"team": "Shanghai Port", "shot_id": 1, "minute": 24, "zone": "Inside Box (Wide)", "opta_big_chance": 0, "npxg": 0.09, "source_type": "Event-Matched Reconstruction", "outcome": "Over bar (Wu Lei)"},
    {"team": "Shanghai Port", "shot_id": 2, "minute": 31, "zone": "Out-of-Box", "opta_big_chance": 0, "npxg": 0.03, "source_type": "Event-Matched Reconstruction", "outcome": "Blocked"},
    {"team": "Shanghai Port", "shot_id": 3, "minute": 39, "zone": "Out-of-Box", "opta_big_chance": 0, "npxg": 0.04, "source_type": "Event-Matched Reconstruction", "outcome": "Off target"},
    {"team": "Shanghai Port", "shot_id": 4, "minute": 49, "zone": "Out-of-Box", "opta_big_chance": 0, "npxg": 0.04, "source_type": "Event-Matched Reconstruction", "outcome": "Blocked"},
    {"team": "Shanghai Port", "shot_id": 5, "minute": 59, "zone": "Inside Box (Corner)", "opta_big_chance": 0, "npxg": 0.11, "source_type": "Event-Matched Reconstruction", "outcome": "Hit offside teammate"},
    {"team": "Shanghai Port", "shot_id": 6, "minute": 62, "zone": "Out-of-Box (22yd)", "opta_big_chance": 0, "npxg": 0.05, "source_type": "Event-Matched Reconstruction", "outcome": "Saved (Vital)"},
    {"team": "Shanghai Port", "shot_id": 7, "minute": 72, "zone": "Out-of-Box", "opta_big_chance": 0, "npxg": 0.04, "source_type": "Event-Matched Reconstruction", "outcome": "Off target"},
    {"team": "Shanghai Port", "shot_id": 8, "minute": 91, "zone": "Central Box (Cutback)", "opta_big_chance": 0, "npxg": 0.21, "source_type": "Event-Matched Reconstruction", "outcome": "Goal (Jaume Grau)"},
    {"team": "Shanghai Port", "shot_id": 9, "minute": 94, "zone": "Inside Box", "opta_big_chance": 0, "npxg": 0.11, "source_type": "Event-Matched Reconstruction", "outcome": "Blocked (Leonardo)"},
]

# Verified ACLE East Region Standings after MD6 (Dec 2, 2026)
TEAMS = [
    ("Vissel Kobe",        15, 10,  6, 1660),
    ("Kashima Antlers",    14, 15,  2, 1685),
    ("Kashiwa Reysol",     13, 15,  4, 1675),
    ("Gamba Osaka",        11, 13,  7, 1605),
    ("Johor Darul Ta'zim", 11, 10,  5, 1615),
    ("Shanghai Port",      10, 17, 13, 1595),
    ("Kyoto Sanga",        10,  7,  4, 1575),
    ("Jeonbuk Motors",     10,  7,  8, 1585),
    ("Beijing Guoan",       7, 12, 14, 1530),
    ("Daejeon Citizen",     7,  6,  9, 1570),
    ("Cong An Ha Noi",      7,  7, 13, 1510),
    ("Buriram United",      6,  4,  6, 1525),
    ("Ratchaburi FC",       5,  8, 11, 1465),
    ("Port FC",             4, 10, 17, 1475),
    ("Pohang Steelers",     4,  6, 13, 1540),
    ("Newcastle Jets",      0,  7, 22, 1410),
]

FIXTURES = [
    ("Newcastle Jets",     "Johor Darul Ta'zim"),
    ("Shanghai Port",      "Port FC"),
    ("Kyoto Sanga",        "Jeonbuk Motors"),
    ("Daejeon Citizen",    "Kashima Antlers"),
    ("Ratchaburi FC",      "Gamba Osaka"),
    ("Cong An Ha Noi",     "Beijing Guoan"),
    ("Kashiwa Reysol",     "Buriram United"),
    ("Vissel Kobe",        "Pohang Steelers"),
    ("Beijing Guoan",      "Newcastle Jets"),
    ("Buriram United",     "Vissel Kobe"),
    ("Port FC",            "Kyoto Sanga"),
    ("Jeonbuk Motors",     "Shanghai Port"),
    ("Kashima Antlers",    "Ratchaburi FC"),
    ("Pohang Steelers",    "Kashiwa Reysol"),
    ("Johor Darul Ta'zim", "Cong An Ha Noi"),
    ("Gamba Osaka",        "Daejeon Citizen"),
]


def run_pohang_bernoulli(n_trials=20000, seed=20261201):
    rng = np.random.default_rng(seed)
    p_pohang = np.array([s["npxg"] for s in POHANG_SHOTS])
    p_sipg = np.array([s["npxg"] for s in SIPG_SHOTS])

    g_poh = (rng.random((n_trials, len(p_pohang))) < p_pohang).sum(axis=1)
    g_sip = (rng.random((n_trials, len(p_sipg))) < p_sipg).sum(axis=1)

    poh_win = float(np.mean(g_poh > g_sip) * 100.0)
    draw = float(np.mean(g_poh == g_sip) * 100.0)
    sipg_win = float(np.mean(g_poh < g_sip) * 100.0)
    poh_3plus = float(np.mean(g_poh >= 3) * 100.0)

    # In-sample shot-level Brier score against observed outcomes
    y_obs = np.array([1 if "Goal" in s["outcome"] else 0 for s in POHANG_SHOTS + SIPG_SHOTS], dtype=float)
    p_pred = np.concatenate([p_pohang, p_sipg])
    brier = float(np.mean((p_pred - y_obs) ** 2))

    scores = {}
    for gp, gs in zip(g_poh, g_sip):
        k = f"{int(gp)}-{int(gs)}"
        scores[k] = scores.get(k, 0) + 1
    top_scores = {k: round(v / n_trials * 100.0, 2) for k, v in sorted(scores.items(), key=lambda x: -x[1])[:6]}

    return {
        "n_trials": n_trials,
        "pohang_total_npxg": round(float(p_pohang.sum()), 2),
        "sipg_total_npxg": round(float(p_sipg.sum()), 2),
        "pohang_win_pct": round(poh_win, 2),
        "draw_pct": round(draw, 2),
        "sipg_win_pct": round(sipg_win, 2),
        "pohang_3plus_goals_pct": round(poh_3plus, 2),
        "in_sample_shot_brier_score": round(brier, 4),
        "top_exact_scorelines_pct": top_scores,
    }


def run_acle_monte_carlo(n_trials=50000, seed=20270216):
    rng = np.random.default_rng(seed)
    idx = {t[0]: i for i, t in enumerate(TEAMS)}
    base_pts = np.array([t[1] for t in TEAMS], dtype=np.int32)
    base_gf = np.array([t[2] for t in TEAMS], dtype=np.int32)
    base_ga = np.array([t[3] for t in TEAMS], dtype=np.int32)
    elos = np.array([t[4] for t in TEAMS], dtype=np.float64)

    pts = np.tile(base_pts, (n_trials, 1))
    gf = np.tile(base_gf, (n_trials, 1))
    ga = np.tile(base_ga, (n_trials, 1))

    sipg_md7_res = np.zeros(n_trials, dtype=np.int32)
    sipg_md8_res = np.zeros(n_trials, dtype=np.int32)

    for home, away in FIXTURES:
        hi, ai = idx[home], idx[away]
        diff = (elos[hi] + 65.0 - elos[ai]) / 400.0
        lam_h = 1.48 * (10 ** (diff * 0.45))
        lam_a = 1.18 * (10 ** (-diff * 0.45))
        gh = rng.poisson(lam_h, size=n_trials)
        ga_m = rng.poisson(lam_a, size=n_trials)
        gf[:, hi] += gh
        ga[:, hi] += ga_m
        gf[:, ai] += ga_m
        ga[:, ai] += gh
        h_win = gh > ga_m
        draw = gh == ga_m
        a_win = gh < ga_m
        pts[:, hi] += np.where(h_win, 3, np.where(draw, 1, 0))
        pts[:, ai] += np.where(a_win, 3, np.where(draw, 1, 0))
        if home == "Shanghai Port":
            sipg_md7_res = np.where(h_win, 3, np.where(draw, 1, 0))
        if away == "Shanghai Port":
            sipg_md8_res = np.where(a_win, 3, np.where(draw, 1, 0))

    gd = gf - ga
    key = pts * 1_000_000 + (gd + 100) * 1_000 + gf + rng.random((n_trials, len(TEAMS))) * 0.1
    order = np.argsort(-key, axis=1)
    sipg_id = idx["Shanghai Port"]
    sipg_ranks = np.where(order == sipg_id)[1] + 1

    q_mask = sipg_ranks <= 8
    q_orders = order[q_mask]
    q_sranks = sipg_ranks[q_mask]
    opp_draw = {t[0]: 0.0 for t in TEAMS}
    for row_ord, sr in zip(q_orders, q_sranks):
        if sr >= 5:
            for seed_pos in range(4):
                opp_draw[TEAMS[row_ord[seed_pos]][0]] += 0.25
        else:
            for unseed_pos in range(4, 8):
                opp_draw[TEAMS[row_ord[unseed_pos]][0]] += 0.25

    n_q = len(q_sranks)
    # Full distribution across all opponents with >0% (no truncation) so sum == 100.0%
    r16_draw_pct = {
        k: round(v / n_q * 100.0, 2)
        for k, v in sorted(opp_draw.items(), key=lambda x: -x[1])
        if v > 0
    }

    return {
        "n_trials": n_trials,
        "sipg_top8_qual_pct": round(float(np.mean(sipg_ranks <= 8) * 100.0), 2),
        "sipg_top4_seeded_pct": round(float(np.mean(sipg_ranks <= 4) * 100.0), 2),
        "qual_1W1L_13pts_pct": round(float(np.mean(sipg_ranks[(sipg_md7_res == 3) & (sipg_md8_res == 0)] <= 8) * 100.0), 2),
        "qual_2D_12pts_pct": round(float(np.mean(sipg_ranks[(sipg_md7_res == 1) & (sipg_md8_res == 1)] <= 8) * 100.0), 2),
        "qual_2L_10pts_pct": round(float(np.mean(sipg_ranks[(sipg_md7_res == 0) & (sipg_md8_res == 0)] <= 8) * 100.0), 2),
        "r16_draw_assumption": "Uniform seeded draw: Ranks 1-4 paired uniformly at random against Ranks 5-8.",
        "r16_seeded_draw_opponent_pct": r16_draw_pct,
        "r16_seeded_draw_sum_pct": round(sum(r16_draw_pct.values()), 2),
    }


def main():
    root = Path(__file__).resolve().parent.parent
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    shot_csv = data_dir / "pohang_vs_sipg_shot_npxg_model.csv"
    all_shots = POHANG_SHOTS + SIPG_SHOTS
    with open(shot_csv, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(all_shots[0].keys()))
        writer.writeheader()
        writer.writerows(all_shots)

    res = {
        "module": "02_bernoulli_and_acle_mc_simulator",
        "pohang_bernoulli_20k": run_pohang_bernoulli(),
        "acle_monte_carlo_50k": run_acle_monte_carlo(),
        "limitations": [
            "Shot-level npxG inputs are event-matched reconstructions calibrated to published totals, not raw optical (x, y) coordinates.",
            "shot_brier_score (0.0789) is an in-sample metric evaluated on the same 22 reconstructed shots.",
            "Non-homogeneous Bernoulli assumes conditional shot independence given npxG (ignores rebound clustering).",
            "Poisson-Elo ACLE simulator uses static pre-winter Elo ratings and fixed 65-pt home advantage; winter transfers/injuries shift true lambdas.",
        ],
    }
    with open(data_dir / "module02_simulation_validation.json", "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
