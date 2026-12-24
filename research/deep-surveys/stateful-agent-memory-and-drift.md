---
title: "Deep Survey 06: Stateful Environments & Long-Horizon Agent Memory"
slug: "stateful-agent-memory-and-drift"
fundamental_limit: "sample_support"
source: "raw-material/frontier-sources/cte-bench-worldmemarena-stateful-agent-memory-2026.md"
source_sha256: "92339882b8f01c539e25e5e8ebb4f4be56c3e20492da0fc2f803c70bad864d58"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 06: Stateful Environments & Long-Horizon Agent Memory

> **Pinned Frontier Source:** `raw-material/frontier-sources/cte-bench-worldmemarena-stateful-agent-memory-2026.md` (`sha256: 92339882b8f01c53...`)
> **Deterministic Lab:** `labs/lab06_stateful_agent_memory.py`

# CTE-Bench and WorldMemArena: Stateful Agent Memory (NeurIPS 2026)

## 1. Stateful Evaluation Beyond Single-Turn Prompts (`[Published Paper / Practitioner Post]`)
- **CTE-Bench (NeurIPS 2026, `arXiv:2609.36647`):** Demonstrates that long-running agents require stateful, persistent execution environments rather than stateless one-shot tool calls.
- **WorldMemArena (NeurIPS 2026, `arXiv:2605.29341`):** Evaluates whether autonomous agents retain, update, and retrieve cross-session memory accurately without silent state staleness or contradiction.

## Disproof Check
Run `python3 labs/lab06_stateful_agent_memory.py` to verify the exact mechanism under limit `sample_support`.
