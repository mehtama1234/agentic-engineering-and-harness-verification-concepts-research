---
source_id: "frontier:tidelet-faithful-timing-sandboxes-2026"
title: "Tidelet: Faithful Timing Sandboxes for Autoresearch and Coding Agents (Dec 2026)"
authors: ["Hanchen Li et al.", "Ashish Patel"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-12-07-hanchen-li-506024800257.md"
  - "raw-material/uploaded/linkedin/2026-12-01-ashish-patel-400599990272.md"
  - "https://arxiv.org/abs/2611.31118"
  - "https://github.com/TideSand/tidelet"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Tidelet: Faithful Timing Sandboxes for Autoresearch Agents (Dec 2026)

## 1. Measurement Distortion in Shared Sandboxes (`[Published Paper / Practitioner Post]`)
- Autoresearch and optimization agents tune code by running candidates, timing them, and picking winners.
- If a noisy multi-tenant container distorts CPU timing or cache contention, the agent learns from false winners and discards genuine optimizations.
- **Tidelet (`arXiv:2611.31118`, Dec 7, 2026)** provides isolated, low-jitter execution sandboxes that preserve measurement fidelity alongside security isolation.
