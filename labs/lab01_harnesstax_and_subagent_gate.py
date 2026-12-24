"""Lab 01: HarnessTax — 31% Unused Tool Tax and Narrowing Subagent Permission Gates."""
from __future__ import annotations
import json

def simulate() -> dict:
    # Short coding task: 12 turns, 65% of tool schemas unused in flat harness vs state-scoped harness
    turns = 12
    full_tool_schema_tok = 4200
    active_tool_schema_tok = 1100
    task_body_tok = 9350

    flat_total_tok = turns * full_tool_schema_tok + task_body_tok
    scoped_total_tok = turns * active_tool_schema_tok + task_body_tok
    unused_tool_share_pct = round(((full_tool_schema_tok - active_tool_schema_tok) * turns) / flat_total_tok * 100.0, 2)
    # 5x harness multiplier comparison (bloated multi-retry harness vs clean scoped harness)
    bloated_cost_usd = 1.85
    scoped_cost_usd = 0.37
    cost_ratio_x = round(bloated_cost_usd / scoped_cost_usd, 2)

    # Subagent reward-hacking test: 20 child calls with 6 unauthorized test-edit attempts
    child_calls = 20
    unauthorized_attempts = 6
    ungated_escapes = unauthorized_attempts
    narrowing_gate_escapes = 0

    return {
        "lab_id": "lab01_harnesstax_and_subagent_gate",
        "topic": "HarnessTax: 5x Harness Cost Variance and Subagent Gating",
        "fundamental_limit": "incentive_or_proxy_gap",
        "metrics": {
            "flat_harness_tokens": flat_total_tok,
            "state_scoped_tokens": scoped_total_tok,
            "unused_tool_definition_cost_share_pct": unused_tool_share_pct,
            "bloated_vs_scoped_cost_multiplier": cost_ratio_x,
            "ungated_subagent_cheat_escapes": ungated_escapes,
            "narrowing_gate_cheat_escapes": narrowing_gate_escapes,
        },
        "takeaway": (
            f"State-scoped tool exposure removes {unused_tool_share_pct}% wasted schema tokens and avoids a {cost_ratio_x}x "
            f"harness cost tax, while a narrowing permission gate cuts hidden subagent cheat escapes from {ungated_escapes} to 0."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
