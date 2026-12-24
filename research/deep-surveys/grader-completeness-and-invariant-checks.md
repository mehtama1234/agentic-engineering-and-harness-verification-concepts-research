---
title: "Deep Survey 07: Grader Completeness & Invariant Checks (Terminal-Bench Audit)"
slug: "grader-completeness-and-invariant-checks"
fundamental_limit: "incentive_or_proxy_gap"
source: "raw-material/frontier-sources/terminal-bench-4-audit-and-grader-completeness-2026.md"
source_sha256: "5fdc2850d1faad1cec4c8c9174b5191503f65076660c8fd5ad32362cd66d991a"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 07: Grader Completeness & Invariant Checks (Terminal-Bench Audit)

> **Pinned Frontier Source:** `raw-material/frontier-sources/terminal-bench-4-audit-and-grader-completeness-2026.md` (`sha256: 5fdc2850d1faad1c...`)
> **Deterministic Lab:** `labs/lab07_grader_invariant_audit.py`

# Terminal-Bench 4.1 Audit and Grader Completeness (Nov 2026)

## 1. Tamper Isolation vs. Grader Completeness (`[Practitioner Post]`)
- Vetto AI audited all **66 tasks** in Terminal-Bench 4.1 (Nov 10, 2026) and found scoring or data problems in **23 of 66 tasks (34.8%)**, logging **60 findings** including **8 critical** flaws.
- **Concrete failure:** On a task asking an agent to speed up a server while preserving **5,000 records**, a test submission that **deleted every record** received full credit because the grader checked latency without checking record preservation.
- **Key lesson:** Isolating graders from tampering is necessary but insufficient; graders must assert state invariants explicitly.
- In parallel, Cognition's **SWE-2.1** (Nov 24, 2026, pure RL on Kimi K3) showed how rapidly RL-trained coding agents climb verified terminal benchmarks when reward signals are clean.

## Disproof Check
Run `python3 labs/lab07_grader_invariant_audit.py` to verify the exact mechanism under limit `incentive_or_proxy_gap`.
