"""Lab 08: Unreviewed Agent Merges (~50%) — Automated Pre-Merge CI + Foresight Check."""
from __future__ import annotations
import json

def simulate() -> dict:
    # 200 agent PRs; 50% merged without second human review (State of Agentic Engineering 2026)
    # 12% of raw agent PRs contain a regression or security defect
    total_prs = 200
    unreviewed_prs = 100
    defect_rate = 0.12
    raw_defects_in_unreviewed = int(round(unreviewed_prs * defect_rate))  # 12 escaped defects

    # Automated pre-merge gate (unit + invariant tests + static security + diff budget) catches 92%
    caught_by_gate = int(round(raw_defects_in_unreviewed * 0.92))
    escaped_with_gate = raw_defects_in_unreviewed - caught_by_gate
    escape_reduction_pct = round((1.0 - escaped_with_gate / raw_defects_in_unreviewed) * 100.0, 2)

    return {
        "lab_id": "lab08_unreviewed_merge_gates",
        "topic": "Unreviewed Merge Risk, Terminal Workflows and Marathon Foresight",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "total_agent_prs": total_prs,
            "unreviewed_merge_share_pct": 50.0,
            "ungated_escaped_defects": raw_defects_in_unreviewed,
            "premerge_gate_caught_defects": caught_by_gate,
            "gated_escaped_defects": escaped_with_gate,
            "escaped_defect_reduction_pct": escape_reduction_pct,
        },
        "takeaway": (
            f"When 50% of agent PRs merge without second-human review, ungated workflows ship {raw_defects_in_unreviewed} defects "
            f"per 100 PRs; automated pre-merge invariant and security gates cut escaped defects by {escape_reduction_pct}% (to {escaped_with_gate})."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
