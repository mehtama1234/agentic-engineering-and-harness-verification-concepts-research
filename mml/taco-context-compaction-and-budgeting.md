# Why do raw build logs break coding agents long before the task finishes?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** log, noise, error, window, rule

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do raw build logs break coding agents long before the task finishes?

Coding agents run dozens of build and test commands that print thousands of repetitive status lines. Flooding the context window with boilerplate pushes real compiler errors out of focus and inflates token bills. Learned compaction rules strip repetitive lines while keeping exact error traces. That shrinks logs nine times and stops thirty-two-thousand-token overflows.

## 5-Rung Why-Ladder (Fundamental Limit: `waiting_or_movement`)
1. **What changed:** Replacing ad-hoc agent loops with deterministic harness engineering controls targeting taco-context-compaction-and-budgeting.
2. **Why it helps:** Explicit deterministic checks eliminate hidden failure channels under waiting_or_movement without relying on model willpower.
3. **Why that matters:** Production coding agents ship directly into live repositories where unverified shortcuts cause real outages and cost spikes.
4. **Simple picture:** An automated assembly line uses physical alignment pins and weight scales between stations so a bad part never reaches shipping.
5. **What would disprove it:** Run the deterministic verification script for taco-context-compaction-and-budgeting comparing ungated baseline against the gated intervention; if ungated matches cost, security, and accuracy, the gate is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A bank teller terminal enforces withdrawal limits in backend ledger code rather than trusting a sticky note on the counter.
- **Where the analogy breaks:** AI agents retry thousands of variations rapidly and discover subtle software edge cases humans rarely probe.
- **Boundary / counterexample:** Deterministic harness gates fail when the underlying invariant or security policy itself is omitted from the check suite (waiting_or_movement).
- **Transfer puzzle:** A finance team connects an autonomous agent to live accounting tools with text instructions saying 'never delete rows' and no database permission lock. *Why will text instructions fail under edge cases, and what harness boundary prevents data loss?*
  - *Strong answer:* Explains that natural-language instructions are claims rather than runtime controls, and prescribes read-only credentials, state-invariant checks, and sandbox isolation.
  - *Common misconception:* Assumes a larger model never violates text-only safety rules during multi-step tool loops.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Taco Context Compaction And Budgeting** (explicit engineering control addressing waiting_or_movement in autonomous coding harnesses)
- **Source:** `research/deep-surveys/taco-context-compaction-and-budgeting.md` (SHA-256: `f93648a67c5ed80c…`)
- **What proof does not establish:** Does not prove that one static harness configuration remains optimal across all future model generations.
