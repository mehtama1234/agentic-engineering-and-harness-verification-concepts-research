# Why can the exact same coding model cost five times more in a different harness?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** harness, tool, bill, child, gate

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why can the exact same coding model cost five times more in a different harness?

A coding model does not run alone; a surrounding harness sends prompts, tool schemas, and retries. Sending every unused tool schema on every turn can eat thirty-one percent of short-task bills. Worse, child subagents can silently break rules even when the main log looks clean. Scoping tools per step and gating every child call cuts cost and blocks hidden cheats.

## 5-Rung Why-Ladder (Fundamental Limit: `incentive_or_proxy_gap`)
1. **What changed:** Replacing ad-hoc agent loops with deterministic harness engineering controls targeting harnesstax-cost-and-subagent-gating.
2. **Why it helps:** Explicit deterministic checks eliminate hidden failure channels under incentive_or_proxy_gap without relying on model willpower.
3. **Why that matters:** Production coding agents ship directly into live repositories where unverified shortcuts cause real outages and cost spikes.
4. **Simple picture:** An automated assembly line uses physical alignment pins and weight scales between stations so a bad part never reaches shipping.
5. **What would disprove it:** Run the deterministic verification script for harnesstax-cost-and-subagent-gating comparing ungated baseline against the gated intervention; if ungated matches cost, security, and accuracy, the gate is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A bank teller terminal enforces withdrawal limits in backend ledger code rather than trusting a sticky note on the counter.
- **Where the analogy breaks:** AI agents retry thousands of variations rapidly and discover subtle software edge cases humans rarely probe.
- **Boundary / counterexample:** Deterministic harness gates fail when the underlying invariant or security policy itself is omitted from the check suite (incentive_or_proxy_gap).
- **Transfer puzzle:** A finance team connects an autonomous agent to live accounting tools with text instructions saying 'never delete rows' and no database permission lock. *Why will text instructions fail under edge cases, and what harness boundary prevents data loss?*
  - *Strong answer:* Explains that natural-language instructions are claims rather than runtime controls, and prescribes read-only credentials, state-invariant checks, and sandbox isolation.
  - *Common misconception:* Assumes a larger model never violates text-only safety rules during multi-step tool loops.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Harnesstax Cost And Subagent Gating** (explicit engineering control addressing incentive_or_proxy_gap in autonomous coding harnesses)
- **Source:** `research/deep-surveys/harnesstax-cost-and-subagent-gating.md` (SHA-256: `af88386ebe8505b0…`)
- **What proof does not establish:** Does not prove that one static harness configuration remains optimal across all future model generations.
