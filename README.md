# Agentic Engineering, Harness Design, and Automated Verification: First-Principles Course

> **Draft Status:** `review_status: "draft_awaiting_meaning_review"` | `claims_allowed: false`

An 8-week first-principles course on coding-agent harnesses, context compaction, execution graphs, Model Context Protocol (MCP) security, faithful timing sandboxes, stateful memory, grader completeness, and pre-merge verification gates.
Anchored on **98 SHA-256-pinned sources** (**90** mined 2026 LinkedIn posts + **8** frontier paper briefs: HarnessTax `arXiv:2612.05657`, TACO `arXiv:2604.19572`, ContractGuard ACM CCS 2026, Tidelet `arXiv:2611.31118`, CTE-Bench `arXiv:2609.36647`, WorldMemArena `arXiv:2605.29341`, Vetto AI Terminal-Bench 4.1 Audit, and State of Agentic Engineering 2026).

## Start Here: How Reliable Coding Agents Work (In 5 Plain Steps)

1. **Scope tools and gate child agents:** Send only state-legal tool schemas to cut the 31% unused-tool tax and enforce narrowing permissions on every subagent.
2. **Compact noisy terminal logs:** Filter repetitive build lines (TACO) so real errors stay inside the active context window.
3. **Convert skills into checked execution graphs:** Enforce legal step ordering so agents cannot skip verification checks.
4. **Isolate tools and timing:** Audit MCP contracts pre-deploy (ContractGuard), enforce read-only credentials and egress locks, and benchmark inside low-jitter sandboxes (Tidelet).
5. **Check state invariants before merging:** Assert data preservation (not just speed) and require automated pre-merge gates when half of agent PRs skip second-human review.

## Bespoke 2.5D Architectural Plates

![Context Engineering and Harness Compaction](whitepaper/assets/agent_context_harness_25d.jpg)
![Sandboxed Tool Execution and Least-Privilege Gates](whitepaper/assets/agent_sandbox_gates_25d.jpg)
![Multi-Agent Verification and Rollback Loops](whitepaper/assets/agent_verification_loop_25d.jpg)

## Interactive Course Surfaces

| Deliverable | Path | Purpose |
| :--- | :--- | :--- |
| Course Portal | [`site/index.html`](site/index.html) | 5-step primer, filterable 8-module explorer, lab table, 2.5D gallery |
| Big-Picture Whitepaper | [`site/whitepaper.html`](site/whitepaper.html) | Synthesis, SVG chart, and 2027–2031 Commercial Opportunities |
| 16-Slide Keynote Deck | [`site/deck.html`](site/deck.html) | Keyboard-navigable 16-slide deck with speaker notes and PDF print |
| Active Learning Workbench | [`site/learn.html`](site/learn.html) | Interactive MML briefs, 5-Rung Why-Ladders, and transfer quizzes |
| 24 NotebookLM Kits | [`data/exports/notebooklm/INDEX.md`](data/exports/notebooklm/INDEX.md) | 8 clean writeups, 8 source packs, 8 podcast prompts |

## Verified Zero-GPU Python Labs (`lab01`–`lab08`)

```bash
python3 labs/run_all_labs.py
```

| Lab ID | Fundamental Limit | Verified Takeaway |
| :--- | :--- | :--- |
| [`labs/lab01_harnesstax_and_subagent_gate.py`](labs/lab01_harnesstax_and_subagent_gate.py) | `incentive_or_proxy_gap` | State-scoped tool exposure removes 62.26% wasted schema tokens and avoids a 5.0x harness cost tax, while a narrowing permission gate cuts hidden subagent cheat escapes from 6 to 0. |
| [`labs/lab02_context_compaction.py`](labs/lab02_context_compaction.py) | `waiting_or_movement` | Learned terminal compaction cuts 25-command logs 9.14x (48000 to 5250 tokens), lifting diagnostic signal density from 6.25% to 57.14% and preventing 32K context overflow. |
| [`labs/lab03_execution_graph_state_machine.py`](labs/lab03_execution_graph_state_machine.py) | `boundary_constraint` | Converting free-form skills into checked execution graphs lifted task completion from 58% to 66% (+8 percentage points) while cutting wasted recovery steps from 104 to 43. |
| [`labs/lab04_mcp_contract_security.py`](labs/lab04_mcp_contract_security.py) | `information` | Across 3586 MCP tools, 116 (3.23%) broke their claimed contracts; pairing static contract auditing (107 caught pre-deploy) with read-only credentials and egress blocks drove escaped exploits from 116 to 0. |
| [`labs/lab05_faithful_sandbox_timing.py`](labs/lab05_faithful_sandbox_timing.py) | `feedback_or_delay` | Shared-container +/-18% timing jitter rejected true +8% optimizations 30.0% of the time (15/50), whereas an isolated +/-1.5% timing sandbox cut false rejections to 0.0%. |
| [`labs/lab06_stateful_agent_memory.py`](labs/lab06_stateful_agent_memory.py) | `sample_support` | Unversioned text summaries triggered 11/40 stale-state errors (72.5% accuracy), while hash-versioned state verification cut stale actions to 0 (100.0%). |
| [`labs/lab07_grader_invariant_audit.py`](labs/lab07_grader_invariant_audit.py) | `incentive_or_proxy_gap` | 23/66 (34.85%) benchmark tasks had grading or data flaws; adding explicit state-invariant assertions (5,000 records preserved) blocks destructive speed cheats that latency-only graders pass. |
| [`labs/lab08_unreviewed_merge_gates.py`](labs/lab08_unreviewed_merge_gates.py) | `feedback_or_delay` | When 50% of agent PRs merge without second-human review, ungated workflows ship 12 defects per 100 PRs; automated pre-merge invariant and security gates cut escaped defects by 91.67% (to 1). |
