# Memo guide and templates — after coding (Dec 8, 2026)

**Created:** Dec 8, 2026 (orchestration session) · **Uses:** `case_summary_template.md`, `familiarisation_memo_template.md`, `coding_guide_v1.md`, `planning/analysis_plan_2026-11-30.md`, `planning/ch4_outline_draft_2026-11-30.md`
**Where filled memos live:** in the ATLAS.ti project (backed up to Aalto OneDrive) or as files on OneDrive. **Never in the repo.** This file holds templates only; examples are invented.

## 1. Which memos, in which order

| # | Memo (name in ATLAS.ti) | Type | One per | Feeds | Time |
|---|---|---|---|---|---|
| 1 | `Case n – familiarisation` | familiarisation | case | 2, 3 | done (§7 audit if missing) |
| 2 | `Case n – sensemaking` | sensemaking | case | 3, Ch4 4.2, Ch5 | 10 min |
| 3 | `Case n – case summary` | case | case | Ch4 4.2; cross-case memos | 20–30 min (from S2 draft) |
| 4 | `Cross-case – encounter (MQ)` | analytic | study | Ch4 4.3 | 30 min |
| 5 | `Cross-case – downward (SQ1)` | analytic | study | Ch4 4.4 | 30 min |
| 6 | `Cross-case – upward (SQ2)` | analytic | study | Ch4 4.5 | 30 min |
| 7 | `Cross-case – what could be seen of change` | analytic | study | Ch4 4.6 | 15 min |
| 8 | `Theme – <name>` | theme | theme (2–4 in total) | Ch4 4.3–4.5, Ch5 | 15 min each |
| 9 | `Claims × cases` | analytic | study | Ch5 | 20 min |
| 10 | `Quote list – Ch4` | quotes | study | Ch4 | 30 min |
| 11 | `Method – decisions and checks` | method | study | Ch3 closing pass (3.3–3.6) | 15 min |

Add the memo types **analytic**, **theme**, **quotes** and **method** in the Memo Manager (Type > new type), as you did for familiarisation, case and sensemaking.

## 2. Rules for every memo

1. **Paraphrase in English; give the timestamp or quotation ID.** Exact words go only into memo 10 (quote list).
2. **No identifiers:** no names, organisations, teams, internal products, places below country level, exact dates, participant numbers. Write "Case n".
3. **Separate what the participant said from your reading.** Use the labels **Data:** and **Reading:**.
4. **Themes are analytic outputs.** Never write that a theme "emerged". A theme is not an interview section or an a priori code (3.4).
5. **One participant per case:** write "in Case 3", not "in the organisation". Counts are cases out of seven, never percentages.
6. **Change over time:** only what the participant could and could not see.
7. **AI drafts:** an `AI – …` memo is a draft. Your memo is the version that counts; note "first draft AI-proposed (memo name); checked and rewritten <date>".
8. **Link evidence:** in ATLAS.ti, link each analytic or theme memo to 2–5 key quotations (memo > link to quotation), so Ch4 can trace every claim.

## 3. Templates

### 3.1 `Case n – sensemaking` (type: sensemaking)
```
Case n – sensemaking memo · written <date> · sensitising notes, not codes
1. Cue: what made the participant stop and interpret? [timestamp]
2. Readings considered: which readings of the rule did they mention?
3. Reading acted on, and why it seemed plausible to them:
4. Talked over with: nobody / peer / manager / specialist function / rule owner; prompted or unprompted?
5. Sensegiving: did they try to change how anyone else read the rule? With what result?
6. Reading (mine): one or two lines on what this shows about reading rules from below.
```

### 3.2 `Case n – case summary` (type: case)
Use `analysis/templates/case_summary_template.md` (10 headings). Start from the S2 draft if you made one; rewrite it, and check each statement against its quotations.

### 3.3 Cross-case memos 4–7 (type: analytic) — same skeleton for each research question
```
Cross-case – <encounter (MQ) / downward (SQ1) / upward (SQ2) / change> · written <date>
Question: <the RQ or sub-question, word for word from 1.4>
Display used: <coverage matrix / source-of-working-rule table / SQ2 table> (counts only)

1. Pattern across cases
   Data: what most cases show (n of 7), with case numbers and quotation IDs.
   Reading:
2. Variation
   Data: how the other cases differ, and along which attribute (sector, size, location, language, incident type).
   Reading:
3. Counter-case(s)
   Data: the case that does not fit, and why.
4. Nulls that answer the question
   Data: e.g. "nothing went up in n cases"; the participants' own reasons.
5. Against the literature (one line each; detail goes to Ch5): which Ch2 claims this supports or contradicts.
6. Candidate theme(s) → memo 8.
7. For Ch4: the 2–3 points this section must make, and which quotes (memo 10) carry them.
```

### 3.4 `Theme – <name>` (type: theme) — 2 to 4 themes in total
```
Theme – <short name> · written <date>
Central idea (one sentence):
Which research question it answers:
Cases (n of 7): Case _, Case _ ...      Counter-cases: Case _ (why)
Codes that feed it: (a priori and inductive)
Boundary: what this theme is NOT (how it differs from the next theme)
Key quotations (IDs): 
Link to the lenses: typology (STR / PRO / REL) · sensemaking
Why it is a finding, not an interview section or an a priori code:
```
Invented example of a central idea: "Rules were learned from decisions on cases, not from the policy text."

### 3.5 `Claims × cases` (type: analytic)
```
Claims × cases · written <date>
| Claim | Case 1 | 2 | 3 | 4 | 5 | 6 | 7 | Overall (confirmed / mixed / contradicted / not addressed) |
| K1 tier cascade | | | | | | | | |
| K2 formal channels | | | | | | | | |
| ... K3–K11, P2 (as in the case summary template §10) | | | | | | | | |
Cell values: + confirmed · − contradicted · ~ mixed · 0 not addressed
Notes: one line per claim on what decides the overall verdict.
```

### 3.6 `Quote list – Ch4` (type: quotes) — 1–2 quotes per case, 10–15 in total
```
Quote list – Ch4 · written <date>
| # | Case | Ch4 section | Quotation ID / timestamp | Original (Mandarin or English as spoken) | My final English | Checked against original (date) | Why this quote |
| 1 | Case 3 | 4.4 | Q 3:12 | <exact text> | <your translation> | <date> | shows the fork: asked a peer first |
Rules: only quotes you translated and checked yourself (3.5); keep each short; check no identifier remains in the English; a quote must not reveal the case's sector or company when read alone.
```
This memo is the only one with exact words. It goes to the Ch4 drafting session, not to the orchestration session.

### 3.7 `Method – decisions and checks` (type: method)
```
Method – decisions and checks · written <date>  (facts for the Ch3 closing pass)
1. Interviews analysed: n; any not analysed and why.
2. Protocol items not asked in every interview (e.g. C1a, E3a): which, in how many cases.
3. Codebook changes during coding (from codebook §H): list with dates.
4. Inductive codes added (name + one-line definition), number in total.
5. Re-coding: which transcript(s) (case number), interval, what changed, how resolved.
6. Supervisor review: number of excerpts, date, outcome.
7. Member checking: offered n, accepted n, corrections n.
8. AI use: number of sessions by purpose (from the AI use log); any de-identification problem.
9. Claude client and model used with ATLAS.ti.
```

## 4. Order for the next days

1. **Today:** memos 2 and 3 for every case (use S2 for first drafts, then rewrite). Back up after each case.
2. **Next:** memos 4–7, then 8 (themes), then 9.
3. **Then:** memo 10 (quote list) and memo 11 (method facts).
4. **Send to the orchestration session:** the rewritten case summaries (memo 3), the cross-case memos (4–7) and theme memos (8) **without quotation text**, the display tables (counts), and the facts in memo 11. I check them against the Ch4 outline; then the Ch4 prompt runs with memos 3–10.

## 5. Optional Claude Code help (within MCP plan v2, Level 2)

Use only after your own case summaries exist. Paste into Claude Code (MCP on; approve only `create_memo`):
```
Read my memos named "Case 1 – case summary" … "Case 7 – case summary" and the code
counts per case. Draft ONE memo "AI – <date> – cross-case draft <MQ / SQ1 / SQ2 /
change>" with the headings: Pattern across cases · Variation · Counter-case(s) · Nulls
that answer the question · Candidate themes. Give case numbers and quotation IDs for
every statement; English paraphrase only; no direct quotes; no identifiers; mark
statements that rest on one case with [CHECK]. Do not create, apply or remove codes.
Then stop.
```
Then write your own cross-case memo (3.3) from it, and log the session (purpose: proposals in memos (MCP)).
