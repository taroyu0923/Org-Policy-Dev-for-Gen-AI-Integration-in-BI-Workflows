# Sub-agent prompt — Ch1/Ch3 pass after Ch4 (Dec 16, 2026)

**Created:** Dec 16, 2026 (orchestration session). Model: **Claude Opus 5.5**. Run it in Claude Code (desktop) or in the Claude project with the repo connected. Small pass: three gates, short reports.
**Why:** Ch4 is drafted (v1.1, all quotes final). Four places in Ch1 and Ch3 still describe the state before Ch4, and the 3.5 marker can close.

```
Task: a small closing pass on Chapters 1 and 3 of my master's thesis, now that Chapter 4
is drafted. Gate 1: paragraph plan → STOP for my approval. Gate 2: edit. Gate 3: checks.
Keep each report short.

Folder (request access once if not connected; the device shell mounts it under $HOME/mnt/):
- Repo: D:\Master\Org-Policy-Dev-for-Gen-AI-Integration-in-BI-Workflows
Do not open any transcript, translation, recording, interviews/ folder, ATLAS.ti project,
the participant key, or the Claude project doc "Quote list – Ch4.docx". Talk with me in
ASD-STE100 Simplified Technical English. Thesis prose follows planning/writing_style_albert.md.

SKILL
Load the skill academic-research-skills:academic-paper. Use its writing-quality check
(references/writing_quality_check.md) and its anti-pattern list at Gate 1 (for the
proposed wording) and at Gate 3. Do not run its full pipeline, literature search,
bilingual abstract or peer-review loop. Where the skill and my rules differ, my rules win.

READ FIRST
1. chapters/ch4/ (all files and README, v1.1): this is the state that Ch1 and Ch3 must agree with.
2. chapters/ch1/1.4_aim_rqs.md, 1.5_approach_scope.md, 1.6_contribution_structure.md, README.md.
3. chapters/ch3/3.1–3.5 and README.md; planning/ch3_closing_plan_2026-12-16.md v2 (applied).
4. analysis/orchestration_package_2026-12-16.md §2 and §4 only (decisions, method facts).
5. planning/writing_style_albert.md.

FIXED FACTS (do not reopen)
- 7 interviews, 6 analysed cases (1, 2, 3, 5, 6, 7); Case 4 excluded (did not meet the
  BI-work criterion, 3.2 ¶1). Counts "n of 6". Case 2 = Belgium only.
- Variation is reported by incident type only (decision A); not by location, sector, size or tier.
- Change is reported only as what each participant could and could not see (3.4, last ¶).
- Ch4: 4.1 cases; 4.2 case portraits; 4.3–4.5 three themes; 4.6 short answers to the
  research questions; Tables 4.1–4.3.

ITEMS
1. 3.5 ¶4: remove [PENDING: translation of quoted passages]. Approved already
   (closing plan v2, row 3.5 ¶4): every quote in Ch4 is final. No other change in 3.5.
2. 3.1 ¶3: remove [PENDING: analysis after fieldwork]. Change "from an embedded design to
   seven cases with one participant each" so that it states seven interviewed, six analysed
   (pointer to Section 3.2). Check the sentence "the cases add variation in sector, size and
   location" against decision A and 3.4; propose a hedge if needed (e.g. the cases differ in
   these respects, but variation was analysed by incident type only).
3. 1.4 ¶5, last sentence ("In the depth case where change was expected …"): the depth case
   no longer exists. Align with 3.4 last ¶. RQ v2.1 and the BI practitioner definition in
   1.4 stay word for word.
4. 1.5: check against Ch4 (six analysed cases, the analysis, the scope). Propose a change
   only if something is wrong.
5. 1.6 ¶2: check the chapter outline against Ch4 (portraits, then themes, then 4.6 short
   answers) and against Chapter 6 ("answers the research questions" now overlaps 4.6).
   Propose wording. Do NOT touch 1.6 ¶1 (contributions): it is checked after Ch5.
6. READMEs: chapters/ch3/README.md (state after Dec 16: section versions, open markers =
   none if items 1–2 close them, word counts with the same method as before);
   chapters/ch1/README.md (stale [PENDING: interviews Oct 5–19] line; versions).

HARD RULES
- Paragraph plan approved before any chapter edit (Gate 1). Item 1 is pre-approved.
- No new facts. Every changed sentence must rest on Ch4, the package §2/§4, or 3.2–3.5.
- Do not change quotes, page numbers, citation keys or claim strength.
- No organisation names; no participant numbers.
- Version comment at the top of each changed file (what changed, source, "approved by
  Albert <date>").
- CRLF line endings; python read-modify-write; assert each old string occurs once;
  git --no-optional-locks; if .git/index.lock appears, mv it to
  .git/stale-index-lock-claude-<date> and tell me; never commit or push.
- Do not edit planning/Pipeline_State.md (the orchestration session does that).

GATE 1 — Paragraph plan (STOP)
Write planning/ch1_ch3_post_ch4_plan_2026-12-16.md (CRLF): per item, a table
"¶ | Now | Proposed | Fact (source)", words before → after. Report in chat: file path,
open questions (max 3). Wait for "approve".

GATE 2 — Edit
Apply the approved rows only.

GATE 3 — Checks (short report)
- No [PENDING], [FILL] or [CHECK] left in Ch3 prose outside HTML comments (list any that remain).
- grep outside HTML comments in chapters/ch1 and chapters/ch3: "seven cases", "depth case",
  "Netherlands", "supervisor review" → 0 hits, or explain each.
- Writing-quality check (skill) on the changed paragraphs; em dashes ≤ 2 per page.
- Words per changed section, before → after (same method as the READMEs).
- git diff file list: git --no-optional-locks diff --ignore-cr-at-eol --numstat | awk '$1!=0||$2!=0'
- One AI-use-log row for me.
```
