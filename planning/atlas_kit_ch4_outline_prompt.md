# Sub-agent prompt — ATLAS.ti 26 set-up kit + analysis plan + Ch4 outline

**Created:** Nov 30, 2026 (orchestration session; approved by Albert: options a and b). Paste the block below into a new session.

```
Task: prepare the analysis set-up for my master's thesis. Two parts: (A) an ATLAS.ti 26
set-up kit, (B) an analysis plan, a case-summary template and a Chapter 4 outline.
Do NOT write chapter prose. Do NOT edit any file under chapters/.

Folders (request access once if not connected; the device shell mounts them under $HOME/mnt/):
- Repo: D:\Master\Org-Policy-Dev-for-Gen-AI-Integration-in-BI-Workflows
Do not connect or open any transcript folder.

Talk with me in ASD-STE100 Simplified Technical English.

HARD RULES
- Never open, read or list files under interviews/, any "de-id transcripts" folder,
  analysis/working/, or any filled template, memo, contact summary or transcript.
  You work from the design documents only. If you need data, write [FILL] or [PENDING].
- No organisation names, no participant numbers next to case descriptions. Use Case 1–7
  as in Table 3.1 (chapters/ch3/3.2_participants_sampling.md).
- No a priori code may be the answer to the research question (protocol §10).
  Sensemaking is a sensitising lens: it goes into memo prompts, NOT into codes.
- Codebook thematic analysis (Braun & Clarke 2021). Never write that themes "emerged".
  Re-coding and supervisor review are consistency checks, not reliability measures.
- ATLAS.ti AI coding features stay off. Desktop only.
- Do not cite a source you have not checked. If a claim about ATLAS.ti 26 features or
  import formats comes from the web, give the URL. If you cannot confirm it, mark it
  [CHECK: ATLAS.ti 26].
- Edit in place with python read-modify-write; new .md files with CRLF line endings.
  Use git --no-optional-locks (or GIT_OPTIONAL_LOCKS=0). If .git/index.lock appears,
  mv it to .git/stale-index-lock-<date> and tell me. Never commit or push.

READ FIRST (in this order)
1. planning/Pipeline_State.md — section "Nov 18, 2026 — state after fieldwork"
2. analysis/templates/codebook_v0.md (§A updated Nov 18)
3. research-design/interview_protocol_v1.0.md (§0 RQ map, §10 analysis notes)
4. chapters/ch3/3.1, 3.2 (Table 3.1), 3.4 (analysis), 3.5 (consistency checks)
5. chapters/ch1/1.4_aim_rqs.md (RQ v2.1, fixed wording) and 1.6 (chapter map)
6. chapters/ch2/2.6_lens_and_gap.md and chapters/ch2/README.md (claims to test)
7. planning/ch2_claims_map_2026-09-29.md (K1–K11, P2)
8. analysis/templates/familiarisation_memo_template.md, contact_summary_template.md
9. planning/writing_style_albert.md (for the Ch4 outline headings only)

Facts (do not change): 7 interviews, 7 organisations, one participant each, all
operational tier; 4 EU (Belgium, Finland), 3 Asia (Taiwan; one also Singapore);
October to 5 November 2026; 3 in Mandarin, 4 mixed Mandarin/English; all participants
joined before their organisation's GenAI rules existed. Coding in Mandarin, in ATLAS.ti 26.
6 transcripts ready, the 7th in progress. Hard deadline Dec 15; Chapter 4 to be drafted
Dec 4–8.

PART A — ATLAS.ti 26 set-up kit
A1. analysis/templates/atlas_codebook_import_v1.xlsx
    - First check the codebook import format that ATLAS.ti 26 (Windows desktop) accepts
      (column names, code groups, comments). Use the official ATLAS.ti manual; give the URL
      in the checklist. If you cannot confirm it, use the closest documented format and
      mark it [CHECK: ATLAS.ti 26].
    - Codes from codebook_v0.md §C (STR, PRO, REL), §D (phases ENC/IMP/ADA; governed
      object DATA/MODEL/CONTENT/ETHICS), and the SQ2 and incident codes from §B that are
      better as codes than as attributes (branch at the fork; distance travelled; what
      came back; reason nothing went up; one-off → standing rule; source of working rule;
      pre-rule practice). Use a clear prefix system (e.g. STR_, PRO_, REL_, PH_, OBJ_,
      SQ2_, INC_). Say which §B items you kept as attributes and why.
    - Each code: name, definition, include rule, exclude rule in the comment field
      (from codebook_v0.md; do not invent new definitions; where you must shorten,
      keep the meaning).
    - Code groups: STR/PRO/REL spine; phases; governed object; SQ1 downward; SQ2 upward.
    - No inductive codes (they come during coding). Add one empty group "INDUCTIVE".
A2. analysis/templates/case_attributes_v1.xlsx (or .csv) — one row per Case 1–7 with
    the §A attributes as document-group or variable values (check what ATLAS.ti 26 uses
    for document attributes; mark [CHECK] if unsure). Values only from Table 3.1;
    every unknown value = [FILL].
A3. analysis/templates/atlas_setup_checklist.md — one page, numbered steps:
    install from download.aalto.fi; sign in with the @aalto.fi account; create the
    project; turn off AI coding features (say where); import the codebook; import the
    de-identified transcripts (from the OneDrive folder; file names P<nn>_deid_clean.md
    or converted .docx — check which formats ATLAS.ti 26 imports); create document
    groups; memo types (familiarisation, case, sensemaking); export the project bundle
    as a backup to Aalto OneDrive after each session; log the codebook change log.
    Add an "MCP set-up (optional)" block, from planning/atlas_mcp_plan_2026-11-30.md §0:
    check the version is 26.1 or later; enable the MCP server (File > Options > ATLAS.ti)
    only during a set-up session; connect Claude Desktop (bundle) or Claude Code (HTTP);
    allowed tasks only (import codebook, groups, attributes, export tables); import the
    transcripts by hand, not through MCP; never apply or suggest codes; turn the server
    off after the session; one AI-use-log row per session. Cite the ATLAS.ti manual URL.
    Add a short "Coding pass plan" (pass 1 spine + SQ codes, pass 2 inductive,
    re-coding of [FILL: n] transcripts after [FILL: interval] for 3.5).
A4. Update codebook_v0.md §H change log with one line pointing to the import file.

PART B — analysis plan, case-summary template, Chapter 4 outline
B1. planning/analysis_plan_2026-11-30.md (≈1–2 pages)
    - Step order: within-case first (one case summary per case), then cross-case.
    - Cross-case displays: (1) coverage matrix cases × three phases (Covered / Partially /
      Not covered, as in protocol §10); (2) SQ2 table: case × route known / branch /
      distance travelled / what came back / reason; (3) source-of-working-rule table.
      Explain how each display is built from ATLAS.ti (Code-Document Table, code
      co-occurrence) and mark tool steps you could not confirm as [CHECK: ATLAS.ti 26].
    - How the claims K1–K11 and P2 are held against the data (confirm / contradict /
      not addressed), without letting them become themes.
    - Where sensemaking enters (memos; cue, plausible reading, talked over with).
    - Change over time: reported only as what each participant could and could not see
      (3.4 ¶5). No evolution section.
    - What the orchestration session may receive: only de-identified case summaries,
      counts and anonymised paraphrases. No transcript text.
    - A day-by-day schedule Dec 1–8 for coding, summaries and Ch4 drafting.
B2. analysis/templates/case_summary_template.md — ½–1 page per case, same headings for
    every case: case attributes (from Table 3.1); how the rules arrived; incident (type,
    one generalised line); the fork; working rule and its source; anything up, how far,
    what came back, reason if nothing went up; what the participant could see of change;
    sensemaking notes; candidate inductive codes; claims K/P confirmed or contradicted.
    State at the top: de-identified, anonymised paraphrase only, no direct quotes.
B3. planning/ch4_outline_draft_2026-11-30.md
    - Chapter 4 = findings. Budget: findings 8,000 words in the original split, minus
      the Chapter 3 overrun (Ch3 is ≈4,028 against 3,000; the overrun is offset in
      Ch4–6). Propose a budget (target ≈6,500–7,000) and say how you got it.
    - Structure: 4.1 overview of the cases (short, points to Table 3.1);
      4.2 the cases one by one (Case 1–7, the same sub-headings each, ≈400–500 words per
      case) OR grouped presentation — give both options with the trade-off, recommend
      one; then cross-case sections ordered by the research questions
      (main question: encounter and interpretation; SQ1 downward; SQ2 upward), and a
      short section on what participants could see of change.
    - For each section: purpose, the display or table it uses, which codes feed it,
      word budget, and the marker [PENDING: coding] where results go.
    - Headings follow the style guide (they say what the section does). No results,
      no invented findings, no quotes.
    - List the dependencies on Chapter 2 (2.2–2.4 still to write) and on 3.4.

STEP C — Report back (in STE)
- Files written (paths); for each, one line on what it contains.
- Every [CHECK] and [FILL] you left, with the reason.
- The ATLAS.ti URLs you used.
- Anything in the design documents that contradicts the Nov 18 facts (report; do not fix).
- Git: output of
  git --no-optional-locks diff --ignore-cr-at-eol --numstat | awk '$1!=0||$2!=0'
  and the list of new untracked files.
```

## After the run (orchestration session)
Review the five files; check the codebook definitions against codebook_v0.md; update Pipeline_State.md and the project mirror; give Albert the PowerShell commit commands.
