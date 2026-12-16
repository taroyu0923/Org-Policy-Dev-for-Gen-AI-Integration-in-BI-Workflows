# Sub-agent prompt — Chapter 4 (findings), v2

**Created:** Nov 30, 2026; **rewritten Dec 16, 2026** for the approved plan `planning/ch4_plan_2026-12-16.md` (6 analysed cases, three themes). Model: **Claude Opus 5.5**.
**Updated Dec 16 (later):** the quote list is now the Claude project doc `Quote list – Ch4.docx` (project "Thesis Writing: LT Review & Interview franework"). Run this session **inside that Claude project** so that it can read the doc. Ch3 closing pass is applied (3.2 v1.6, 3.4 v1.7). **Before you run:** log one AI-use-log row (purpose: analysis support — drafting Ch4 from memos). After Ch4 is final, remove the quote list from the Claude project and keep the master on OneDrive.

```
Task: draft Chapter 4 (findings) of my master's thesis from my approved plan and my
de-identified analysis memos. Gate 1: paragraph plan → STOP for my approval. Gate 2: draft
all sections in one pass, then STOP. Gate 3: checks. I want to finish today: keep each
report short.

Folders (request access once if not connected; device shell mounts them under $HOME/mnt/):
- Repo: D:\Master\Org-Policy-Dev-for-Gen-AI-Integration-in-BI-Workflows
- Quote list (my checked English, de-identified): Claude project doc "Quote list – Ch4.docx".
  Read it with the Projects tool (project_read). Do not copy it into the repo or any file;
  only the quotes you use go into the chapter. Do not use project_search on interview topics.
Do not open any transcript, translation, recording, interviews/ folder, ATLAS.ti project,
or the participant key. Talk with me in ASD-STE100 Simplified Technical English. Thesis
prose follows planning/writing_style_albert.md.

READ FIRST
1. planning/ch4_plan_2026-12-16.md (APPROVED; structure, words, decisions) — the plan wins
   over any older file.
2. analysis/orchestration_package_2026-12-16.md (case summaries §7, cross-case memos §5,
   theme memos §6, display tables §3, method facts §4, open items §8).
3. chapters/ch1/1.4_aim_rqs.md (RQ v2.1, word for word); chapters/ch3/3.1, 3.2 (v1.6), 3.3 (v1.4),
   3.4 (v1.7) — closed Dec 16: six analysed cases, Case 4 excluded, Case 2 = Belgium.
4. planning/writing_style_albert.md; chapters/ch2/README.md (section numbers for pointers).
5. The quote list (project doc, see above).

HARD RULES
- Write only what the memos support. Every factual sentence must rest on a "Data:" line, a
  case-summary line or a display table in the package. Do not copy "Reading:" lines word
  for word; several are AI-draft phrasing. Never invent a finding, count or quote.
- Counts are "n of 6" (Cases 1, 2, 3, 5, 6, 7). Case 4 was interviewed but not analysed
  (not fully BI work); say so once in 4.1 and do not use Case 4 anywhere else.
- Case 2 location is BELGIUM ONLY (Albert, Dec 16). The package's "Netherlands" for Case 2
  is wrong. Location groups: Belgium = Cases 1, 2; Finland = Case 3; Taiwan = Cases 5, 6, 7.
- Probes: C1a not asked in 3 of 6, B3a in 2 of 6, Section E in 1 of 6. E3a was NOT APPLICABLE
  in the 3 interviews without it (something did go up); never write "E3a not asked" (the
  plan's 4.6 line is corrected by this rule).
- Location is not reported as a finding (too few cases). Variation is reported by incident
  type. Sector, size, tier and tenure are not used (decision A).
- Quotes: only from my quote list, in my English, with "(Case n)"; never from the memos.
  No quote may reveal the sector or company. No participant numbers, no quotation IDs or
  timestamps in the prose (they stay in an HTML comment at the end of each paragraph for
  traceability).
- Themes are analytic outputs: never "emerged". Do not present interview sections as
  themes. Change = only what participants could and could not see; no evolution claim.
- [CHECK] items in the package: "asking has a cost" (Theme 2) and "limits with a cost
  reason" (Theme 3) are KEPT, hedged, one sentence each, stating that they rest on one
  passage or case. Other claims marked [CHECK] in the memos: state them with a hedge or
  leave them out; list your choice in the Gate 3 report.
- No literature discussion (Ch5). At most a pointer "(Section 2.x)". No Claims × cases
  verdicts in Ch4 (they go to Ch5).
- No organisation names; tools as generic labels. CRLF; python read-modify-write; new files
  CRLF; git --no-optional-locks; if .git/index.lock appears, mv it to
  .git/stale-index-lock-<date>; never commit or push.

STRUCTURE (from the approved plan; ≈ 6,900 words, ±10%)
4.1 Introducing the six analysed cases (300)
4.2 Following each case from the rule to the response (2,700): 4.2.1 Case 1 … 4.2.6 Case 7,
    each with the five sub-headings: How the rules arrived · The incident and the fork ·
    The working rule and its source · Anything up? · What the participant could see of change
4.3 Working rules are assembled at the point of use (Theme 1) (1,350) + Table 4.1 source of
    the working rule, 12 own incidents (from package §3.2)
4.4 Rules shape the form of use rather than stop it (Theme 3) (1,100)
4.5 Requests stop at the function that holds the rules, and decisions stay out of view
    (Theme 2) (1,250) + Table 4.2 SQ2 table (from package §3.3)
4.6 Answering the research questions (200) + Table 4.3 themes × cases
Each theme section: central idea → pattern (n of 6) → variation by incident type → counter-
case(s) → nulls → one closing sentence that links back to the research question.

GATE 1 — Paragraph plan (STOP)
Per section: paragraphs with their point (one sentence), the package lines they rest on,
the quote (# from my list) if any, words. Flag any claim that rests on one case. Wait for
"approve".

GATE 2 — Draft
Files: chapters/ch4/4.1_introducing_the_cases.md, 4.2_case_portraits.md,
4.3_working_rules_assembled.md, 4.4_rules_shape_form.md, 4.5_requests_stop.md,
4.6_answering_the_questions.md, each with a version comment at the top (sources used).
Tables in Markdown.

GATE 3 — Checks (short report)
- Each quote matches my list character for character; claim → package-line list per section.
- All counts recomputed from package §3 tables; any mismatch reported.
- No identifiers, no participant numbers, no Case 4 data, Case 2 = Belgium.
- Words per section; em dashes ≤ 2 per page; style-list words avoided.
- Create chapters/ch4/README.md (status, open markers, dependencies on Ch2 and Ch3).
- git diff file list: git --no-optional-locks diff --ignore-cr-at-eol --numstat | awk '$1!=0||$2!=0'
- Tell me if every quote in Ch4 is final, so that the orchestration session can close the
  3.5 marker [PENDING: translation of quoted passages].
- One AI-use-log row for me.
```
