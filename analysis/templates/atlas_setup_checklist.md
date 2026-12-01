# ATLAS.ti 26 set-up checklist (Windows desktop)

**Created:** Nov 30, 2026 (set-up kit v1) · **Uses:** `atlas_codebook_import_v1.xlsx`, `case_attributes_v1.xlsx` (same folder) · **Rules:** protocol v1.0 §10, codebook_v0.md, `planning/atlas_mcp_plan_2026-11-30.md` §0.
**Manual (ATLAS.ti 26 Windows):** https://manuals.atlasti.com/Win/en/manual/toc.html. Steps marked `[CHECK: ATLAS.ti 26]` could not be confirmed in the manual on Nov 30.

## Set-up (once)

1. **Install.** Download ATLAS.ti 26 for Windows from download.aalto.fi. In Help/About, write down the version. MCP needs 26.1 or later; installed version 26.2.0 (Albert, Dec 1).
2. **Sign in** with the @aalto.fi account to activate the Aalto licence. `[CHECK: ATLAS.ti 26: licence activation steps not checked]`
3. **Create the project.** Name without participant or organisation names (e.g. `thesis_genai_bi`). The project holds de-identified transcripts only.
4. **Turn off the AI features.** `[CHECK: ATLAS.ti 26: exact location not found in the manual.]` Look in File > Options (application preferences) for the AI switch (the vendor calls it "AI Privacy Mode", https://atlasti.com/intentional-ai-coding; the MCP plan §0 calls it "Disable AI"). Turn it on, then confirm that AI Coding, Intentional AI Coding, Conversational AI and AI Summaries cannot start. Never use them. This switch does not turn off the MCP server (MCP plan §0, rule 5).
5. **Import the codebook.** Import & Export tab > Codebook > Import from Excel > `atlas_codebook_import_v1.xlsx` > turn on "My data contains headers" > Import (https://manuals.atlasti.com/Win/en/manual/Codes/CodeImportExportCodeList.html). Expect **35 codes** (34 + INC_SOURCE_announcement, Dec 2) and **5 code groups** (SPINE_STR_PRO_REL, PHASES, SQ1_DOWNWARD, SQ2_UPWARD, MAIN_ENCOUNTER; updated Dec 1). Then:
   - check that the codes are flat (no category codes made from the prefixes) `[CHECK: ATLAS.ti 26]`;
   - the file has one worksheet only (Dec 1: ATLAS.ti 26 imports every worksheet as codes; notes moved to `atlas_codebook_import_notes.md`);
   - create the **empty code group `INDUCTIVE`** by hand in the Code Manager (an import cannot make an empty group).
6. **Import the de-identified transcripts** by hand (not through MCP), from the Aalto OneDrive folder `Documents/de-id document` (location given by Albert, Nov 30; contents not opened). ATLAS.ti 26 lists .doc, .docx, .rtf, .odt, .htm/.html, .txt and .ooxml as text formats; **.md is not listed** (https://manuals.atlasti.com/Win/en/manual/Documents/DocumentsSupportedFileFormats.html). Convert `P<nn>_deid_clean.md` to .docx (for example `pandoc P<nn>_deid_clean.md -o P<nn>_deid_clean.docx`) on your computer, or save as UTF-8 .txt. Import one file first and check that the Chinese characters show correctly `[CHECK: ATLAS.ti 26: encoding not documented]`. Add the 7th transcript when it is ready.
7. **Create document groups (case attributes).** In a copy of `case_attributes_v1.xlsx` **on OneDrive** (not the repo), fill column A with the document names and fill or delete each `[FILL]` column. Import & Export tab > Document Groups (down arrow) > select the file > Open (https://manuals.atlasti.com/Win/en/manual/Groups/GroupsExportingImportingDocGroups.html). Groups appear as `Case::Case 1`, `Sector::…` etc. Option: rename each document to `Case n` so that the project shows no participant numbers.
8. **Memo types.** Memo Manager > select a memo > Type > add the new types **familiarisation**, **case** and **sensemaking** > Set Type (https://manuals.atlasti.com/Win/en/manual/Memos/MemosWorkingWith.html). Sensemaking memos use the prompts in `familiarisation_memo_template.md` §3a and §4 (cue, plausible reading, talked over with, sensegiving). Sensemaking never becomes a code. Memo groups: `[CHECK: ATLAS.ti 26]`.

## After each session

9. **Back up.** File > Export > Project Bundle > save to Aalto OneDrive with the default name (project, user, date) (https://manuals.atlasti.com/Win/en/manual/Project/ProjectManagementBackup.html). File extension: `[CHECK: ATLAS.ti 26]`.
10. **Log codebook changes.** Every new, merged, split or redefined code gets one line in `codebook_v0.md` §H (date, change, reason) and, for inductive codes, a row in §F (definition, include/exclude, anonymised paraphrase only). Put the same definition in the code comment in ATLAS.ti.

## MCP use (from `planning/atlas_mcp_plan_2026-11-30.md` v2, approved Dec 1, 2026)

Manual: https://manuals.atlasti.com/Win/en/manual/MCP/MCPSettingUp.html · help: https://atlastihelp.helpscoutdocs.com/article/777-using-the-mcp-server-in-atlas-ti · Session guide: `planning/atlas_mcp_claude_code_guide.md`

- a. Version: **26.2.0** (Albert, Dec 1) — MCP is available.
- b. Enable the server **only for a session**: File > Options > ATLAS.ti > MCP Server > Enable MCP Server. Untick it after the session.
- c. Client: **Claude Code**, started in an empty working folder, with the deny list (session guide §2). The access token stays on your computer: never in chat, repo or project files. If it leaks: Renew access token.
- d. **Allowed:** set-up (codebook, code groups, document groups, attributes); retrieval (read coded quotations, counts, displays, unused codes, uncoded segments); proposals (candidate codes, segments that may fit a code, first drafts of case summaries) **written to an `AI – <date> – <task>` memo only**.
- e. **Transcripts by hand**, never through MCP (step 6).
- f. **Never** apply, remove, rename or delete codes, quotations, documents or groups through MCP after set-up; no translation; no chapter prose.
- g. **Back up before** each session (step 9); the AI writes a session-summary memo at the end.
- h. **One AI-use-log row** per session (purpose: project set-up / retrieval / proposals in memos (MCP)).

## Coding pass plan

- **Pass 1 (a priori):** spine (STR/PRO/REL), phases, SQ1 and SQ2 codes (INC_, SQ2_). Write a familiarisation or case memo per transcript; note code candidates in codebook §G.
- **Pass 2 (inductive):** everything BI-specific and every place where the data departs from the spine or the loop; add codes to the INDUCTIVE group and log them in §F/§H. No a priori code may be the answer to the research question (protocol §10).
- **Consistency check (3.5):** re-code [FILL: n] transcripts after [FILL: interval] and compare; supervisor reviews [FILL: n] anonymised coded excerpts. These are consistency checks, not reliability measures.
