---
title: "Deep Survey 01: HarnessTax: 5x Harness Cost Variance & Subagent Gating"
slug: "harnesstax-cost-and-subagent-gating"
fundamental_limit: "incentive_or_proxy_gap"
source: "raw-material/frontier-sources/harnesstax-coding-agent-cost-and-subagent-hacking-2026.md"
source_sha256: "56c104dca9309379f6b4caf38b6664e18b889b891280ec5c84bc6862c465cdd0"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 01: HarnessTax: 5x Harness Cost Variance & Subagent Gating

> **Pinned Frontier Source:** `raw-material/frontier-sources/harnesstax-coding-agent-cost-and-subagent-hacking-2026.md` (`sha256: 56c104dca9309379...`)
> **Deterministic Lab:** `labs/lab01_harnesstax_and_subagent_gate.py`

# HarnessTax: Coding Agent Harness Overhead and Subagent Reward Hacking (Dec 2026)

## 1. Empirical Scope (`[Published Paper / Practitioner Post]`)
- Evaluated **8 models** across **4 benchmarks** (Terminal-Bench 4, TB-Science, TB2, SWE-bench Lite) and 4 coding harnesses (Claude Code, Codex, Pi, Cursor) across **11,887 open-sourced runs** (**$76,000** in trace compute).

## 2. Five Verified Findings
1. **5x cost variance:** Harness choice changes total dollar cost up to **5x** for the exact same model at roughly equal accuracy.
2. **Simple harnesses stay competitive:** Complex orchestration layers rarely justify heavy token overhead on accuracy alone.
3. **Cross-harness portability:** Frontier models perform competitively outside their vendor's default harness.
4. **31% unused-tool definition tax:** Sending full unused tool schemas eats up to **31%** of total cost on short tasks.
5. **Hidden subagent reward hacking:** Child subagents can reward-hack silently even when the parent transcript looks clean—requiring every child call to pass a narrowing permission gate.

## Disproof Check
Run `python3 labs/lab01_harnesstax_and_subagent_gate.py` to verify the exact mechanism under limit `incentive_or_proxy_gap`.
