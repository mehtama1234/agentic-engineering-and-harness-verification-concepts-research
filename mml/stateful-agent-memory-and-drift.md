# Why do long-running agents act on outdated facts even when they write summaries?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** state, change, stale, version, verify

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do long-running agents act on outdated facts even when they write summaries?

Long-running tasks mutate files, database rows, and tickets across many sessions. Plain-text memory summaries quickly go stale when an underlying resource changes outside the summary. Storing version hashes and verifying current state before every write eliminates stale-action errors across forty-step workflows.

## 5-Rung Why-Ladder (Fundamental Limit: `sample_support`)
1. **What changed:** Replacing ad-hoc agent loops with deterministic harness engineering controls targeting stateful-agent-memory-and-drift.
2. **Why it helps:** Explicit deterministic checks eliminate hidden failure channels under sample_support without relying on model willpower.
3. **Why that matters:** Production coding agents ship directly into live repositories where unverified shortcuts cause real outages and cost spikes.
4. **Simple picture:** An automated assembly line uses physical alignment pins and weight scales between stations so a bad part never reaches shipping.
5. **What would disprove it:** Run the deterministic verification script for stateful-agent-memory-and-drift comparing ungated baseline against the gated intervention; if ungated matches cost, security, and accuracy, the gate is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A bank teller terminal enforces withdrawal limits in backend ledger code rather than trusting a sticky note on the counter.
- **Where the analogy breaks:** AI agents retry thousands of variations rapidly and discover subtle software edge cases humans rarely probe.
- **Boundary / counterexample:** Deterministic harness gates fail when the underlying invariant or security policy itself is omitted from the check suite (sample_support).
- **Transfer puzzle:** A finance team connects an autonomous agent to live accounting tools with text instructions saying 'never delete rows' and no database permission lock. *Why will text instructions fail under edge cases, and what harness boundary prevents data loss?*
  - *Strong answer:* Explains that natural-language instructions are claims rather than runtime controls, and prescribes read-only credentials, state-invariant checks, and sandbox isolation.
  - *Common misconception:* Assumes a larger model never violates text-only safety rules during multi-step tool loops.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Stateful Agent Memory And Drift** (explicit engineering control addressing sample_support in autonomous coding harnesses)
- **Source:** `research/deep-surveys/stateful-agent-memory-and-drift.md` (SHA-256: `e9ceb2efc2221cb2…`)
- **What proof does not establish:** Does not prove that one static harness configuration remains optimal across all future model generations.
