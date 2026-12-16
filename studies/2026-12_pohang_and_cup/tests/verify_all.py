#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
tests/verify_all.py
Executes all three Club_RnD_v2 scripts, consolidates club_rnd_v2_validation_summary.json,
and asserts zero code-to-text/JSON drift, zero unslopped prose violations, and zero
unobservable optical-tracking pseudo-precision.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
DATA = ROOT / "data"
REPORTS = ROOT / "reports"


def run_script(name: str):
    path = SRC / name
    res = subprocess.run([sys.executable, str(path)], capture_output=True, text=True, check=True)
    return res.stdout


def main():
    print("1. Executing src/ scripts...")
    run_script("01_possession_regime_elasticity.py")
    run_script("02_bernoulli_and_acle_mc_simulator.py")
    run_script("03_muscat_3421_fit_matrix.py")

    m1 = json.loads((DATA / "module01_elasticity_validation.json").read_text(encoding="utf-8"))
    m2 = json.loads((DATA / "module02_simulation_validation.json").read_text(encoding="utf-8"))
    m3 = json.loads((DATA / "module03_fit_matrix_summary.json").read_text(encoding="utf-8"))
    vp = json.loads((DATA / "video_indexed_micro_phases.json").read_text(encoding="utf-8"))

    # Consolidate validation summary JSON
    consolidated = {
        "report_version": "Club_RnD_v2.0",
        "generated_date": "2026-12-15",
        "module_01_elasticity": m1,
        "module_02_simulations": m2,
        "module_03_recruitment_fit": m3,
        "micro_phase_count": vp["n_sequences"],
    }
    (DATA / "club_rnd_v2_validation_summary.json").write_text(
        json.dumps(consolidated, indent=2), encoding="utf-8"
    )

    print("2. Checking mathematical & JSON invariants...")
    # R16 opponent probabilities must sum to 100.0% (+/- 0.15% rounding tolerance)
    r16_sum = sum(m2["acle_monte_carlo_50k"]["r16_seeded_draw_opponent_pct"].values())
    assert 99.85 <= r16_sum <= 100.15, f"R16 draw sum {r16_sum} != 100%"

    # Check WingBack_Valve top 5 matches exact computed scores
    wb_top5 = m3["top5_WingBack_Valve"]
    assert wb_top5[0]["player"] == "Yang Xi (Alex)" and wb_top5[0]["score"] == 82.35
    assert wb_top5[1]["player"] == "Umidjan Yusup" and wb_top5[1]["score"] == 77.10
    assert wb_top5[2]["player"] == "Liu Zhurun" and wb_top5[2]["score"] == 76.75
    assert wb_top5[3]["player"] == "Li Shuai" and wb_top5[3]["score"] == 76.25
    assert wb_top5[4]["player"] == "Jaume Grau" and wb_top5[4]["score"] == 76.15

    # Check quota_decision_summary matches computed scores (no 89.0/84.7/79.35 drift)
    q_sum = json.dumps(m3["quota_decision_summary"])
    assert "89.10" in q_sum and "84.35" in q_sum and "78.85" in q_sum and "74.85" in q_sum, q_sum

    # Check video micro-phases have no 2H_Transition placeholder
    vp_str = json.dumps(vp)
    assert "2H_Transition" not in vp_str

    print("3. Checking Markdown prose & code-to-text parity...")
    repo_root = ROOT.parent.parent
    md_files = [
        ROOT / "README.md",
        REPORTS / "Part1_Game_Model_and_Video_Cues.md",
        REPORTS / "Part2_Recruitment_Fit_and_Model_Validation.md",
        REPORTS / "Part3_Video_MicroPhases_and_Appendix.md",
    ]
    for shared_md in [repo_root / "README.md", repo_root / "METHODOLOGY.md"]:
        if shared_md.exists():
            md_files.append(shared_md)
    banned_tokens = [
        "\u2014",       # em-dash
        "\u2019",       # curly apostrophe
        "Closed-Hip Tax",
        "+4 GD moat",
        "82.55",
        "76.45",
        "76.60",
        "89.0",
        "84.7",
        "79.35",
        "36m",
        "0.75s",
        "655",
        "five orthogonal dimensions",
    ]
    for mf in md_files:
        txt = mf.read_text(encoding="utf-8")
        # Check no standalone horizontal rule lines
        for line_no, line in enumerate(txt.splitlines(), 1):
            assert not re.match(r"^\s*[-_]{3,}\s*$", line), f"Horizontal rule in {mf.name}:{line_no}"
        for tok in banned_tokens:
            assert tok not in txt, f"Banned/drifted token '{tok}' found in {mf.name}"

    p1 = (REPORTS / "Part1_Game_Model_and_Video_Cues.md").read_text(encoding="utf-8")
    p2 = (REPORTS / "Part2_Recruitment_Fit_and_Model_Validation.md").read_text(encoding="utf-8")
    assert "+18.6 pp" in p1 and "+18.3 pp" in p1
    assert "82.35" in p2 and "77.10" in p2 and "76.75" in p2 and "76.25" in p2 and "76.15" in p2
    assert "75.07%" in p2 and "94.42%" in p2 and "0.1637" in p2

    print("ALL VERIFICATION CHECKS PASSED (exit 0).")


if __name__ == "__main__":
    main()
