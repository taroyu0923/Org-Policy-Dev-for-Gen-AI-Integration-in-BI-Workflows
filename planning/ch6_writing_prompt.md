# Sub-agent prompt — Chapter 6 (conclusion)

**Created:** Dec 16, 2026 (orchestration session). Model: **Claude Opus 5.5**. Run it in Claude Code (desktop) or in the Claude project with the repo and the PDF folder connected.
**Why now:** Ch4 v1.1 and Ch5 v1.1 are reviewed; Ch1–Ch3 are closed. Ch6 is the last chapter. Budget ≈ 1,500 words (target 25,000 for the thesis; the other chapters total about 24,000 words by a rough count (prose, without the Ch4 block quotes; exact recount after Ch6)).

```
Task: write Chapter 6 (conclusion) of my master's thesis. Gate 1: paragraph plan → STOP
for my approval. Gate 2: draft. Gate 3: checks. Keep each report short; I want to finish
soon.

Folders (request access once if not connected; the device shell mounts them under $HOME/mnt/):
- Repo: D:\Master\Org-Policy-Dev-for-Gen-AI-Integration-in-BI-Workflows
- PDFs: D:\Master\Thesis\Thesis Content
Do not open any transcript, translation, recording, interviews/ folder, ATLAS.ti project,
the participant key, or the Claude project doc "Quote list – Ch4.docx". Ch6 uses no
interview quotes. Talk with me in ASD-STE100 Simplified Technical English. Thesis prose
follows planning/writing_style_albert.md.

SKILL
Load the skill academic-research-skills:academic-paper. Use its writing-quality check
(references/writing_quality_check.md) and its anti-pattern list at Gate 1 (proposed
wording) and at Gate 3. Do not run its full pipeline, literature search, abstract or
peer-review loop. Where the skill and my rules differ, my rules win.

READ FIRST
1. chapters/ch1/1.4_aim_rqs.md (RQ v2.1, word for word) and 1.6_contribution_structure.md
   (three intended contributions; ¶2 says Chapter 6 "concludes the thesis. It sets out the
   contribution, the implications for organisations and directions for further research").
2. chapters/ch4/4.6_answering_the_questions.md and Table 4.3; chapters/ch4/README.md.
3. chapters/ch5/ (all of 5.1–5.6, Table 5.1, README), v1.1.
4. planning/ch5_plan_2026-12-16.md §5 (hand-over for Ch6: implications) and §4
   (contribution check).
5. chapters/ch3/3.1 and 3.2 (design, sample, inclusion criterion); chapters/ch2/2.6 (gap).
6. planning/writing_style_albert.md.

FIXED FACTS (do not reopen)
- 7 interviewed, 6 analysed cases (1, 2, 3, 5, 6, 7); counts "n of 6". Case 4 excluded.
- Themes: T1 working rules are assembled at the point of use (6 of 6); T2 requests stop at
  the function that holds the rules, and decisions stay out of view (6 of 6 / 5 of 6,
  counter-case Case 3); T3 rules shape the form of use rather than stop it (5 of 6,
  counter-case Case 6).
- Claims: intermediaries confirmed; formal channels, cascade, feedback loops, governance
  first mixed; the rest "not addressed" = untested, never "refuted" or "contradicted".
- 1.6 point 3 (relational practices likely most visible) stays as written; 5.5 reports it
  as partly supported: procedural and relational practices visible; who decides visible,
  how decisions are made not visible. Use this wording.
- Variation by incident type only. Change only as what participants could and could not see.

PROPOSED STRUCTURE (≈ 1,500 words; you may reorder with a one-line reason)
6.1 Answering the research questions (≈ 350): one paragraph for the main question, SQ1 and
    SQ2 together, as a synthesis. Do not repeat 4.6 or 5.1 sentence by sentence.
6.2 Contribution (≈ 450): each of the three contributions in 1.6, and what the study now
    supports (point 1 supported; point 2 supported: something goes up but stops below the
    rule owner, and no new rule comes back; point 3 partly supported, wording above).
    State the contribution to the gap in 2.6 (governance seen from the receiving end).
6.3 Implications for organisations and for BI practitioners (≈ 350): from Ch5 plan §5
    only: the people who give rulings act as the channel in practice; what comes back from
    a request may shape later requests; the fork matters, because an act-now reading leaves
    no trace upward and a ruling stays with the one who asked. Write them as implications
    of six case-level accounts, not as tested recommendations (5.6 ¶1). Ch6 is the only
    chapter where advice is allowed; keep it modest.
6.4 Limits and further research (≈ 300): one sentence that points to 5.6 (do not repeat
    the limitations). Then directions that follow from them: the rule-maker's side and
    several participants per organisation; the order of rules and use, and whether early
    use continues as a habit (the open question in 4.6); how a ruling becomes a standing
    rule over time; whether analysts without managerial standing can sell issues upward
    (2.5, 5.4); the claims not addressed here.
6.5 Closing (≈ 50–100, may be the last paragraph of 6.4): one plain closing statement
    that returns to the title "Governance Seen from Below". No aphorism (style guide §2).

HARD RULES
- No new findings, counts or claims. Every factual sentence rests on Ch4 or Ch5; point to
  the section, e.g. "(Section 4.5)", "(Section 5.4)". Counts only as Ch4/Ch5 give them.
- No new literature unless a point cannot be made without it. If you cite, use only keys
  already cited in Ch2 or Ch5 that are in references.bib and not TODO-verify; paraphrase
  with a page checked on the printed PDF page; no new direct quotes.
- Do not attribute this thesis's terms (working rule, ruling, fork, intermediary,
  carriers/recipients) to other authors.
- Do not change Ch1–Ch5. If Ch6 shows that an earlier sentence should change, list it in
  the Gate 3 report as a proposal only.
- No organisation names, participant numbers or quotation IDs. 0–2 em dashes in total.
- Mark gaps [PENDING: …] / [FILL: …] / [CHECK: …]. Never commit or push; CRLF; python
  read-modify-write; assert each old string once; git --no-optional-locks; if
  .git/index.lock appears, mv it to .git/stale-index-lock-claude-<date> and tell me.
- Do not edit planning/Pipeline_State.md (the orchestration session does that).

GATE 1 — Paragraph plan (STOP)
Write planning/ch6_plan_<date>.md (CRLF): per section, paragraphs with point (one
sentence), source (Ch4/Ch5 section or Ch5 plan §5 line), literature if any (key + page,
"PDF-checked"), words. Then max 3 questions for me. Report in chat: file path, total
words, questions. Wait for "approve".

GATE 2 — Draft
Files chapters/ch6/6.1_answering_the_questions.md, 6.2_contribution.md,
6.3_implications.md, 6.4_further_research.md (6.5 inside 6.4 unless the plan says
otherwise), each with a version comment at the top (sources used), plus
chapters/ch6/README.md (status, words per section, dependencies on 1.6, 4.6, 5.x).

GATE 3 — Checks (short report)
- Every claim → Ch4/Ch5 section list; no count that is not in Ch4/Ch5.
- RQ wording matches 1.4 where quoted; 1.6 point 3 wording as fixed above.
- Writing-quality check (skill): flagged terms, em dashes, semicolons, throat-clearing,
  first-person stance (1–3 per section at the author's own claims).
- Words per section (prose, excl. citations; same method as the Ch5 README).
- Proposals for earlier chapters, if any (not applied).
- git diff file list: git --no-optional-locks diff --ignore-cr-at-eol --numstat | awk '$1!=0||$2!=0'
- One AI-use-log row for me.
```
