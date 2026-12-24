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
