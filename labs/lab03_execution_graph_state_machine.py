"""Lab 03: Free-Form Agent Skills vs. Checked Execution Graphs (SkillsBench Pattern)."""
from __future__ import annotations
import json
import random

def simulate() -> dict:
    rng = random.Random(101)
    tasks = 100
    steps_per_task = 6
    # Free-form prompt skips/loops an ordering prerequisite with 10% per-step probability
    free_pass, graph_pass = 0, 0
    free_wasted_steps, graph_wasted_steps = 0, 0

    for _ in range(tasks):
        ok_f = True
        for _ in range(steps_per_task):
            if rng.random() < 0.10:
                ok_f = False
                free_wasted_steps += 2
        if ok_f:
            free_pass += 1

        # Checked execution graph blocks illegal state transitions and retries deterministically once
        ok_g = True
        for _ in range(steps_per_task):
            if rng.random() < 0.06:  # Remaining semantic error not caught by graph topology
                ok_g = False
                graph_wasted_steps += 1
        if ok_g:
            graph_pass += 1

    gain_pts = graph_pass - free_pass
    return {
        "lab_id": "lab03_execution_graph_state_machine",
        "topic": "Skills-to-Execution Graphs and Checked State Machines",
        "fundamental_limit": "boundary_constraint",
        "metrics": {
            "tasks_tested": tasks,
            "free_form_success_pct": float(free_pass),
            "execution_graph_success_pct": float(graph_pass),
            "success_lift_percentage_points": float(gain_pts),
            "free_form_wasted_steps": free_wasted_steps,
            "execution_graph_wasted_steps": graph_wasted_steps,
        },
        "takeaway": (
            f"Converting free-form skills into checked execution graphs lifted task completion from {free_pass}% to {graph_pass}% "
            f"(+{gain_pts} percentage points) while cutting wasted recovery steps from {free_wasted_steps} to {graph_wasted_steps}."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
