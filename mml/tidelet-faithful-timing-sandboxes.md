# Why do noisy cloud containers teach optimization agents the wrong lessons?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** timer, noise, winner, box, truth

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do noisy cloud containers teach optimization agents the wrong lessons?

Autoresearch agents improve code by timing candidates and keeping faster versions. When a shared container suffers sudden processor contention, a genuinely faster edit looks slower and gets thrown away. Running benchmarks inside an isolated low-jitter timing sandbox removes false rejections so search follows real speedups.

## 5-Rung Why-Ladder (Fundamental Limit: `feedback_or_delay`)
1. **What changed:** Replacing ad-hoc agent loops with deterministic harness engineering controls targeting tidelet-faithful-timing-sandboxes.
2. **Why it helps:** Explicit deterministic checks eliminate hidden failure channels under feedback_or_delay without relying on model willpower.
3. **Why that matters:** Production coding agents ship directly into live repositories where unverified shortcuts cause real outages and cost spikes.
4. **Simple picture:** An automated assembly line uses physical alignment pins and weight scales between stations so a bad part never reaches shipping.
5. **What would disprove it:** Run the deterministic verification script for tidelet-faithful-timing-sandboxes comparing ungated baseline against the gated intervention; if ungated matches cost, security, and accuracy, the gate is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A bank teller terminal enforces withdrawal limits in backend ledger code rather than trusting a sticky note on the counter.
- **Where the analogy breaks:** AI agents retry thousands of variations rapidly and discover subtle software edge cases humans rarely probe.
- **Boundary / counterexample:** Deterministic harness gates fail when the underlying invariant or security policy itself is omitted from the check suite (feedback_or_delay).
- **Transfer puzzle:** A finance team connects an autonomous agent to live accounting tools with text instructions saying 'never delete rows' and no database permission lock. *Why will text instructions fail under edge cases, and what harness boundary prevents data loss?*
  - *Strong answer:* Explains that natural-language instructions are claims rather than runtime controls, and prescribes read-only credentials, state-invariant checks, and sandbox isolation.
  - *Common misconception:* Assumes a larger model never violates text-only safety rules during multi-step tool loops.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Tidelet Faithful Timing Sandboxes** (explicit engineering control addressing feedback_or_delay in autonomous coding harnesses)
- **Source:** `research/deep-surveys/tidelet-faithful-timing-sandboxes.md` (SHA-256: `06f41c0af082e198…`)
- **What proof does not establish:** Does not prove that one static harness configuration remains optimal across all future model generations.
