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
