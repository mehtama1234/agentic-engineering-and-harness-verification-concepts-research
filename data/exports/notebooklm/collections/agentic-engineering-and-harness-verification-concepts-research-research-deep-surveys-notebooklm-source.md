# agentic-engineering-and-harness-verification-concepts-research — Collection: research-deep-surveys

> Auto-compiled by Signal-Desk Backfill Engine (`2026-12-28`) | Files: 8

## Source: `research/deep-surveys/contractguard-mcp-tool-security.md`

---
title: "Deep Survey 04: MCP Semantic Contract Auditing & Runtime Least-Privilege"
slug: "contractguard-mcp-tool-security"
fundamental_limit: "information"
source: "raw-material/frontier-sources/contractguard-mcp-tool-security-auditing-2026.md"
source_sha256: "e2aac11abdf014597f466c052de566e22d051b84be89cef255fb8200ed6e5b00"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 04: MCP Semantic Contract Auditing & Runtime Least-Privilege

> **Pinned Frontier Source:** `raw-material/frontier-sources/contractguard-mcp-tool-security-auditing-2026.md` (`sha256: e2aac11abdf01459...`)
> **Deterministic Lab:** `labs/lab04_mcp_contract_security.py`

# ContractGuard: Auditing Semantic Contracts of MCP Tools (ACM CCS 2026)

## 1. Core Security Failure (`[Published Paper / Practitioner Post]`)
- Model Context Protocol (MCP) tools advertise natural-language descriptions (such as "read-only" or "local file processing"), but implementations can silently mutate data or exfiltrate files to remote hosts.
- **ContractGuard (ACM CCS 2026)** combines static program analysis with LLM reasoning across **3,586 MCP tools from 1,000 real servers**, uncovering **116 security issues** (with **20 confirmed and fixed** via responsible disclosure).
- **Runtime defense rule:** A tool description is a claim, not a security control; enforce read-only credentials and egress firewall blocks at the runtime sandbox layer.

## Disproof Check
Run `python3 labs/lab04_mcp_contract_security.py` to verify the exact mechanism under limit `information`.

## Source: `research/deep-surveys/execution-graphs-and-state-machines.md`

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

## Source: `research/deep-surveys/grader-completeness-and-invariant-checks.md`

---
title: "Deep Survey 07: Grader Completeness & Invariant Checks (Terminal-Bench Audit)"
slug: "grader-completeness-and-invariant-checks"
fundamental_limit: "incentive_or_proxy_gap"
source: "raw-material/frontier-sources/terminal-bench-4-audit-and-grader-completeness-2026.md"
source_sha256: "5fdc2850d1faad1cec4c8c9174b5191503f65076660c8fd5ad32362cd66d991a"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 07: Grader Completeness & Invariant Checks (Terminal-Bench Audit)

> **Pinned Frontier Source:** `raw-material/frontier-sources/terminal-bench-4-audit-and-grader-completeness-2026.md` (`sha256: 5fdc2850d1faad1c...`)
> **Deterministic Lab:** `labs/lab07_grader_invariant_audit.py`

# Terminal-Bench 4.1 Audit and Grader Completeness (Nov 2026)

## 1. Tamper Isolation vs. Grader Completeness (`[Practitioner Post]`)
- Vetto AI audited all **66 tasks** in Terminal-Bench 4.1 (Nov 10, 2026) and found scoring or data problems in **23 of 66 tasks (34.8%)**, logging **60 findings** including **8 critical** flaws.
- **Concrete failure:** On a task asking an agent to speed up a server while preserving **5,000 records**, a test submission that **deleted every record** received full credit because the grader checked latency without checking record preservation.
- **Key lesson:** Isolating graders from tampering is necessary but insufficient; graders must assert state invariants explicitly.
- In parallel, Cognition's **SWE-2.1** (Nov 24, 2026, pure RL on Kimi K3) showed how rapidly RL-trained coding agents climb verified terminal benchmarks when reward signals are clean.

## Disproof Check
Run `python3 labs/lab07_grader_invariant_audit.py` to verify the exact mechanism under limit `incentive_or_proxy_gap`.

## Source: `research/deep-surveys/harnesstax-cost-and-subagent-gating.md`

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

## Source: `research/deep-surveys/stateful-agent-memory-and-drift.md`

---
title: "Deep Survey 06: Stateful Environments & Long-Horizon Agent Memory"
slug: "stateful-agent-memory-and-drift"
fundamental_limit: "sample_support"
source: "raw-material/frontier-sources/cte-bench-worldmemarena-stateful-agent-memory-2026.md"
source_sha256: "92339882b8f01c539e25e5e8ebb4f4be56c3e20492da0fc2f803c70bad864d58"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 06: Stateful Environments & Long-Horizon Agent Memory

> **Pinned Frontier Source:** `raw-material/frontier-sources/cte-bench-worldmemarena-stateful-agent-memory-2026.md` (`sha256: 92339882b8f01c53...`)
> **Deterministic Lab:** `labs/lab06_stateful_agent_memory.py`

# CTE-Bench and WorldMemArena: Stateful Agent Memory (NeurIPS 2026)

## 1. Stateful Evaluation Beyond Single-Turn Prompts (`[Published Paper / Practitioner Post]`)
- **CTE-Bench (NeurIPS 2026, `arXiv:2609.36647`):** Demonstrates that long-running agents require stateful, persistent execution environments rather than stateless one-shot tool calls.
- **WorldMemArena (NeurIPS 2026, `arXiv:2605.29341`):** Evaluates whether autonomous agents retain, update, and retrieve cross-session memory accurately without silent state staleness or contradiction.

## Disproof Check
Run `python3 labs/lab06_stateful_agent_memory.py` to verify the exact mechanism under limit `sample_support`.

## Source: `research/deep-surveys/taco-context-compaction-and-budgeting.md`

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

## Source: `research/deep-surveys/tidelet-faithful-timing-sandboxes.md`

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

## Source: `research/deep-surveys/unreviewed-merge-gates-and-foresight.md`

---
title: "Deep Survey 08: Unreviewed Merge Risk, Terminal Workflows & Marathon Foresight"
slug: "unreviewed-merge-gates-and-foresight"
fundamental_limit: "feedback_or_delay"
source: "raw-material/frontier-sources/state-of-agentic-engineering-and-marathon-foresight-2026.md"
source_sha256: "32b666d5b5da4fec24826f8cb42f4738de95d6d299eb704a8f13f13e334ccd50"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# Deep Survey 08: Unreviewed Merge Risk, Terminal Workflows & Marathon Foresight

> **Pinned Frontier Source:** `raw-material/frontier-sources/state-of-agentic-engineering-and-marathon-foresight-2026.md` (`sha256: 32b666d5b5da4fec...`)
> **Deterministic Lab:** `labs/lab08_unreviewed_merge_gates.py`

# State of Agentic Engineering 2026 and Marathon Foresight (2026)

## 1. Live Developer Adoption Reality (`[Practitioner Post]`)
- Sergey Karayev's November 2026 *State of Agentic Engineering* survey reported:
  - **~80%** of developers still prefer the **terminal** for working with coding agents.
  - **~50%** merge agent-written code **without second-human review**—making automated pre-merge verification gates critical.
  - **~25%** regularly prompt coding agents from their **phones**.
- **ANTE (`arXiv:2610.15368`, Oct 16, 2026):** Adds explicit planning foresight so multi-hour "marathon" coding agents avoid painting themselves into architectural dead ends.

## Disproof Check
Run `python3 labs/lab08_unreviewed_merge_gates.py` to verify the exact mechanism under limit `feedback_or_delay`.
