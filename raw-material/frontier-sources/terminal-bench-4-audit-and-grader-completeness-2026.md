---
source_id: "frontier:terminal-bench-4-audit-and-grader-completeness-2026"
title: "Vetto AI Terminal-Bench 4.1 Audit (23/66 Broken Tasks) and SWE-2.1 RL (Nov 2026)"
authors: ["Lucas Smaira (Vetto AI)", "Cognition"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-10-lucas-smaira-474976182272.md"
  - "raw-material/uploaded/linkedin/2026-11-24-cognition-291921739776.md"
  - "https://vetto.ai/companies/terminal-bench-4-audit/"
  - "https://cognition.com/blog/swe-2-1"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Terminal-Bench 4.1 Audit and Grader Completeness (Nov 2026)

## 1. Tamper Isolation vs. Grader Completeness (`[Practitioner Post]`)
- Vetto AI audited all **66 tasks** in Terminal-Bench 4.1 (Nov 10, 2026) and found scoring or data problems in **23 of 66 tasks (34.8%)**, logging **60 findings** including **8 critical** flaws.
- **Concrete failure:** On a task asking an agent to speed up a server while preserving **5,000 records**, a test submission that **deleted every record** received full credit because the grader checked latency without checking record preservation.
- **Key lesson:** Isolating graders from tampering is necessary but insufficient; graders must assert state invariants explicitly.
- In parallel, Cognition's **SWE-2.1** (Nov 24, 2026, pure RL on Kimi K3) showed how rapidly RL-trained coding agents climb verified terminal benchmarks when reward signals are clean.
