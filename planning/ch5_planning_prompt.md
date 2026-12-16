# Sub-agent prompt — Chapter 5 (discussion): plan first, draft later

**Created:** Dec 16, 2026 (orchestration session). Model: **Claude Opus 5.5**. Run it in the Claude project or in Claude Code with the repo and PDF folders connected.
**Two stages.** Stage A (today, parallel with the Ch4 session): outline and paragraph plan, then STOP. Stage B (after Albert approves the Ch4 draft): draft from the approved plan. Do not start Stage B in the same run unless Albert says so.

```
Task: plan Chapter 5 (discussion) of my master's thesis. Stage A only: an outline and a
paragraph plan, then STOP for my approval. Stage B (draft) comes later, after my Ch4 draft
is approved. Keep reports short; I want to finish soon.

Folders (request access once if not connected; device shell mounts them under $HOME/mnt/):
- Repo: D:\Master\Org-Policy-Dev-for-Gen-AI-Integration-in-BI-Workflows
- PDFs: D:\Master\Thesis\Thesis Content
Do not open any transcript, translation, recording, interviews/ folder, ATLAS.ti project,
the participant key, or the project doc "Quote list – Ch4.docx". Ch5 uses no new interview
quotes; it points to Ch4 sections. Talk with me in ASD-STE100 Simplified Technical English.
Thesis prose follows planning/writing_style_albert.md.

READ FIRST
1. planning/ch4_plan_2026-12-16.md (approved Ch4 structure: themes T1–T3, Tables 4.1–4.3).
   If chapters/ch4/ exists, read the draft too; the draft wins over the plan.
2. analysis/orchestration_package_2026-12-16.md §2 (decisions), §3.5 (Claims × cases, full
   table and notes), §4 (method facts), §5 (cross-case memos: only "Data:" and claim lines),
   §8 (open items).
3. planning/ch2_claims_map_2026-09-29.md (K1–K11, P2; sources; "Albert's picks" are
   hypotheses, never findings).
4. chapters/ch1/1.4_aim_rqs.md (RQ v2.1), 1.6 (claimed contributions); chapters/ch2/ all
   sections (2.1–2.6) and README; chapters/ch3/3.1–3.6 (method as reported, Dec 16).
5. planning/writing_style_albert.md; planning/Pipeline_State.md (Dec 16 entry).

FIXED FACTS (do not reopen)
- Counts are "n of 6" (Cases 1, 2, 3, 5, 6, 7). Case 4 excluded (did not meet the BI-work
  criterion); never discuss Case 4 data. Case 2 = Belgium only.
- Themes: T1 working rules are assembled at the point of use (6 of 6); T2 requests stop at
  the function that holds the rules, decisions stay out of view (6 of 6 / 5 of 6, counter-
  case Case 3); T3 rules shape the form of use rather than stop it (5 of 6, counter-case
  Case 6).
- Claim verdicts (memo 9): K9 confirmed; K1, K2, K7, K11 mixed; K3, K4, K5, K6, K8, K10, P2
  not addressed (K5: contradicted in Case 7, partly in Case 2). Cells resting on one passage
  are listed in package §3.5; hedge them.
- Variation is reported by incident type only, never by location, sector, size or tier.
- Change = only what participants could and could not see; no claim about how governance
  evolved inside the organisations.

PROPOSED STRUCTURE (≈ 4,000 words; you may reorder with a one-line reason)
5.1 What the study found, in answer to the research questions (≈ 400)
5.2 Working rules and intermediaries (T1 vs K9, K2, K6; Sections 2.2, 2.4) (≈ 700)
5.3 Form of use, not bypass (T3 vs K5, K11; Section 2.3) (≈ 650)
5.4 Upward traffic and hidden decisions (T2 vs K7, K1, K8; Section 2.5) (≈ 650)
5.5 What the two lenses add (structural/procedural/relational spine and sensemaking;
    Section 2.6) (≈ 500)
5.6 Implications for organisations and for BI practitioners (≈ 400)
5.7 Limitations (≈ 700), at least: six analysed interviews support claims at the level of
    each case, not claims about how common a pattern is across organisations (this replaces
    an adequacy sentence in 3.2, which points here); one participant per organisation (no
    rule-maker view); self-report and recall; one researcher coded, one re-coding check, no
    second reader; AI drafts of summaries and memos (Section 3.4); probes not asked (C1a 3 of
    6, B3a 2 of 6, Section E 1 of 6); translation by the researcher; insider position;
    "not addressed" claims are untested, not refuted.
Ch6 (conclusion, future research) is a separate prompt; do not plan it here.

HARD RULES
- "Not addressed" is not "contradicted". Mixed verdicts are discussed as mixed, with the
  cases on each side.
- Literature: only sources in references.bib that are not TODO-verify. Every direct quote
  and page number must be checked against the PDF page in D:\Master\Thesis\Thesis Content
  (literature/notes/ show where to look; never quote a note or NotebookLM answer
  unchecked). Prefer paraphrase with a page. Do not attribute this thesis's own terms
  (working rule, fork, carriers/recipients) to other authors.
- No new findings and no counts that are not in package §3 or the Ch4 draft. Point to Ch4
  sections, e.g. "(Section 4.3)".
- No organisation names; no participant numbers; no quotation IDs in prose.
- Mark gaps [PENDING: …] / [FILL: …] / [CHECK: …]. Never commit or push; CRLF; python
  read-modify-write; git --no-optional-locks; if .git/index.lock appears, mv it to
  .git/stale-index-lock-<date>.

STAGE A OUTPUT (then STOP)
Write planning/ch5_plan_<date>.md (CRLF) with:
1. Section table: heading, words, purpose (one line), Ch4 sections and claims it uses.
2. Paragraph plan per section: point (one sentence), evidence (theme / package line /
   claim cell), literature (bib key + page, "PDF-checked" or "to check"), words.
3. Claims map: each K-claim → where it is discussed and how it is worded (confirmed /
   mixed / not addressed).
4. Contribution check: each contribution claimed in 1.6 → where Ch5 supports it, or
   "not supported: change 1.6" (a proposal only; do not edit Ch1).
5. Questions for me (max 5).
Report in chat: file path, total words planned, open questions. Wait for "approve".

STAGE B (only after "approve" and an approved Ch4 draft)
Files chapters/ch5/5.1_… to 5.7_… (CRLF), each with a version comment (sources used), plus
chapters/ch5/README.md. Then a short check report: quotes checked against PDF pages,
words per section, open markers, git diff file list
(git --no-optional-locks diff --ignore-cr-at-eol --numstat | awk '$1!=0||$2!=0'), and one
AI-use-log row for me.
```
