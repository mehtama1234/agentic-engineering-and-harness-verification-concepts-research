---
title: "Deep Survey 02: Context Engineering & Terminal Output Compaction (TACO)"
slug: "taco-context-compaction-and-budgeting"
fundamental_limit: "waiting_or_movement"
source: "raw-material/frontier-sources/taco-terminal-output-compaction-context-engineering-2026.md"
source_sha256: "32afd97fbb4a3550aaedf3c09a3ab4b6153397e074809c591f604ce5dd93236d"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 02: Context Engineering & Terminal Output Compaction (TACO)

> **Pinned Frontier Source:** `raw-material/frontier-sources/taco-terminal-output-compaction-context-engineering-2026.md` (`sha256: 32afd97fbb4a3550...`)
> **Deterministic Lab:** `labs/lab02_context_compaction.py`

# TACO: Context Engineering and Terminal Output Compaction (NeurIPS 2026)

## 1. Bottleneck Addressed (`[Published Paper / Practitioner Post]`)
- Coding agents execute repeated build, test, and search commands whose raw terminal output floods the active context window with redundant boilerplate lines, inflating token bills and pushing critical error traces out of attention.
- **TACO (NeurIPS 2026, `arXiv:2604.19572`)** learns reusable filtering rules that compact repetitive terminal output while preserving actionable compiler and test diagnostics.

## Disproof Check
Run `python3 labs/lab02_context_compaction.py` to verify the exact mechanism under limit `waiting_or_movement`.
