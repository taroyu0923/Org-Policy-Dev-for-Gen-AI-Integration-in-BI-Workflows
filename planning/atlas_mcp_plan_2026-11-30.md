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

---

# v2 — wider scope: set-up, retrieval, proposals in memos (Levels 0 + 1 + 2)

**Date:** Dec 1, 2026 · **Status:** APPROVED by Albert Dec 1 and applied (3.4 v1.6, 3.5 v1.4, 3.6 v1.6, templates). ATLAS.ti installed: 26.2.0. Supersedes §0–§2 above (v1 text kept for the record).
**Decisions (Albert, Dec 1):** scope Levels 0 + 1 + 2; the AI may draft the first version of each case summary from the coded data, which Albert checks against the transcript and rewrites; client: Claude Code (recommended for control); ATLAS.ti must be 26.1 or later (now "26": check Help > About, update through download.aalto.fi).
**Sources (vendor documentation, not cited in the thesis):** https://manuals.atlasti.com/Win/en/manual/MCP/MCPIntroduction.html · https://atlastihelp.helpscoutdocs.com/article/777-using-the-mcp-server-in-atlas-ti

## v2-0. Working rules (replace §0)

**Allowed**
- Level 0, set-up: import the codebook and code groups; create document groups and attributes.
- Level 1, retrieval: list and read coded quotations; count codes per case; build the coverage matrix, the SQ2 table and the source-of-working-rule table; list unused codes and uncoded segments.
- Level 2, proposals: candidate inductive codes; segments that may fit an existing code; first drafts of case summaries (template `analysis/templates/case_summary_template.md`). **All Level 2 output goes into a memo** named `AI – <date> – <task>`.

**Not allowed**
- Apply, remove, rename or delete codes, quotations, documents or groups (after set-up).
- Import transcripts through MCP (Albert imports them by hand).
- Translate transcripts, or write chapter prose from the project.

**Controls**
1. Claude Code, started in an **empty working folder** (not the repo, not the transcript folder), so that it cannot read other files.
2. Permissions: default mode (asks before each tool). In `.claude/settings.json` of that folder, `deny` every ATLAS.ti write tool except "create memo" (and the set-up tools during the set-up session only). Get the exact tool names with `/mcp` after connecting. [CHECK: tool names]
3. Turn the MCP server on only for a session; turn it off after.
4. Export a project bundle backup to Aalto OneDrive **before** each session (undo history is lost when the project closes).
5. At the end of each session, the AI writes a memo that lists what it read and what it proposed.
6. Every AI statement used in a case summary or in Chapter 4 is checked against the coded quotation. Albert decides every code and rewrites every case summary.
7. One AI-use-log row per session; purpose: *project set-up (MCP)*, *retrieval (MCP)* or *proposals in memos (MCP)*.
8. Check the Claude account's data settings (e.g. model training off) and any Aalto guidance on AI tools for research data.
9. Never connect the orchestration session to ATLAS.ti.

## v2-1. Chapter 3.4 ¶4 (replaces §1; ≈ +35 words net)

Replace the three sentences approved Nov 30 ("Transcripts were coded in ATLAS.ti … every coding decision was mine.") with:

"Transcripts were coded in ATLAS.ti [FILL: version, 26.1 or later] (desktop) under Aalto University's licence, with its built-in AI features turned off. An AI client, [FILL: Claude client and model], was connected to the project through ATLAS.ti's local MCP server. It was used for three tasks: setting up the project, retrieving coded material for the case summaries and the cross-case tables, and proposing candidate codes and first drafts of the case summaries. Its proposals were written to memos only, and it applied no codes. I checked every proposal against the coded transcript, decided every code and rewrote each case summary."

## v2-2. Chapter 3.6 ¶5 (replaces §2)

Replace the two sentences approved Nov 30 with:

"In the coding project, the same kind of tool was connected through ATLAS.ti's local MCP server to set up the project, retrieve coded material and write proposals to memos (Section 3.4). The project held only de-identified transcripts, which I imported myself, and each session was recorded in the AI use log."

## v2-3. Chapter 3.5 ¶2 (new, ≈ +20 words)

After "Neither is a reliability measure.", add:

"Likewise, the AI proposals described in Section 3.4 were not treated as a second coder or as a consistency check."

## v2-4. Other files

- `analysis/templates/atlas_setup_checklist.md`: MCP block → v2 rules, Claude Code set-up (empty folder, deny list, `/mcp`), backup before each session.
- `analysis/templates/ai_use_log_template.md`: purpose values *retrieval (MCP)* and *proposals in memos (MCP)*.
- `analysis/templates/case_summary_template.md`: header line "First draft may be AI-proposed from the coded data (memo name); rewritten and checked by the researcher on <date>."
- `chapters/ch3/README.md`, `planning/Pipeline_State.md`: log.

## v2-5. Checks after the edit
No quote, key or page changed; no new citation; CRLF kept; markers listed in the README.
