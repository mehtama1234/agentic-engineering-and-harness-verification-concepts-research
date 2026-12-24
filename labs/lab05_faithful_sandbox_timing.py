"""Lab 05: Tidelet — Noisy Shared Container Timing vs. Isolated Faithful Timing Sandbox."""
from __future__ import annotations
import json
import random

def simulate() -> dict:
    rng = random.Random(2026)
    # 50 optimization rounds comparing a true +8% faster candidate vs baseline (100 ms vs 92 ms)
    rounds = 50
    base_ms, cand_ms = 100.0, 92.0
    noisy_wrong_picks, clean_wrong_picks = 0, 0

    for _ in range(rounds):
        # Shared container has +/- 18% CPU steal jitter
        b_noisy = base_ms * (1.0 + rng.uniform(-0.18, 0.18))
        c_noisy = cand_ms * (1.0 + rng.uniform(-0.18, 0.18))
        if c_noisy >= b_noisy:
            noisy_wrong_picks += 1

        # Tidelet isolated sandbox has +/- 1.5% jitter
        b_clean = base_ms * (1.0 + rng.uniform(-0.015, 0.015))
        c_clean = cand_ms * (1.0 + rng.uniform(-0.015, 0.015))
        if c_clean >= b_clean:
            clean_wrong_picks += 1

    noisy_err_pct = round(noisy_wrong_picks / rounds * 100.0, 2)
    clean_err_pct = round(clean_wrong_picks / rounds * 100.0, 2)
    return {
        "lab_id": "lab05_faithful_sandbox_timing",
        "topic": "Faithful Timing Sandboxes for Autoresearch Agents (Tidelet)",
        "fundamental_limit": "feedback_or_delay",
        "metrics": {
            "optimization_rounds": rounds,
            "true_speedup_pct": 8.0,
            "noisy_sandbox_false_rejects": noisy_wrong_picks,
            "noisy_sandbox_error_pct": noisy_err_pct,
            "isolated_sandbox_false_rejects": clean_wrong_picks,
            "isolated_sandbox_error_pct": clean_err_pct,
        },
        "takeaway": (
            f"Shared-container +/-18% timing jitter rejected true +8% optimizations {noisy_err_pct}% of the time "
            f"({noisy_wrong_picks}/{rounds}), whereas an isolated +/-1.5% timing sandbox cut false rejections to {clean_err_pct}%."
        ),
    }

if __name__ == "__main__":
    print(json.dumps(simulate(), indent=2))
