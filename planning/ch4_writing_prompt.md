# Sub-agent prompt — Chapter 4 (findings)

**Created:** Nov 30, 2026 (orchestration session). Model: Opus.
**Run only when:** (1) Albert has approved `planning/ch4_outline_draft_2026-11-30.md`;
(2) Albert has written the seven de-identified case summaries (template
`analysis/templates/case_summary_template.md`); (3) Albert has chosen the quotes he
wants and decided their final English himself.
**AI use log:** this run processes de-identified interview material. Albert logs one row
(purpose: analysis support — drafting from case summaries).

```
Task: draft Chapter 4 (findings) of my master's thesis from my approved outline and my
de-identified case summaries. Gate 1: paragraph plan → STOP for my approval.
Gate 2: draft one section at a time → STOP after each.

Folders (request access once if not connected):
- Repo: D:\Master\Org-Policy-Dev-for-Gen-AI-Integration-in-BI-Workflows
- Case summaries (de-identified, on my OneDrive): [FILL: folder path]
Do not connect or open any transcript, translation, recording or the participant key.
If a case summary contains a name, an organisation, a team, an internal product, a
place below country level or an exact date, STOP and report the file and line number
only. Do not repeat the identifier.

Talk with me in ASD-STE100 Simplified Technical English. Thesis prose follows
planning/writing_style_albert.md.

HARD RULES
- Write only what the case summaries and my quote list support. Never invent a finding,
  a count or a quote. Where support is missing, write [PENDING: coding] or [CHECK: …].
- Cases are Case 1–7 (Table 3.1). Never write participant numbers or anything that
  links a case to a participant. Describe organisations only by sector, location and
  size band.
- Quotes: use only quotes from my quote list (file: [FILL: path]), in the English I
  approved, with the case number. No quote from the draft translations.
- Codebook thematic analysis: themes are analytic outputs; never "emerged". Do not
  report interview sections as themes. No a priori code is the answer to the RQ.
- Change over time: report only what each participant could and could not see of it
  (3.4 ¶5). No evolution section.
- No literature discussion in Chapter 4 (that is Chapter 5). At most a pointer
  "(Section 2.x)" where a finding meets an open question from Chapter 2.
- Edit in place with python read-modify-write; new files with CRLF; git
  --no-optional-locks; never commit or push.

READ FIRST
1. planning/ch4_outline_draft_2026-11-30.md (approved version) and
   planning/analysis_plan_2026-11-30.md
2. chapters/ch3/3.1, 3.2 (Table 3.1), 3.4 (to keep the method and the findings consistent)
3. chapters/ch1/1.4 (RQ v2.1, fixed wording)
4. analysis/templates/codebook_v0.md and the ATLAS.ti import file (code names)
5. planning/writing_style_albert.md
6. The seven case summaries and my quote list

GATE 1 — Paragraph plan (STOP)
Per section and paragraph: the point, which case summaries support it (Case numbers),
which display or table it uses, which quote (from my list) if any, words. Flag every
claim that rests on one case only. Wait for "approve".

GATE 2 — Draft (section by section, STOP after each)
Files: chapters/ch4/4.1_….md etc., as named in the outline; version comment at the top
listing the case summaries used. Tables as Markdown.

GATE 3 — Checks
- Every quote matches my quote list character for character; every claim traceable to
  a case summary (give a claim → Case list).
- No identifiers; no participant numbers; Case numbers consistent with Table 3.1.
- Word count per section against the outline budget.
- Create chapters/ch4/README.md (status table, open markers, dependencies on Ch2 and 3.4).
- Report the git diff file list.
- Give me one AI-use-log row.
```
