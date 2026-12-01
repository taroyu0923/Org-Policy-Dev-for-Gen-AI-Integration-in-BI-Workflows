# ATLAS.ti 26 set-up checklist (Windows desktop)

**Created:** Nov 30, 2026 (set-up kit v1) · **Uses:** `atlas_codebook_import_v1.xlsx`, `case_attributes_v1.xlsx` (same folder) · **Rules:** protocol v1.0 §10, codebook_v0.md, `planning/atlas_mcp_plan_2026-11-30.md` §0.
**Manual (ATLAS.ti 26 Windows):** https://manuals.atlasti.com/Win/en/manual/toc.html. Steps marked `[CHECK: ATLAS.ti 26]` could not be confirmed in the manual on Nov 30.

## Set-up (once)

1. **Install.** Download ATLAS.ti 26 for Windows from download.aalto.fi. In Help/About, write down the version. MCP (optional block below) needs **26.1 or later** (https://atlasti.com/mcp-release).
2. **Sign in** with the @aalto.fi account to activate the Aalto licence. `[CHECK: ATLAS.ti 26: licence activation steps not checked]`
3. **Create the project.** Name without participant or organisation names (e.g. `thesis_genai_bi`). The project holds de-identified transcripts only.
4. **Turn off the AI features.** `[CHECK: ATLAS.ti 26: exact location not found in the manual.]` Look in File > Options (application preferences) for the AI switch (the vendor calls it "AI Privacy Mode", https://atlasti.com/intentional-ai-coding; the MCP plan §0 calls it "Disable AI"). Turn it on, then confirm that AI Coding, Intentional AI Coding, Conversational AI and AI Summaries cannot start. Never use them. This switch does not turn off the MCP server (MCP plan §0, rule 5).
5. **Import the codebook.** Import & Export tab > Codebook > Import from Excel > `atlas_codebook_import_v1.xlsx` > turn on "My data contains headers" > Import (https://manuals.atlasti.com/Win/en/manual/Codes/CodeImportExportCodeList.html). Expect **39 codes** and **5 code groups**. Then:
   - check that the codes are flat (no category codes made from the prefixes) `[CHECK: ATLAS.ti 26]`;
   - if the import fails because of the second worksheet, import a copy without it `[CHECK: ATLAS.ti 26]`;
   - create the **empty code group `INDUCTIVE`** by hand in the Code Manager (an import cannot make an empty group).
6. **Import the de-identified transcripts** by hand (not through MCP), from the Aalto OneDrive folder `Documents/de-id document` (location given by Albert, Nov 30; contents not opened). ATLAS.ti 26 lists .doc, .docx, .rtf, .odt, .htm/.html, .txt and .ooxml as text formats; **.md is not listed** (https://manuals.atlasti.com/Win/en/manual/Documents/DocumentsSupportedFileFormats.html). Convert `P<nn>_deid_clean.md` to .docx (for example `pandoc P<nn>_deid_clean.md -o P<nn>_deid_clean.docx`) on your computer, or save as UTF-8 .txt. Import one file first and check that the Chinese characters show correctly `[CHECK: ATLAS.ti 26: encoding not documented]`. Add the 7th transcript when it is ready.
7. **Create document groups (case attributes).** In a copy of `case_attributes_v1.xlsx` **on OneDrive** (not the repo), fill column A with the document names and fill or delete each `[FILL]` column. Import & Export tab > Document Groups (down arrow) > select the file > Open (https://manuals.atlasti.com/Win/en/manual/Groups/GroupsExportingImportingDocGroups.html). Groups appear as `Case::Case 1`, `Sector::…` etc. Option: rename each document to `Case n` so that the project shows no participant numbers.
8. **Memo types.** Memo Manager > select a memo > Type > add the new types **familiarisation**, **case** and **sensemaking** > Set Type (https://manuals.atlasti.com/Win/en/manual/Memos/MemosWorkingWith.html). Sensemaking memos use the prompts in `familiarisation_memo_template.md` §3a and §4 (cue, plausible reading, talked over with, sensegiving). Sensemaking never becomes a code. Memo groups: `[CHECK: ATLAS.ti 26]`.

## After each session

9. **Back up.** File > Export > Project Bundle > save to Aalto OneDrive with the default name (project, user, date) (https://manuals.atlasti.com/Win/en/manual/Project/ProjectManagementBackup.html). File extension: `[CHECK: ATLAS.ti 26]`.
10. **Log codebook changes.** Every new, merged, split or redefined code gets one line in `codebook_v0.md` §H (date, change, reason) and, for inductive codes, a row in §F (definition, include/exclude, anonymised paraphrase only). Put the same definition in the code comment in ATLAS.ti.

## MCP set-up (optional; from `planning/atlas_mcp_plan_2026-11-30.md` §0)

Manual: https://manuals.atlasti.com/Win/en/manual/MCP/MCPSettingUp.html · help: https://atlastihelp.helpscoutdocs.com/article/777-using-the-mcp-server-in-atlas-ti

- a. Check the version: **26.1 or later**.
- b. Enable the server **only for a set-up session**: File > Options > ATLAS.ti > MCP Server > Enable MCP Server (off by default).
- c. Connect **Claude Desktop** (same page: Add to Claude Desktop… > save the `.mcpb` bundle; in Claude: Settings > Extensions > Advanced Settings > Install Extension) **or Claude Code** (Copy Configuration; HTTP on 127.0.0.1 with a bearer token; add it as an MCP server).
- d. **Allowed tasks only:** import the codebook and code groups; create document groups and attributes; export the Code-Document Table and other counts; check the project structure.
- e. **Transcripts by hand**, never through MCP (step 6).
- f. **Never** apply, merge or rename codes on data; never ask for or accept code or theme suggestions; no summaries or translations through MCP.
- g. **Turn the server off** after the session (untick Enable MCP Server; the manual does not describe this step `[CHECK: ATLAS.ti 26]`).
- h. **One AI-use-log row** per session (purpose "project set-up (MCP)"; how checked "project structure checked in ATLAS.ti"), in the OneDrive log.

## Coding pass plan

- **Pass 1 (a priori):** spine (STR/PRO/REL), phases, governed object, SQ1 and SQ2 codes (INC_, SQ2_). Write a familiarisation or case memo per transcript; note code candidates in codebook §G.
- **Pass 2 (inductive):** everything BI-specific and every place where the data departs from the spine or the loop; add codes to the INDUCTIVE group and log them in §F/§H. No a priori code may be the answer to the research question (protocol §10).
- **Consistency check (3.5):** re-code [FILL: n] transcripts after [FILL: interval] and compare; supervisor reviews [FILL: n] anonymised coded excerpts. These are consistency checks, not reliability measures.
