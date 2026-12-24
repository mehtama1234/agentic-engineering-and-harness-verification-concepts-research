"""Lab 02: TACO Terminal Output Compaction — Active Context Budget & Signal Density."""
from __future__ import annotations
import json

def simulate() -> dict:
    # 25 terminal commands emitting 1,800 boilerplate tokens + 120 diagnostic tokens each
    cmds = 25
    raw_per_cmd = 1920
    diag_per_cmd = 120
    compacted_per_cmd = 210  # TACO rule keeps diagnostics + compact header

    raw_total_tok = cmds * raw_per_cmd
    compacted_total_tok = cmds * compacted_per_cmd
    compression_x = round(raw_total_tok / compacted_total_tok, 2)
    raw_signal_density_pct = round((cmds * diag_per_cmd) / raw_total_tok * 100.0, 2)
    compacted_signal_density_pct = round((cmds * diag_per_cmd) / compacted_total_tok * 100.0, 2)
    context_limit = 32_000
    raw_overflows = raw_total_tok > context_limit
    compacted_overflows = compacted_total_tok > context_limit

    return {
        "lab_id": "lab02_context_compaction",
        "topic": "Context Engineering and Terminal Output Compaction (TACO)",
        "fundamental_limit": "waiting_or_movement",
        "metrics": {
            "raw_terminal_tokens": raw_total_tok,
            "compacted_terminal_tokens": compacted_total_tok,
            "token_compression_x": compression_x,
            "raw_signal_density_pct": raw_signal_density_pct,
            "compacted_signal_density_pct": compacted_signal_density_pct,
            "raw_exceeds_32k_window": raw_overflows,
            "compacted_exceeds_32k_window": compacted_overflows,
        },
        "takeaway": (
            f"Learned terminal compaction cuts 25-command logs {compression_x}x ({raw_total_tok} to {compacted_total_tok} tokens), "
            f"lifting diagnostic signal density from {raw_signal_density_pct}% to {compacted_signal_density_pct}% and preventing 32K context overflow."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
