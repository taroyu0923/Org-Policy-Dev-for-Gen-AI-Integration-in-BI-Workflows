# Paragraph plan — ATLAS.ti MCP server for set-up tasks (3.4, 3.6, AI use log)

**Date:** Nov 30, 2026 (orchestration session) · **Status:** PLAN FOR ALBERT'S APPROVAL. No chapter file is edited until Albert approves.
**Decision (Albert, Nov 30):** option (b): use the ATLAS.ti MCP server (ATLAS.ti 26.1+) with a Claude client on Albert's own computer, for mechanical set-up only. Never in the orchestration session.
**Sources (vendor documentation, not cited in the thesis):** https://atlasti.com/mcp-release · https://manuals.atlasti.com/Win/en/manual/MCP/MCPSettingUp.html · https://atlastihelp.helpscoutdocs.com/article/777-using-the-mcp-server-in-atlas-ti

## 0. Rules for MCP use (working rules, not thesis text)

1. Allowed: import the codebook and code groups; create document groups and attributes; export the Code-Document Table and other counts; check the project structure.
2. Not allowed: apply, merge or rename codes on data; suggest codes or themes; summarise or translate transcripts through MCP.
3. Import the transcripts by hand in the ATLAS.ti interface, not through MCP, so that transcript text is not sent to the AI client during set-up.
4. The project holds de-identified transcripts only.
5. ATLAS.ti's own "Disable AI" stays on. It does not switch off MCP; turn the MCP server on only during a set-up session and off after it.
6. One AI-use-log row per MCP session (purpose: "project set-up (MCP)").
7. Check the version first: MCP needs ATLAS.ti 26.1 or later.

## 1. Chapter 3.4 ¶4 (≈ +40 words)

Current: "Transcripts were coded in ATLAS.ti 26 (desktop) under Aalto University's licence, with its AI coding features turned off."
Proposed:
- "Transcripts were coded in ATLAS.ti [FILL: version, 26.1 or later] (desktop) under Aalto University's licence, with its built-in AI features turned off."
- New sentence: "An AI client, [FILL: Claude client and model], was connected to the project through ATLAS.ti's local MCP server for set-up tasks only: importing the codebook, creating document groups and exporting tables of code counts."
- New sentence: "It applied no codes, proposed no codes or themes, and every coding decision was mine."
Nothing else in 3.4 changes.

## 2. Chapter 3.6 ¶5 (≈ +35 words)

After "… and to support the analysis.", add:
- "In the coding project, the same kind of tool was connected through ATLAS.ti's local MCP server for set-up tasks only (Section 3.4). The project held only de-identified transcripts, which I imported myself, and each session was recorded in the AI use log."
Check: the consent form allows de-identified transcripts to be processed with AI tools "to support the analysis"; set-up work is within this. No consent change needed.

## 3. Other files

- `analysis/templates/ai_use_log_template.md`: add purpose value *project set-up (MCP)*; add a how-checked value *project structure checked in ATLAS.ti*.
- `planning/atlas_kit_ch4_outline_prompt.md` A3: checklist adds the MCP steps and rules §0 (done now; planning file, not a chapter).
- `chapters/ch3/README.md` and `planning/Pipeline_State.md`: log the decision.

## 4. Checks after the edit
Quotes, keys and pages unchanged; no new citation; CRLF kept; markers listed in the README.
