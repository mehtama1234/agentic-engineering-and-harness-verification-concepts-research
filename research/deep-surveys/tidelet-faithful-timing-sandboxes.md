---
title: "Deep Survey 05: Faithful Timing Sandboxes for Autoresearch Agents (Tidelet)"
slug: "tidelet-faithful-timing-sandboxes"
fundamental_limit: "feedback_or_delay"
source: "raw-material/frontier-sources/tidelet-faithful-timing-sandboxes-2026.md"
source_sha256: "602b59af9e0d8e9cc727382ce1a3028163b952d77a30f07c86c14e166d12b9e0"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 05: Faithful Timing Sandboxes for Autoresearch Agents (Tidelet)

> **Pinned Frontier Source:** `raw-material/frontier-sources/tidelet-faithful-timing-sandboxes-2026.md` (`sha256: 602b59af9e0d8e9c...`)
> **Deterministic Lab:** `labs/lab05_faithful_sandbox_timing.py`

# Tidelet: Faithful Timing Sandboxes for Autoresearch Agents (Dec 2026)

## 1. Measurement Distortion in Shared Sandboxes (`[Published Paper / Practitioner Post]`)
- Autoresearch and optimization agents tune code by running candidates, timing them, and picking winners.
- If a noisy multi-tenant container distorts CPU timing or cache contention, the agent learns from false winners and discards genuine optimizations.
- **Tidelet (`arXiv:2611.31118`, Dec 7, 2026)** provides isolated, low-jitter execution sandboxes that preserve measurement fidelity alongside security isolation.

## Disproof Check
Run `python3 labs/lab05_faithful_sandbox_timing.py` to verify the exact mechanism under limit `feedback_or_delay`.
