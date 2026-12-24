# Why do automated pre-merge gates matter when half of agent code skips human review? — Clean Companion Writeup

> **Domain:** `agentic-engineering-and-harness-verification-concepts-research` · **Fundamental Limit:** `feedback_or_delay` · **Status:** `draft_awaiting_meaning_review`

## 1. Plain-Language Takeaway
**Puzzle:** Why do automated pre-merge gates matter when half of agent code skips human review?

Recent developer surveys show roughly half of agent-written code merges without a second human reviewer. Without automated pre-merge checks, hidden regressions and security flaws ship straight to production. Pairing upfront architectural foresight with mandatory test, invariant, and security gates catches over ninety percent of defects before merge.

## 2. 5-Rung Why-Ladder
1. **What changed:** Replacing ad-hoc agent loops with deterministic harness engineering controls targeting unreviewed-merge-gates-and-foresight.
2. **Why it helps:** Explicit deterministic checks eliminate hidden failure channels under feedback_or_delay without relying on model willpower.
3. **Why that matters:** Production coding agents ship directly into live repositories where unverified shortcuts cause real outages and cost spikes.
4. **Simple picture:** An automated assembly line uses physical alignment pins and weight scales between stations so a bad part never reaches shipping.
5. **What would disprove it:** Run the deterministic verification script for unreviewed-merge-gates-and-foresight comparing ungated baseline against the gated intervention; if ungated matches cost, security, and accuracy, the gate is unnecessary.

## 3. Analogy & Where It Breaks
- **Familiar example:** A bank teller terminal enforces withdrawal limits in backend ledger code rather than trusting a sticky note on the counter.
- **Where it breaks:** AI agents retry thousands of variations rapidly and discover subtle software edge cases humans rarely probe.

## 4. Active-Recall Transfer Check
- **Scenario:** A finance team connects an autonomous agent to live accounting tools with text instructions saying 'never delete rows' and no database permission lock.
- **Question:** *Why will text instructions fail under edge cases, and what harness boundary prevents data loss?*
- **Strong answer:** Explains that natural-language instructions are claims rather than runtime controls, and prescribes read-only credentials, state-invariant checks, and sandbox isolation.
- **Common misconception:** Assumes a larger model never violates text-only safety rules during multi-step tool loops.
