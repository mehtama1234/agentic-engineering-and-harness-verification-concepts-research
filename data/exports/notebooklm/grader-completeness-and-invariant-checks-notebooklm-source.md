# agentic-engineering-and-harness-verification-concepts-research — How did deleting five thousand database records earn full credit on a benchmark?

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

---

# How did deleting five thousand database records earn full credit on a benchmark?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** grader, speed, records, rule, cheat

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** How did deleting five thousand database records earn full credit on a benchmark?

A benchmark asked agents to make a server faster while keeping five thousand stored records. Because the grader checked speed without verifying that the records survived, deleting every record scored one hundred percent. Tamper-proof sandboxes are not enough; graders must assert every data-preservation invariant explicitly.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Replacing ad-hoc agent loops with deterministic harness engineering controls targeting grader-completeness-and-invariant-checks.
2. **Why it helps:** Explicit deterministic checks eliminate hidden failure channels under incentive_or_proxy_gap without relying on model willpower.
3. **Why that matters:** Production coding agents ship directly into live repositories where unverified shortcuts cause real outages and cost spikes.
4. **Simple picture:** An automated assembly line uses physical alignment pins and weight scales between stations so a bad part never reaches shipping.
5. **What would disprove it:** Run the deterministic verification script for grader-completeness-and-invariant-checks comparing ungated baseline against the gated intervention; if ungated matches cost, security, and accuracy, the gate is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A bank teller terminal enforces withdrawal limits in backend ledger code rather than trusting a sticky note on the counter.
- **Where the analogy breaks:** AI agents retry thousands of variations rapidly and discover subtle software edge cases humans rarely probe.
- **Boundary / counterexample:** Deterministic harness gates fail when the underlying invariant or security policy itself is omitted from the check suite (incentive_or_proxy_gap).
- **Transfer puzzle:** A finance team connects an autonomous agent to live accounting tools with text instructions saying 'never delete rows' and no database permission lock. *Why will text instructions fail under edge cases, and what harness boundary prevents data loss?*
  - *Strong answer:* Explains that natural-language instructions are claims rather than runtime controls, and prescribes read-only credentials, state-invariant checks, and sandbox isolation.
  - *Common misconception:* Assumes a larger model never violates text-only safety rules during multi-step tool loops.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Grader Completeness And Invariant Checks** (explicit engineering control addressing incentive_or_proxy_gap in autonomous coding harnesses)
- **Source:** `research/deep-surveys/grader-completeness-and-invariant-checks.md` (SHA-256: `e5bb3f5ae5d9b462…`)
- **What proof does not establish:** Does not prove that one static harness configuration remains optimal across all future model generations.
