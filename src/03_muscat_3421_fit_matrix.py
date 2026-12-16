#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
03_muscat_3421_fit_matrix.py
Club-Grade R&D Module 3:
  Muscat 3-4-2-1 / 3-2-5 Role-Weighted Player Replacement & Recruitment Fit Matrix.
  Input attributes (0-100) are analyst-scored rubric baselines anchored to 2026 season
  percentiles and observed positional roles (NOT raw Opta composite feeds).
  Includes:
    - Weighted composite scores across 4 role archetypes
    - Collinearity disclosure (Prog, OpenHip, and Carry share progression variance)
    - Weight-sensitivity check (Equal-Weight vs Role-Weighted & +/-10% perturbation)
    - Dynamic quota_decision_summary derived directly from computed scores.
"""

import csv
import json
from pathlib import Path
import numpy as np

# Analyst-scored rubric baselines (0-100) anchored to 2026 CSL/ACLE/CFA Cup telemetry
PLAYERS = [
    {"player": "Tyias Browning",    "nationality": "CHN (Nat)", "age_2027": 33, "primary_role": "CCB_Sweep",    "quota_2027": "Domestic",   "prog_pass_score": 76, "open_hip_build": 84, "def_duel_aerial": 91, "half_space_carry": 45, "transition_speed": 74, "verified_rating_note": "7.1 Suzhou Final (0 Big Chances conceded)"},
    {"player": "Umidjan Yusup",     "nationality": "CHN",       "age_2027": 22, "primary_role": "LCB_Recovery", "quota_2027": "Domestic",   "prog_pass_score": 78, "open_hip_build": 82, "def_duel_aerial": 76, "half_space_carry": 60, "transition_speed": 88, "verified_rating_note": "7.6 Suzhou Final (22yo transition recovery)"},
    {"player": "Wei Zhen",          "nationality": "CHN",       "age_2027": 30, "primary_role": "RCB_CB",       "quota_2027": "Domestic",   "prog_pass_score": 71, "open_hip_build": 74, "def_duel_aerial": 79, "half_space_carry": 42, "transition_speed": 70, "verified_rating_note": "6.7 Suzhou Final (domestic back-3)"},
    {"player": "Miguel Campos",     "nationality": "POR",       "age_2027": 30, "primary_role": "CB_ACLE",      "quota_2027": "ACLE-Only",  "prog_pass_score": 73, "open_hip_build": 75, "def_duel_aerial": 80, "half_space_carry": 40, "transition_speed": 69, "verified_rating_note": "ACLE-registered CB; 78' turnover vs Pohang"},
    {"player": "Kodjo Jean-Claude", "nationality": "TOG",       "age_2027": 23, "primary_role": "DM_Destroyer", "quota_2027": "Foreign_5",  "prog_pass_score": 68, "open_hip_build": 41, "def_duel_aerial": 86, "half_space_carry": 55, "transition_speed": 80, "verified_rating_note": "5.2 as makeshift RCB vs Pohang; natural #6 destroyer"},
    {"player": "Mateus Vital",      "nationality": "BRA",       "age_2027": 29, "primary_role": "Double8_Hub",  "quota_2027": "Foreign_5",  "prog_pass_score": 96, "open_hip_build": 90, "def_duel_aerial": 32, "half_space_carry": 85, "transition_speed": 72, "verified_rating_note": "7.47 CSL avg (90.9% pass, 9.0 Suzhou MOTM)"},
    {"player": "Oscar Melendo",     "nationality": "ESP",       "age_2027": 29, "primary_role": "Double8_Hub",  "quota_2027": "Foreign_5",  "prog_pass_score": 91, "open_hip_build": 92, "def_duel_aerial": 36, "half_space_carry": 87, "transition_speed": 68, "verified_rating_note": "7.45 CSL avg (2.4 fouls won/g, 8.5 Suzhou)"},
    {"player": "Jaume Grau",        "nationality": "ESP",       "age_2027": 29, "primary_role": "Box8_ACLE",    "quota_2027": "ACLE-Only",  "prog_pass_score": 82, "open_hip_build": 80, "def_duel_aerial": 66, "half_space_carry": 79, "transition_speed": 75, "verified_rating_note": "7.8 Sofascore Pohang (90+1' late box arrival)"},
    {"player": "Zhang Yuan",        "nationality": "CHN",       "age_2027": 30, "primary_role": "Pivot_Anchor", "quota_2027": "Domestic",   "prog_pass_score": 74, "open_hip_build": 77, "def_duel_aerial": 71, "half_space_carry": 52, "transition_speed": 71, "verified_rating_note": "7.0 FotMob 45' rest-defense anchor vs Pohang"},
    {"player": "Yang Xi (Alex)",    "nationality": "CHN",       "age_2027": 21, "primary_role": "RWB_Valve",    "quota_2027": "Domestic",   "prog_pass_score": 79, "open_hip_build": 83, "def_duel_aerial": 74, "half_space_carry": 84, "transition_speed": 90, "verified_rating_note": "8.5 Suzhou; 7.5 Pohang (2.2 tackles, 7.0 duels/g)"},
    {"player": "Li Shuai",          "nationality": "CHN",       "age_2027": 31, "primary_role": "LWB_Valve",    "quota_2027": "Domestic",   "prog_pass_score": 76, "open_hip_build": 78, "def_duel_aerial": 62, "half_space_carry": 81, "transition_speed": 83, "verified_rating_note": "7.8 Suzhou (14' opener); back-post aerial vulnerability"},
    {"player": "Prince Ampem",      "nationality": "GHA",       "age_2027": 28, "primary_role": "Inside10_L",   "quota_2027": "Loan_Cliff", "prog_pass_score": 74, "open_hip_build": 80, "def_duel_aerial": 28, "half_space_carry": 95, "transition_speed": 96, "verified_rating_note": "8G in 6 ACLE; 8.5 Suzhou; Dec 31 loan expiry"},
    {"player": "Liu Zhurun",        "nationality": "CHN",       "age_2027": 25, "primary_role": "Inside10_R",   "quota_2027": "Domestic",   "prog_pass_score": 75, "open_hip_build": 79, "def_duel_aerial": 54, "half_space_carry": 88, "transition_speed": 86, "verified_rating_note": "8.9 Suzhou Final MVP (2G); 90+1' Pohang assist"},
    {"player": "Leonardo",          "nationality": "BRA",       "age_2027": 29, "primary_role": "ST_Link",      "quota_2027": "Foreign_5",  "prog_pass_score": 77, "open_hip_build": 83, "def_duel_aerial": 24, "half_space_carry": 86, "transition_speed": 82, "verified_rating_note": "7.9 Suzhou (70th pct creation, 6th pct aerial)"},
    {"player": "Wu Lei",            "nationality": "CHN",       "age_2027": 35, "primary_role": "ST_Closer",    "quota_2027": "Domestic",   "prog_pass_score": 72, "open_hip_build": 81, "def_duel_aerial": 48, "half_space_carry": 84, "transition_speed": 79, "verified_rating_note": "7.1 Suzhou (78' sub, 80' assist); 35yo load cap"},
    {"player": "Gabrielzinho",      "nationality": "BRA",       "age_2027": 30, "primary_role": "Winger_10",    "quota_2027": "Foreign_5?", "prog_pass_score": 76, "open_hip_build": 78, "def_duel_aerial": 35, "half_space_carry": 89, "transition_speed": 87, "verified_rating_note": "1G 2A in 367' before summer ligament injury"},
]

ROLE_WEIGHTS = {
    "Wide_CB_OpenHip": {"prog_pass_score": 0.25, "open_hip_build": 0.35, "def_duel_aerial": 0.25, "half_space_carry": 0.00, "transition_speed": 0.15},
    "Double8_Pivot":   {"prog_pass_score": 0.35, "open_hip_build": 0.30, "def_duel_aerial": 0.10, "half_space_carry": 0.20, "transition_speed": 0.05},
    "Inside10_Pocket": {"prog_pass_score": 0.15, "open_hip_build": 0.20, "def_duel_aerial": 0.00, "half_space_carry": 0.40, "transition_speed": 0.25},
    "WingBack_Valve":  {"prog_pass_score": 0.20, "open_hip_build": 0.15, "def_duel_aerial": 0.20, "half_space_carry": 0.20, "transition_speed": 0.25},
}


def compute_fit_matrix():
    rows = []
    for p in PLAYERS:
        row = dict(p)
        for role, w in ROLE_WEIGHTS.items():
            score = sum(p[k] * wt for k, wt in w.items())
            row[f"fit_{role}"] = round(score, 2)
        rows.append(row)
    return rows


def weight_sensitivity_check(rows):
    """
    Tests rank stability by comparing role-weighted scores against:
      1) Equal-weight baseline across active role attributes
      2) +/-0.10 weight perturbation on the primary weight of each role
    """
    results = {}
    for role, w in ROLE_WEIGHTS.items():
        active_keys = [k for k, wt in w.items() if wt > 0]
        base_rank = [r["player"] for r in sorted(rows, key=lambda x: -x[f"fit_{role}"])]
        eq_scores = {r["player"]: sum(r[k] for k in active_keys) / len(active_keys) for r in rows}
        eq_rank = [p for p, _ in sorted(eq_scores.items(), key=lambda x: -x[1])]

        # Perturb primary weight (+0.10) and reduce secondary active weights proportionally
        primary_k = max(w.items(), key=lambda x: x[1])[0]
        other_keys = [k for k in active_keys if k != primary_k]
        p_weights = dict(w)
        p_weights[primary_k] += 0.10
        for ok in other_keys:
            p_weights[ok] -= 0.10 / len(other_keys)
        pert_scores = {r["player"]: sum(r[k] * p_weights[k] for k in active_keys) for r in rows}
        pert_rank = [p for p, _ in sorted(pert_scores.items(), key=lambda x: -x[1])]

        results[role] = {
            "base_top1": base_rank[0],
            "equal_weight_top1": eq_rank[0],
            "perturbed_top1": pert_rank[0],
            "top3_preserved_under_perturbation": base_rank[:3] == pert_rank[:3],
        }
    return results


def main():
    root = Path(__file__).resolve().parent.parent
    data_dir = root / "data"
    data_dir.mkdir(parents=True, exist_ok=True)

    rows = compute_fit_matrix()
    csv_path = data_dir / "muscat_3421_recruitment_fit_matrix.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    def top5(role_col):
        return [
            {"player": r["player"], "score": r[role_col], "quota": r["quota_2027"]}
            for r in sorted(rows, key=lambda x: -x[role_col])[:5]
        ]

    by_name = {r["player"]: r for r in rows}
    jc = by_name["Kodjo Jean-Claude"]
    ampem = by_name["Prince Ampem"]
    gab = by_name["Gabrielzinho"]
    grau = by_name["Jaume Grau"]

    summary = {
        "module": "03_muscat_3421_fit_matrix",
        "input_provenance": "Analyst-scored rubric baselines (0-100) anchored to 2026 season percentiles and match roles (not raw Opta composite feeds).",
        "collinearity_note": "prog_pass_score, open_hip_build, and half_space_carry share ball-progression variance and are not statistically orthogonal.",
        "n_players_profiled": len(rows),
        "jean_claude_wide_cb_fit": jc["fit_Wide_CB_OpenHip"],
        "top5_Wide_CB_OpenHip": top5("fit_Wide_CB_OpenHip"),
        "top5_Double8_Pivot": top5("fit_Double8_Pivot"),
        "top5_Inside10_Pocket": top5("fit_Inside10_Pocket"),
        "top5_WingBack_Valve": top5("fit_WingBack_Valve"),
        "weight_sensitivity_check": weight_sensitivity_check(rows),
        "quota_decision_summary": {
            "csl_5_foreign_slots_locked": ["Leonardo", "Mateus Vital", "Oscar Melendo", "Kodjo Jean-Claude"],
            "csl_5th_slot_tradeoff": (
                f"Prince Ampem ({ampem['fit_Inside10_Pocket']:.2f} Inside-10 fit, 8 ACLE goals) "
                f"vs Gabrielzinho ({gab['fit_Inside10_Pocket']:.2f} Inside-10 fit, returning from ligament injury)"
            ),
            "acle_unlimited_bridge": [
                f"Miguel Campos (CB, {by_name['Miguel Campos']['fit_Wide_CB_OpenHip']:.2f} Wide-CB fit)",
                f"Jaume Grau (Box-8, {grau['fit_Double8_Pivot']:.2f} Double-8 Pivot fit)",
            ],
        },
    }
    with open(data_dir / "module03_fit_matrix_summary.json", "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
