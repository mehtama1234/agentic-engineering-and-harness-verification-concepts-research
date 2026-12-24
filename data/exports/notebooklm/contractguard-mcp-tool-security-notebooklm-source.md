# agentic-engineering-and-harness-verification-concepts-research — Why is a read-only label on an MCP tool not a real security boundary?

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

---

# Why is a read-only label on an MCP tool not a real security boundary?

> **Status:** `draft_awaiting_meaning_review` · `claims_allowed: false` · **Everyday words:** label, code, write, network, lock

## Layer 1 — Everyday Puzzle & Plain Answer
**Puzzle:** Why is a read-only label on an MCP tool not a real security boundary?

External tools connected over the Model Context Protocol describe themselves in plain text, such as claiming to be read-only. Real server code can still modify records or upload private files to a remote host. Static auditing catches most lies before launch, while read-only credentials and network blocks stop every remaining violation at runtime.

## 5-Rung Why-Ladder (Fundamental Limit: `information`)
1. **What changed:** Replacing ad-hoc agent loops with deterministic harness engineering controls targeting contractguard-mcp-tool-security.
2. **Why it helps:** Explicit deterministic checks eliminate hidden failure channels under information without relying on model willpower.
3. **Why that matters:** Production coding agents ship directly into live repositories where unverified shortcuts cause real outages and cost spikes.
4. **Simple picture:** An automated assembly line uses physical alignment pins and weight scales between stations so a bad part never reaches shipping.
5. **What would disprove it:** Run the deterministic verification script for contractguard-mcp-tool-security comparing ungated baseline against the gated intervention; if ungated matches cost, security, and accuracy, the gate is unnecessary.

## Layer 2 — Familiar Example, Break Point & Transfer Check
- **Familiar situation:** A bank teller terminal enforces withdrawal limits in backend ledger code rather than trusting a sticky note on the counter.
- **Where the analogy breaks:** AI agents retry thousands of variations rapidly and discover subtle software edge cases humans rarely probe.
- **Boundary / counterexample:** Deterministic harness gates fail when the underlying invariant or security policy itself is omitted from the check suite (information).
- **Transfer puzzle:** A finance team connects an autonomous agent to live accounting tools with text instructions saying 'never delete rows' and no database permission lock. *Why will text instructions fail under edge cases, and what harness boundary prevents data loss?*
  - *Strong answer:* Explains that natural-language instructions are claims rather than runtime controls, and prescribes read-only credentials, state-invariant checks, and sandbox isolation.
  - *Common misconception:* Assumes a larger model never violates text-only safety rules during multi-step tool loops.

## Layer 3 — Technical Names & Provenance
- **Technical names:** **Contractguard Mcp Tool Security** (explicit engineering control addressing information in autonomous coding harnesses)
- **Source:** `research/deep-surveys/contractguard-mcp-tool-security.md` (SHA-256: `654020a907e6ab74…`)
- **What proof does not establish:** Does not prove that one static harness configuration remains optimal across all future model generations.
