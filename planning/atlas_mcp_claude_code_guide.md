# ATLAS.ti MCP with Claude Code — session guide

**Created:** Dec 1, 2026 (orchestration session) · **Rules:** `planning/atlas_mcp_plan_2026-11-30.md` v2 (approved Dec 1) · **Checklist:** `analysis/templates/atlas_setup_checklist.md`
**Scope:** Level 0 set-up · Level 1 retrieval · Level 2 proposals **in memos only**. The AI never applies, removes, renames or deletes codes, quotations, documents or groups.
**Never** connect the orchestration session to ATLAS.ti. Never paste the access token into a chat, the repo or a project file.

Steps marked `[CHECK]` depend on your Claude Code and ATLAS.ti versions; confirm them on screen.

---

## 1. Before every session (2 min)

1. Open the ATLAS.ti project. **Back up:** File > Export > Project Bundle > Aalto OneDrive (undo is lost when the project closes).
2. File > Options > ATLAS.ti > MCP Server > tick **Enable MCP Server**. Note the address (now `http://127.0.0.1:57000/mcp`).
3. Optional, once: untick "Send anonymous usage data to ATLAS.ti".

## 2. Claude Code set-up (once)

1. **Make an empty working folder outside the repo and outside OneDrive**, for example `C:\Users\<you>\atlas-mcp-session`. Do not put transcripts or the repo there.
2. In ATLAS.ti, click **Copy Configuration**. It contains the address and the access token. Paste it only into the terminal command below, never into a file in the repo.
3. In PowerShell, in that folder, add the server with **local scope** (stored in your user configuration, not in the folder) `[CHECK: header name and format as shown in the copied configuration]`:
   ```powershell
   cd C:\Users\<you>\atlas-mcp-session
   claude mcp add --transport http --scope local atlasti http://127.0.0.1:57000/mcp --header "Authorization: Bearer <TOKEN FROM COPY CONFIGURATION>"
   ```
4. Start `claude` in the folder. Type `/mcp`. Check that `atlasti` is connected and **write down the tool names** (they show as `mcp__atlasti__<tool>`).
5. Create `.claude\settings.json` in the folder. Put **every ATLAS.ti write tool** in `deny`, except the tool that creates a memo (and, only for the set-up session, the tools that create groups). Also block the shell and the web. Template (replace the example names with the real ones from step 4) `[CHECK: tool names]`:
   ```json
   {
     "permissions": {
       "defaultMode": "default",
       "deny": [
         "Bash",
         "WebFetch",
         "WebSearch",
         "mcp__atlasti__apply_code",
         "mcp__atlasti__remove_code",
         "mcp__atlasti__create_code",
         "mcp__atlasti__rename_entity",
         "mcp__atlasti__delete_entity",
         "mcp__atlasti__create_quotation",
         "mcp__atlasti__import_document",
         "mcp__atlasti__create_document",
         "mcp__atlasti__move_to_group"
       ]
     }
   }
   ```
   Do **not** use "allow always" for any ATLAS.ti tool. In default mode Claude Code asks before each tool call: read the call before you say yes.
6. Create `CLAUDE.md` in the same folder with the text in §3. Claude Code reads it at the start of every session.
7. Test: ask "List the documents and code groups in the open project." Then ask it to apply a code to a quotation: the call must be **blocked**. If it is not blocked, stop and fix the deny list.

## 3. `CLAUDE.md` for the working folder (copy as is)

```
# Rules for ATLAS.ti MCP sessions (master's thesis)

You work with my ATLAS.ti project through the atlasti MCP server. Talk with me in
ASD-STE100 Simplified Technical English.

Allowed:
- Read: documents, codes, code groups, document groups, quotations, memos.
- Count and tabulate: codes per case, code co-occurrence, coverage tables.
- Propose: candidate codes, segments that may fit an existing code, first drafts of
  case summaries. Write every proposal into a NEW memo named
  "AI – <YYYY-MM-DD> – <task>". Nothing else is written to the project.

Never:
- Apply, remove, rename, merge or delete codes, quotations, documents or groups.
- Import or create documents. Translate transcript passages. Write thesis prose.
- Write a direct quote into a memo. Paraphrase in English and refer to the
  quotation ID (and document timestamp) instead.
- Write any name of a person, organisation, team, internal product, place below
  country level or exact date. If you see one in the project, STOP and tell me the
  document and quotation ID only. Do not repeat it.
- Read files outside this folder, use the shell or the web.

Method rules:
- Codebook thematic analysis. Themes are analytic outputs; never write that themes
  "emerged". No a priori code is the answer to the research question.
- Sensemaking is a sensitising lens for memos, not a code.
- Change over time is reported only as what the participant could and could not see.
- Mark every claim that rests on one quotation only, and every uncertain reading,
  with [CHECK].
- Cases are "Case 1" to "Case 7" (document groups). Never write participant numbers.

At the end of every session: write a memo "AI – <date> – session summary" that lists
what you read (quotation IDs), what you proposed, and which memos you created.
```

## 4. Session prompts (paste one per session into Claude Code)

### S0 — Set-up check (Level 0)
```
Check the structure of the open ATLAS.ti project and report: number of documents and
their document groups (Case, Sector, Location, Size, Tier, Language variety, Interview
language mix); number of codes per code group (expected 35 codes in 5 groups plus an
empty INDUCTIVE group); codes with an empty comment; memo types. Do not change
anything. Write the report into a memo "AI – <date> – set-up check".
```

### S1 — Retrieval and displays (Level 1), after coding passes 1 and 2
```
Build three tables from the coded data and write them into one memo
"AI – <date> – cross-case displays":
1. Coverage matrix: Case 1–7 × phases ENC / IMP / ADA. Cell = Covered / Partially /
   Not covered, with the number of quotations and the quotation IDs.
2. SQ2 table: Case 1–7 × route known / branch at the fork / distance travelled /
   what came back / reason nothing went up (from the SQ2_ and INC_ codes).
3. Source of working rule: Case 1–7 × document / ruling / colleague / tool block /
   own judgement.
Also list: codes never used; codes used in only one case; long uncoded passages
(document and position only). No interpretation; counts and IDs only.
```

### S1b — Segment proposals for one case (Level 2), before you code that case
Added Dec 1, 2026 (Albert: "middle way"). Within plan v2 Level 2 ("segments that may fit an existing code"). **You apply every code yourself.**
**Order, to limit anchoring:** write your own `Case n – familiarisation` memo first; open the S1b memo only after that.
```
Read the document of Case <n> and the codebook (codes and their comments). Propose
segments for coding pass 1. Write them into ONE memo "AI – <date> – segment proposals
Case <n>" as a table, in document order:
| Start [hh:mm:ss] | End [hh:mm:ss] | Speaker | Suggested code(s) | Why (one line, English paraphrase) | Confidence (high / medium / low) |
Rules: use only existing codes; never create, apply or remove a code or a quotation;
no direct quotes (timestamps and paraphrase only); no identifiers; mark passages that
fit no code as "CANDIDATE: <short label>" for pass 2; mark disagreement-prone passages
with [CHECK]. At the end, list codes you did not propose anywhere in this case.
Then stop.
```
After the run: in ATLAS.ti, go to each timestamp, decide yourself, and apply, change or reject the codes by hand. Note rejected or changed proposals briefly in your familiarisation memo (this is the audit trail that 3.4 describes). AI-use-log purpose: *proposals in memos (MCP)*.

### S2 — First draft of one case summary (Level 2), one case per run
```
Draft the case summary for Case <n>. Use exactly the headings of my template
(paste the template headings below). Base every sentence on quotations coded in the
documents of Case <n>; give the quotation IDs after each sentence. Paraphrase in
English; no direct quotes; no identifiers. Mark claims that rest on one quotation and
uncertain readings with [CHECK]. Write it into a memo "AI – <date> – case summary
Case <n> draft". Then stop.

<paste the headings of analysis/templates/case_summary_template.md here>
```

### S3 — Inductive candidates (Level 2)
```
Read the quotations in the INDUCTIVE group, the uncoded passages you listed in S1,
and my memos. Propose up to 10 candidate inductive codes. For each: name, one-line
definition, include rule, exclude rule, the quotation IDs that support it, and the
cases it appears in. Do not create the codes. Write them into a memo
"AI – <date> – inductive candidates".
```

## 5. After every session (5 min)

1. Read the `AI – …` memos. For every statement you keep, open the quotation and check it. Rewrite the case summary in your own words (template header: "first draft AI-proposed; checked and rewritten on <date>").
2. Apply any code yourself, by hand. Log new codes in `codebook_v0.md` §F/§H.
3. Untick **Enable MCP Server**. Back up the project bundle again.
4. Add one row to the AI use log on OneDrive: date · tool "Claude Code, <model>" · material "ATLAS.ti project (de-identified)" · purpose "project set-up / retrieval / proposals in memos (MCP)" · output kept · how checked ("against coded quotations"; "project structure checked in ATLAS.ti").
5. Write down the model name once: it fills `[FILL: Claude client and model]` in 3.4.

## 6. What to bring to the orchestration session

Only your rewritten, de-identified case summaries (paraphrase, no quotes), the three display tables (counts and codes, no quotation text), and the list of inductive candidates you accepted. Never transcript text, quotation text or the `AI – …` memos themselves.
