# agentic-engineering-and-harness-verification-concepts-research — Why do checked execution graphs beat loose text instructions for AI agents?

---
title: "Deep Survey 03: Skills-to-Execution Graphs & Checked State Machines"
slug: "execution-graphs-and-state-machines"
fundamental_limit: "boundary_constraint"
source: "raw-material/frontier-sources/skills-to-execution-graphs-and-state-machines-2026.md"
source_sha256: "031e015ec50b8f69ddedd9be6235369932cf89cdb652d627a40f1d63355cb61e"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 03: Skills-to-Execution Graphs & Checked State Machines

> **Pinned Frontier Source:** `raw-material/frontier-sources/skills-to-execution-graphs-and-state-machines-2026.md` (`sha256: 031e015ec50b8f69...`)
> **Deterministic Lab:** `labs/lab03_execution_graph_state_machine.py`

# Converting Agent Skills into Execution Graphs and Checked State Machines (Dec 2026)

## 1. Measured Reliability Gain (`[Practitioner Post]`)
- Converting free-form agent skills into explicit **execution graphs** raised Claude Sonnet's task success rate from **53% to 67%** (**+14 percentage points**) across 27 tasks in SkillsBench (Dec 12, 2026).
- **State-machine tool gating (`poly`):** Restricting exposed tool schemas to only actions legal in the current state simultaneously cuts the unused-tool prompt tax and prevents unauthorized subagent transitions.

## Disproof Check
Run `python3 labs/lab03_execution_graph_state_machine.py` to verify the exact mechanism under limit `boundary_constraint`.

---

# Why do checked execution graphs beat loose text instructions for AI agents?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** graph, step, state, order, check

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why do checked execution graphs beat loose text instructions for AI agents?

Loose text instructions let an agent skip setup steps or repeat broken tool calls in the wrong order. Turning skills into an explicit execution graph restricts each state to only legal next actions. Invalid transitions are blocked immediately instead of wasting turns. This lifts task completion rates while cutting wasted recovery steps.

## 5-Rung Why-Ladder (Fundamental Limit: `boundary_constraint`)
1. **What changed:** Replacing ad-hoc agent loops with deterministic harness engineering controls targeting execution-graphs-and-state-machines.
2. **Why it helps:** Explicit deterministic checks eliminate hidden failure channels under boundary_constraint without relying on model willpower.
3. **Why that matters:** Production coding agents ship directly into live repositories where unverified shortcuts cause real outages and cost spikes.
4. **Simple picture:** An automated assembly line uses physical alignment pins and weight scales between stations so a bad part never reaches shipping.
5. **What would disprove it:** Run the deterministic verification script for execution-graphs-and-state-machines comparing ungated baseline against the gated intervention; if ungated matches cost, security, and accuracy, the gate is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A bank teller terminal enforces withdrawal limits in backend ledger code rather than trusting a sticky note on the counter.
- **Where the analogy breaks:** AI agents retry thousands of variations rapidly and discover subtle software edge cases humans rarely probe.
- **Boundary / counterexample:** Deterministic harness gates fail when the underlying invariant or security policy itself is omitted from the check suite (boundary_constraint).
- **Transfer puzzle:** A finance team connects an autonomous agent to live accounting tools with text instructions saying 'never delete rows' and no database permission lock. *Why will text instructions fail under edge cases, and what harness boundary prevents data loss?*
  - *Strong answer:* Explains that natural-language instructions are claims rather than runtime controls, and prescribes read-only credentials, state-invariant checks, and sandbox isolation.
  - *Common misconception:* Assumes a larger model never violates text-only safety rules during multi-step tool loops.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Execution Graphs And State Machines** (explicit engineering control addressing boundary_constraint in autonomous coding harnesses)
- **Source:** `research/deep-surveys/execution-graphs-and-state-machines.md` (SHA-256: `04b44e611d692937…`)
- **What proof does not establish:** Does not prove that one static harness configuration remains optimal across all future model generations.
