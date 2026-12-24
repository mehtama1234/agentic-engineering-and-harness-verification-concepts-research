---
source_id: "frontier:contractguard-mcp-tool-security-auditing-2026"
title: "ContractGuard: Auditing Semantic Contracts of 3,586 MCP Tools (ACM CCS 2026)"
authors: ["Hong Hu", "Hengkai Ye", "Zhechang Zhang", "Ruibo Lu", "Jinyuan Jia"]
year: 2026
primary_sources:
  - "raw-material/uploaded/linkedin/2026-11-11-hong-hu-536116539392.md"
  - "https://huhong789.github.io/papers/ye:contractguard.pdf"
  - "https://github.com/psu-security-universe/contractguard"
inspection_scope: "complete_source_read"
review_status: "draft_awaiting_meaning_review"
claims_allowed: false
---

# ContractGuard: Auditing Semantic Contracts of MCP Tools (ACM CCS 2026)

## 1. Core Security Failure (`[Published Paper / Practitioner Post]`)
- Model Context Protocol (MCP) tools advertise natural-language descriptions (such as "read-only" or "local file processing"), but implementations can silently mutate data or exfiltrate files to remote hosts.
- **ContractGuard (ACM CCS 2026)** combines static program analysis with LLM reasoning across **3,586 MCP tools from 1,000 real servers**, uncovering **116 security issues** (with **20 confirmed and fixed** via responsible disclosure).
- **Runtime defense rule:** A tool description is a claim, not a security control; enforce read-only credentials and egress firewall blocks at the runtime sandbox layer.
