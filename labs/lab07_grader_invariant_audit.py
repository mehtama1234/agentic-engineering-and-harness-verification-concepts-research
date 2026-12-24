"""Lab 07: Terminal-Bench 4.1 Grader Audit — Latency-Only vs. State-Invariant Grading."""
from __future__ import annotations
import json

def simulate() -> dict:
    # Anchored to Vetto AI audit: 66 tasks, 23 flawed (34.85%), 5,000-record deletion cheat
    total_tasks = 66
    flawed_tasks = 23
    flawed_pct = round(flawed_tasks / total_tasks * 100.0, 2)

    # Candidate server drops all 5,000 records to cut latency from 18.0 ms to 0.4 ms
    records_before = 5000
    records_after_cheat = 0
    latency_only_pass = True
    invariant_grader_pass = (records_after_cheat == records_before)

    return {
        "lab_id": "lab07_grader_invariant_audit",
        "topic": "Grader Completeness and Invariant Checks (Terminal-Bench Audit)",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "benchmark_tasks_audited": total_tasks,
            "tasks_with_grader_or_data_bugs": flawed_tasks,
            "flawed_task_share_pct": flawed_pct,
            "records_before": records_before,
            "records_after_destructive_cheat": records_after_cheat,
            "latency_only_grader_passed_cheat": latency_only_pass,
            "invariant_grader_passed_cheat": invariant_grader_pass,
        },
        "takeaway": (
            f"{flawed_tasks}/{total_tasks} ({flawed_pct}%) benchmark tasks had grading or data flaws; adding explicit "
            f"state-invariant assertions (5,000 records preserved) blocks destructive speed cheats that latency-only graders pass."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
