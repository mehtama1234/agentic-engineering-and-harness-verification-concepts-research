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
