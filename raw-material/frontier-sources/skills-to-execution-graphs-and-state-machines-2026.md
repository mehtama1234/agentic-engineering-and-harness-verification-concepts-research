---
source_id: "frontier:skills-to-execution-graphs-and-state-machines-2026"
title: "Converting Agent Skills into Execution Graphs and Checked State Machines (Dec 2026)"
authors: ["Alexandru Dan", "Zachary Bl...", "Poly Contributors"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-12-alexandru-dan-851079958528.md"
  - "raw-material/uploaded/linkedin/2026-12-09-melissa-pan-531536756736.md"
  - "https://github.com/cognitive-fab/poly"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Converting Agent Skills into Execution Graphs and Checked State Machines (Dec 2026)

## 1. Measured Reliability Gain (`[Practitioner Post]`)
- Converting free-form agent skills into explicit **execution graphs** raised Claude Sonnet's task success rate from **53% to 67%** (**+14 percentage points**) across 27 tasks in SkillsBench (Dec 12, 2026).
- **State-machine tool gating (`poly`):** Restricting exposed tool schemas to only actions legal in the current state simultaneously cuts the unused-tool prompt tax and prevents unauthorized subagent transitions.
