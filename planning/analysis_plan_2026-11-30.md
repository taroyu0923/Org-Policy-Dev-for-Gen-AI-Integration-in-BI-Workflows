# Analysis plan — seven cases, Dec 1–8, 2026

**Created:** Nov 30, 2026 (set-up kit session) · **Status:** DRAFT FOR ALBERT'S APPROVAL
**Based on:** Pipeline_State.md (Nov 18 state), codebook_v0.md, protocol v1.0 §0 and §10, chapters 3.1, 3.2 (Table 3.1), 3.4, 3.5, 1.4 (RQ v2.1), 2.6, ch2_claims_map_2026-09-29.md.
**Method label:** codebook thematic analysis (Braun & Clarke 2021). Themes are analytic outputs, built by the researcher; never "emerged". Re-coding and supervisor review are consistency checks, not reliability measures.
**ATLAS.ti steps** follow the ATLAS.ti 26 Windows manual (https://manuals.atlasti.com/Win/en/manual/toc.html); unconfirmed steps carry `[CHECK: ATLAS.ti 26]`.

## 1. Step order

1. **Set-up** (`analysis/templates/atlas_setup_checklist.md`).
2. **Coding pass 1** (a priori codes) and **pass 2** (inductive codes), transcript by transcript, with one memo per transcript.
3. **Within-case:** one case summary per case (`analysis/templates/case_summary_template.md`), written from the coded transcript and the memos. No case is compared with another before its summary is written.
4. **Cross-case:** the three displays below, built from ATLAS.ti exports and checked against the case summaries.
5. **Themes:** built by the researcher from the inductive codes and from where the data departs from the spine and the loop. No a priori code may be the answer to the research question (protocol §10). The interview sections are not themes.

## 2. Cross-case displays

| # | Display | Rows × columns | Built in ATLAS.ti from | Researcher step |
|---|---|---|---|---|
| 1 | **Coverage matrix** (protocol §10, after Luna's rubric) | Cases 1–7 × three phases (ENC / IMP / ADA); cell = Covered / Partially covered / Not covered | Code-Document Table: rows = the three `PH_` codes (or code group PHASES), columns = document groups `Case::Case n`; first with counts, then with Binarize (Analyze tab > Code Document Table; https://manuals.atlasti.com/Win/en/manual/CodeDocumentTable/CodeDocumentTable.html). Export to Excel. | The count only shows where a phase was talked about. The cell value is a judgement from the case summary, by a rule fixed before the table is read: [FILL: decision rule for Covered vs Partially covered]. |
| 2 | **SQ2 table** | Cases 1–7 × route known / branch / distance travelled / what came back / reason nothing went up | Route known = document attribute `Route upward known`. Other columns: Code-Document Table with rows = code group SQ2_UPWARD (`INC_FORK_*`, `SQ2_DIST_*`, `SQ2_BACK_*`, `SQ2_WHY_*`), columns = `Case::Case n`, Binarize on. Code Co-Occurrence Table (Analyze tab > Co-Oc Table; https://manuals.atlasti.com/Win/en/manual/CodeCooccurrence/CodeCoOccurrenceTable.html) `INC_FORK_*` × `SQ2_DIST_*`, with one case at a time set as global filter, to check that branch and distance belong to the same incident. | One value per cell from the case summary; distance = furthest point reached. "Nothing went up" is a full answer (1.4). Peer-only = lateral, not "nothing". |
| 3 | **Source-of-working-rule table** | Cases 1–7 × document / ruling / colleague / announcement / tool block / own judgement, plus answer shape and ask again / already know | Code-Document Table: rows = `INC_SOURCE_*` and `INC_STANDING_*`, columns = `Case::Case n`. Answer shape = document attribute. Co-Occurrence `INC_SOURCE_*` × `PRO_procedural` / `REL_relational` (does a ruling travel through people or through a process?). | Value from the case summary; "delivered" is not "used" (claims map). |

Global filter by document group in the Co-Occurrence Table is documented (link above). Whether the Code-Document Table export keeps document-group column names: `[CHECK: ATLAS.ti 26]`. With one participant per case, counts are never reported as frequencies of a practice (3.1: no "how often" claims).

## 3. Claims K1–K11 and P2: held against the data, not used as themes

- Each case summary has a claims table: K1–K11 and P2, each marked **confirmed / contradicted / not addressed**, with a transcript timestamp, never a quote.
- The seven tables are joined in one claims × cases matrix in a memo (not in ATLAS.ti codes). Chapter 4 reports findings in the participants' terms; the matrix is read in Chapter 5.
- Guard rails: no code, code group or theme takes the name of a claim; a theme is not "K5 confirmed". If a theme matches a claim, Chapter 5 says so. K4 (engagement gap) is about a different object (claims map ⚠): note the object each time. K10 is tested only as what participants could see (section 5 below). K5 and K11 are separated by the pre-rule codes (`INC_PRERULE_*`): use around a rule vs use before a rule. P2 is marked only where the participant links the two in their own account.
- Albert's expectations in the claims map (K2, K5 confirm; K7 unsure) are hypotheses; familiarisation memo §0 knowledge counts only if raised in the interview.

## 4. Where sensemaking enters

Sensemaking is a sensitising lens (codebook §E, 3.4 ¶2). It adds no codes and no themes. It enters through the memos only: memo type **sensemaking** in ATLAS.ti, linked to the quotations it refers to, with the prompts **cue** (what made the participant stop and interpret), **plausible reading** (which reading they acted on and why it seemed plausible), **talked over with** (peer / manager / specialist function / nobody; prompted or not) and **sensegiving** (did they try to change how someone else read the rule). The case summary carries a short "sensemaking notes" block. Where the data breaks the lens, record it as a candidate finding.

## 5. Change over time

No evolution section. With one participant per organisation, the rule fixed before the interviews applies to all seven cases: change is reported only as **what each participant could and could not see of it** (3.4 ¶5). Sources: `PH_ADA` segments, `INC_STANDING_*`, `INC_PRERULE_*`, and the dating confidence attribute. "Cannot say" dates are data (protocol §0), not gaps to fill.

## 6. What the orchestration session may receive

Only: de-identified case summaries (anonymised paraphrase, no direct quotes), counts and tables exported from ATLAS.ti (Case 1–7 labels, no document names), and anonymised paraphrases. Never transcript text, translations, recordings, document names with participant numbers, or the participant key. Each use goes in the AI use log on OneDrive.

## 7. Schedule, Dec 1–8 (hard deadline Dec 15)

| Day | Coding and summaries | Chapter 4 |
|---|---|---|
| Tue Dec 1 | Set-up (checklist 1–8); pass 1 on two transcripts; memos | — |
| Wed Dec 2 | Pass 1 on the other four ready transcripts; memos; finish the 7th transcript [PENDING] | — |
| Thu Dec 3 | Pass 1 on the 7th; pass 2 (inductive) across all seven; case summaries Cases 1–4 | — |
| Fri Dec 4 | Case summaries Cases 5–7; export displays 1–3; re-code [FILL: n] transcripts (interval [FILL]) | Paragraph plan (gate 1 of `planning/ch4_writing_prompt.md`); choose quotes and fix their English |
| Sat Dec 5 | Fix codebook §F/§H; claims × cases matrix | Draft 4.1 and 4.2 (cases) |
| Sun Dec 6 | — | Draft 4.3 (main question) |
| Mon Dec 7 | Supervisor sample of [FILL: n] coded excerpts sent | Draft 4.4 (SQ1) and 4.5 (SQ2) |
| Tue Dec 8 | Consistency-check notes for 3.5 | Draft 4.6 and 4.7; checks; Ch4 README |

Risk: the re-coding interval is at most a few days inside this window. State the real interval in 3.5.
