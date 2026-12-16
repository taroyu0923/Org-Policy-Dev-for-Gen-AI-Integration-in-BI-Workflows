# Thesis Pipeline — Session Handoff State

**Canonical location:** `planning/Pipeline_State.md` in the repo. The Claude-project copy is a mirror.
**Last updated:** Dec 16, 2026 — **all six chapters drafted and reviewed (Ch4, Ch5, Ch6 new; Ch2 2.2–2.4 reviewed); 25,086 prose words** (see the Dec 16 entries in the Nov 18 section). Earlier: Nov 18, 2026 — **fieldwork done: 7 interviews in 7 organisations, one participant each (4 EU, 3 APEC); depth/breadth strata dropped on the supervisor's advice; new title accepted; ATLAS.ti 26.** See "Nov 18, 2026 — state after fieldwork" below; it supersedes older lines in this file where they disagree. Earlier: Oct 14, 2026 — **pilot done (testing only, not data); interview protocol v1.0 (45–60 min)** after the supervisor's comments of Oct 12; Oct 9: TENK p. 9 checked against the PDF (M12 ✅), fieldwork kit (consent email, preparation note, pilot runbook, AI use log template). Earlier: Oct 6 supervisor meeting (see below); Oct 2, 2026 — **S6 sensemaking add-reference pass compiled (G4–G10; Cluster G 3 → 10)**; earlier: Oct 1, 2026 — **Chapter 1 drafted (v1, 1,977 words) + supervisor sheet**; **§11 tally final under R1: 28–29 of 36 (78–81%)**; S3 spot-check + phase 2 done; page fixes in 14 notes; 8 bib-key headers fixed; S1 partly reconstructed. Earlier Oct 1: **D6 recoded to documented absence; §11 tally now 23–25 of 36 (64–69%)**; S3 §11 spot-check briefed. Earlier Oct 1: 2.5 drafted (v1); §2.5 writing brief (`planning/ch2_2.5_writing_prompt.md`) with a PDF pre-check of its sources: **C10 checked**, **D6 champion content not in the PDF**, several note pages corrected; 25,000-word budget restored again. Earlier: Oct 1 — Chapter 3 drafted except 3.3 and reviewed (`planning/ch3_review_2026-10-01.md`). Sep 30 — S4 methods foundation (Cluster M). Sep 29 — S5 add-reference pass (B9, E5, E6, G1, G2, G3; all PDF-verified). Sep 11 — S3 gap-fill; cluster-numbered filenames; §11 harvest; template v2.4.

**Read before continuing:** this file → `planning/query_template_v2.4.md` → `planning/LitReview_Process_v2.md` → `research-design/` → `literature/search_log.md`.

---

## Nov 18, 2026 — state after fieldwork (orchestration session)

**This section supersedes older lines in this file where they disagree** (especially "Sampling — embedded multiple-case", the Depth A threshold, the 14-participant sample and "Interviews Oct 5–19").

**Fieldwork and design**
- **Fieldwork done:** 7 interviews (Albert, Nov 18; an earlier "8" was a slip). 7 organisations, one participant each: 4 in the EU, 3 in APEC economies. All 7 consents are in (signed form or email reply). The pilot is not data. Breadth 6 (digital platform, Japan) was not interviewed.
- **Design change (Albert, Nov 18; recommended by the supervisor):** the depth/breadth strata are dropped. Each organisation is one case with one participant. Analysis goes case by case, then across cases. With no depth case, the **Depth A change threshold no longer applies**. This replaces the "Settled" items on the strata and the threshold in the Oct 6, Oct 14 and Nov 18 handoffs.
- **Sample size:** at the seminar the discussant asked about the number of interviews; the supervisor confirmed that 6 interviews are enough.
- **Title accepted by the supervisor:** "Governance Seen from Below: How BI Practitioners Encounter, Interpret and Act on Their Organisations' Rules for Generative AI". Albert changes the registered title at Aalto. Chapter files and Google Docs still carry the old title.
- **Seminar (Nov 4):** research plan presented (`Claude outputs/Research_Plan_Presentation.pptx`; research plan in the Claude project, `claude/research-design/research_plan_seminar_2026-10-28.md`).

**Analysis set-up**
- **Transcripts:** `planning/transcript_processing_prompt.md` v2 (sub-agent: clean-up, then a full draft English translation as a reading aid; Albert checks against the Teams recording; coding stays in Mandarin). P01 processed; transcription and analysis of the others in progress (Albert).
- **Coding tool:** ATLAS.ti **26** desktop, Aalto licence, AI coding features off, project backups to OneDrive.
- **Backup of the interview kit to Drive:** probably not run (Albert, Nov 18). Albert to run it.

**Decisions for the chapters — APPLIED Nov 18** (`planning/ch1_ch3_case_design_plan_2026-11-18.md`, approved by Albert): 1.5 v1.4, 1.6 v1.4, 3.1 v1.2, 3.2 v1.3, 3.3 v1.2, 3.4 v1.4, 3.5 v1.2, 3.6 v1.4, 3.7 v1.3; Ch3 4,150 → 4,028 prose words + Table 3.1; codebook §A, root README title and both chapter READMEs updated. Remaining Ch3 markers: `chapters/ch3/README.md`. Original list:
- 3.4 `[FILL: coding software]` → ATLAS.ti 26 under Aalto University's licence; half a sentence in 3.6 on the desktop project and OneDrive backups.
- 3.6 `[PENDING: form sent before each interview]` and `[PENDING: consent obtained]` can close (all 7 consents in).
- 3.7 S1: **option (b)**: state that the S1 search record is partial (planned sources only).
- 1.5 ¶1 `[PENDING: interviews Oct 5–19]`: replace with final text in the Ch1 paragraph plan.
- 3.2 Breadth 6 `[FILL: tier]`: goes away (not interviewed; Table 3.1 is rebuilt for 7 single-participant cases).
- Text affected by the design change: 1.5 (maybe 1.6), 3.1, 3.2 + Table 3.1, 3.3 (Depth A safeguards, G2), 3.4 (strata, threshold), 3.5, 3.6 (reporting by tier); check 2.6 (carrier/recipient sampling argument); `analysis/templates/codebook_v0.md` "Case" attribute.
- `chapters/ch3/README.md` still says "no AI on interview content" and "Teams transcription the one exception" (both before the Oct 6 rule change). Update with the Ch3 edits.

**Open problems**
1. **Data location (privacy):** de-identified transcripts are in the repo folder on D: (`interviews/transcripts/de-id transcripts/`, git-ignored), but the consent form, 3.6 and `analysis/README.md` say Aalto OneDrive. Recommended: move the folder to OneDrive. Confirm that raw Teams transcripts (with names) are on OneDrive only. **Fix accepted (Nov 18):** identifiable data are on OneDrive; Albert moves the de-identified folder into his OneDrive sync folder; then update the folder path in `planning/transcript_processing_prompt.md` and close 3.6 `[PENDING: de-identified copies moved to OneDrive]`.
2. **Translation wording:** 3.5 ("only quoted passages translated"), 3.6 ("of Mandarin passages") and the wording card §9 sentence do not match the full draft translation. **Resolved Nov 18** (3.5 ¶4, 3.6 ¶5). The wording card §9 model sentence still says only quotations were translated; it is not used in the chapter.
3. **Pace:** full draft end of November; hard deadline Dec 15. Analysis, 2.2–2.4 and Ch4–6 still ahead.

**Next steps (orchestration):** (1) ~~paragraph plan for the Ch1/Ch3 case-design, marker and translation edits~~ done Nov 18; (2) ATLAS.ti 26 set-up kit (codebook import sheet, checklist; case attributes for 7 single-participant cases); (3) analysis plan and Ch4 outline; (4) briefs for 2.2–2.4; (5) Google Docs update (incl. new title); (6) three `[CHECK: page]` items in the supervisor design doc.

**Nov 30, 2026:** 6 of 7 transcripts done. ATLAS.ti MCP server (26.1+) to be used for set-up tasks only, never in the orchestration session (planning/atlas_mcp_plan_2026-11-30.md, approved by Albert); 3.4 v1.5, 3.6 v1.5, AI use log template updated. Prompts written: `planning/atlas_kit_ch4_outline_prompt.md` (ATLAS.ti kit, analysis plan, case-summary template, Ch4 outline), `planning/ch2_2.2-2.4_writing_prompt.md`, `planning/ch4_writing_prompt.md`. Full draft now due after Nov 30; Albert to agree a new date with the supervisor.

**Dec 1, 2026:** ATLAS.ti set-up kit, analysis plan, case-summary template and Ch4 outline (draft, 6,900 words, Option A) written (Nov 30; files in `analysis/templates/` and `planning/`). Participant list corrected by Albert: Case 2 = Belgium and the Netherlands, Mandarin as used in mainland China; Case 3 = networking and telecommunications; applied to 3.2 v1.4 (Table 3.1), 3.3 v1.3, 3.5 v1.3, codebook §A, contact summary template, `case_attributes_v1.xlsx` (`planning/ch3_table31_corrections_plan_2026-12-01.md`, approved). Case 4 language variety: Taiwanese Mandarin and English (Albert, Dec 1; 3.2 v1.5, marker closed). Case 3 developer role meets the 3.2 ¶1 criterion (Albert, Dec 1).

**Dec 1, 2026 (later):** MCP scope widened to Levels 0+1+2 (set-up, retrieval, proposals in memos; AI may draft case summaries, Albert checks and rewrites) — planning/atlas_mcp_plan_2026-11-30.md v2, approved; ATLAS.ti 26.2.0; client Claude Code with deny list. 3.4 v1.6, 3.5 v1.4, 3.6 v1.6, checklist, AI use log and case-summary templates updated. Session guide: `planning/atlas_mcp_claude_code_guide.md`.

**Dec 16, 2026:** Coding and cross-case analysis done (`analysis/orchestration_package_2026-12-16.md`, `analysis/codebook_draft_H13-H20.md`). **6 of 7 cases analysed** (Cases 1, 2, 3, 5, 6, 7); Case 4 excluded: did not meet the BI-work criterion. Three themes: T1 working rules assembled at use (6/6); T2 upward traffic stops, decisions hidden (6/6 and 5/6, counter-case Case 3); T3 rules shape form, not use (5/6, counter-case Case 6). **Case 2 = Belgium only** (Albert; earlier "BE+NL" corrected in Table 3.1, codebook §A, `case_attributes_v1.xlsx`). Codebook: H13–H43 merged, 12 inductive codes, §G closed. Ch4 plan approved (`planning/ch4_plan_2026-12-16.md`, ≈6,900 words, 4.1–4.6, Tables 4.1–4.3); `planning/ch4_writing_prompt.md` v2 for the drafting session (Opus 5.5). **Ch3 closing pass applied** (`planning/ch3_closing_plan_2026-12-16.md` v2, approved): 1.5 v1.5, 3.2 v1.6, 3.3 v1.4, 3.4 v1.7, 3.5 v1.5, 3.6 v1.7 — six analysed cases; no supervisor review of coding; re-coding all six, about one week, no changes; member checking 6/6/0; AI client = Claude Code (desktop), Claude Opus 5.5, full AI drafting role disclosed; probes not asked (C1a 3/6, B3a 2/6, Section E 1/6; E3a not applicable); deletion after acceptance. Only open marker in Ch3: 3.5 `[PENDING: translation of quoted passages]` (close when Ch4 quotes are final). **For Ch5 limitations:** six interviews support claims at case level, not claims about how common a pattern is across organisations; Claims × cases verdicts (K9 confirmed; K1, K2, K7, K11 mixed). Next: Ch4 draft review (gate 1), Ch5/Ch6 prompts, Ch2 2.2–2.4 review.

**Dec 16, 2026 (later, orchestration):** PR #26 and PR #27 merged (`main` = d958c09). **Ch4 drafted and reviewed:** v1.1 (sub-agent in the Claude project with the quote list; nine review fixes approved by Albert); 6,345 prose words + about 1,250 in block quotes; 4.1 at 333 words accepted; every quote final. **Ch1/Ch3 pass after Ch4** (`planning/ch1_ch3_post_ch4_prompt.md`, plan `planning/ch1_ch3_post_ch4_plan_2026-12-16.md`): 3.5 marker closed; 3.1 marker closed (seven interviewed, six analysed; variation by incident type only); 1.4 ¶5 depth-case sentence replaced by the could/could-not-see rule; 1.5 "Seven practitioners"; 1.6 ¶2 chapter map. Ch3 has no open markers. **Ch5:** plan v3 approved; 5.1–5.6 + Table 5.1 drafted (implications moved to Ch6, plan v3 §5 = hand-over); review v1.1 (fixes A–G approved: structural practice = who decides visible, how decisions were made hidden; "no new rule came back"; cascade cells all on one passage; stopping not a coded branch); **1.6 point 3 kept unchanged** (stated before the data; 5.5 reports it as partly supported); 4,128 words; 40 page citations spot-checked against the PDFs. 5.2 at 949 words accepted (Albert). Memo 11 in ATLAS.ti corrected to about one week (Albert). **Ch2 2.2–2.4 reviewed Dec 16:** 35/35 quotes on the printed page; fixes approved (2.2 v1.1, 2.3 v1.2, 2.4 v1.1; non-champion study introduced in 2.2, back-references in 2.5 v1.4 and 2.6 v1.6; connector style pass). PR #28 `ch4-ch5-drafts-dec16` and PR #29 `ch2-review-dec16` merged. **Ch6 drafted** (`planning/ch6_writing_prompt.md`, plan `planning/ch6_plan_2026-12-16.md`) and reviewed: v1.1 (fixes A–E approved by Albert: 6.3 practitioner implication aligned with Theme 2; 6.1 and 5.1 v1.2 narrow written rule in five of six cases; 6.4 closing limited to the six cases; 1.6 v1.6 ¶2 implications also for BI practitioners); 1,611 words. **Word count (Dec 16, one method: prose excl. headings, comments, tables, block quotes, bracketed citations, markers):** Ch1 2,135 · Ch2 6,493 · Ch3 4,392 · Ch4 6,345 · Ch5 4,110 · Ch6 1,611 = **25,086** (+ 938 words in Ch4 block quotes; tables 1,271). All six chapters drafted and reviewed. **Open:** abstract, front matter, references list, appendices (protocol, consent form); final format `[FILL: ask Albert]`; quote list out of the Claude project; Google Docs out of date; 17 TODO-verify references (none cited). **Thesis builds (Dec 16, later):** `thesis/word/Governance_Seen_from_Below_Aalto_template.docx` (built on the Aalto Word template: its front matter and styles, FI/SV abstract pages removed, placeholders `[FILL]` for author, programme, supervisor, abstract, preface, AI statement, appendices) and `thesis/latex/` (XeLaTeX project with the template layout, biblatex-apa; README explains compile and regeneration). Fixes: duplicate heading in 1.1 removed; `{vom Brocke}` in `literature/references.bib`. **Figures and tables added** (`planning/figures_plan_2026-12-16.md`, approved by Albert): Figure 2.1 (2.1, new opening paragraph), Figure 2.2 (2.6), Figure 4.1 (4.5, upward route chart), Figure 4.2 (4.6, findings path), Table 5.2 (5.5, lenses); new figures made by `chapters/figures/make_fig4.py` from Ch4 counts only. 2.1 now 1,232 words (ceiling 1,210). 4.6 v1.2: ¶1 "Where a written rule existed, it was narrow (5 of 6 cases)" (approved by Albert; as Figure 4.2, 5.1, 6.1). Dec 17 (Albert): 2.1 kept at 1,232 words (22 over its ceiling, accepted); Table 4.3 column widths set in the source table (theme column wider; no text change). **Appendices filled (Dec 16, requested by Albert):** `chapters/appendices/A_interview_protocol.md` (protocol v1.0, Sections 1–8, questions word for word; design logic, researcher notes, sources, cut items and the organisation name in G2 left out) and `B_consent_form.md` (consent form v1.1, blank, word for word); both builds generate Appendix A and B from these files. Note: form v1.1 says "60–75 minutes" (protocol v1.0: 45–60); kept as sent. Pointers added (approved by Albert): 3.3 v1.5 "(Appendix A)", 3.6 v1.8 "(Appendix B)". **Dec 17:** Albert edits the Word file directly (cover details, abstract, signature line, language and location). Carried over to sources: 3.2 v1.7 / 3.3 v1.6 / 3.5 v1.7 (all interviews in a mix of English and Mandarin; **Case 2 = Belgium and the Netherlands**, superseding "Belgium only"); 5.6 v1.2 (memo framing was Albert's; tool drafted wording). New front-matter sources `chapters/frontmatter/` (details.json, abstract.md (Albert's text), preface.md (still [FILL]), ai_statement.md (draft after Aalto example; access periods [FILL], three [CHECK]s)); both builds read them. **Rule from now on:** edit the Markdown sources, not the Word file; the Word file is regenerated from them. Codebook §A and `case_attributes_v1.xlsx` still say Case 2 Belgium only and the old language split (Albert to update on OneDrive). Ch6 PR merged. Not committed yet: the 1.1 and bib fixes, the figure edits (2.1, 2.6, 4.5, 4.6, 5.5, READMEs, `chapters/figures/`), `thesis/`, `chapters/appendices/`, `planning/figures_plan_2026-12-16.md` and this update.

**Git:** `main` = e95c689 (PR #30 `ch6-draft-dec16` merged Dec 16; before it PR #26–#29). Earlier: ff0a7fe (PR #22, `handoff-nov18`).

---

## Where the project actually is

| Stream | State |
|---|---|
| Literature — governance corpus | **36 compiled governance notes, 35 usable** (Mitchell excluded; +B9 from S5). Plus **12 non-governance context/anchor notes** outside the §11 denominator (S6 added seven): E5, E6 (Ch.1 BI context) and Cluster G, G1–G10 (Ch.2 theory anchors; G4–G10 are the sensemaking lens, §2.6). Before S5: Clusters A 11, B 8 → **9 with B9**, C 7, D 7, E 4 → **6 with E5/E6**, **new G 3** — up from A6/B6/C3/D5/E1 after the Sep 11 S3 gap-fill (15 new sources, 14 kept, 1 excluded). Filenames retrofitted from `<letter>_<author><year>_<slug>.md` to cluster-numbered `<ID>_<author><year>_<slug>.md` (e.g. `A1_batool2024...`) — old-named files still present in `literature/notes/`, pending Albert's manual `git rm` |
| Literature — methodology corpus | **14 compiled notes**, renamed from `Interview_I<n>_<slug>.md` to `I<n>_<slug>.md` (Sep 11), ten-section format, §12 not yet run |
| `references.bib` | **84 entries** after S6 (`grep -c '^@'` gave 77 before S6, so the 64 in the S5 text below predates the S4 and interview-design additions; S6 added 7); the six S5 entries are now PDF-verified and no longer `TODO-verify` (G3's DOI is from the publisher page, tagged `doi-not-in-pdf`). **17 still `TODO-verify` and formally uncitable**, 13 of them the interview-design cluster |
| §11 working-tier harvest | **DONE (Sep 4)** — see the finding below |
| §12 protocol-craft harvest | **Specified, not run** — `planning/section12_protocol_craft_prompt.md` |
| Interview design | **Nov 18: fieldwork done, 7 interviews / 7 organisations / one participant each; strata dropped (see the Nov 18 section).** Protocol **v1.0** (Oct 14, after the pilot; 45–60 min; A4, C3, D1, D4, E4, E5 cut; documents in an optional separate call; wording card v1.3 adds E3a); v0.98 superseded; sample 14 participants / 9 orgs / **5 countries** (corrected Oct 1; was "6 jurisdictions") |
| Ethics | **Done Oct 6:** no ethical review or prior approval needed (`ethics_determination_note.md` §5, template location filled Oct 9). Consent form v1.1 on the supervisor's template, sent with `consent_email_v1.1.md`; old consent pack superseded |
| Chapter drafting | **Ch1 (Oct 1):** all six sections drafted v1 (1,977 excl. citations / 2,000), outline + supervisor sheet `planning/ch1_outline_draft_2026-10-01.md` approved; 1 PENDING marker. **Ch2:** 2.1 v1.1 (1,085), 2.6 v1.3 (669) drafted; 2.5 v1.1 (1,211 excl. citations), reviewed by Albert; 2.2–2.4 after the Shopee interviews. **Ch3:** 3.1, 3.2, 3.4–3.7 drafted and reviewed (~2,607 + Table 3.1); 3.3 after the pilot. See `chapters/ch1/README.md`, `chapters/ch2/README.md`, `chapters/ch3/README.md` |

---

## 🔑 The §11 finding (Sep 4) — the most important result so far

One query was appended to all 20 usable governance notes, asking what each source says about how governance is *experienced* by the people doing analytical work. Verdicts, read off each §11's own opening line:

| Verdict | n | Sources |
|---|---|---|
| Substantive | 4 | Joshi, Lee, Ackerman, **Nahar** — the only one observing practice directly |
| Partial | 2 | Madanchian, Papagiannidis — reviews that *name* the gap without studying it |
| Documented absence | **14** | All of Cluster A, four of six in B, all of C, and Khandan (E) |

> **14 of 20 governance sources contain no account of how anyone below management experiences governance.**

This resolves the framing question that was open for three sessions. The engagement gap is **named but barely studied** — Papagiannidis states that responsible-AI adherence is "generally deprioritized or considered an ancillary task"; Batool's own SLR flags the working tier as understudied; Nahar observed it and nobody else did. It is a genuine hole, not a live literature this thesis would be joining.

⚠ **Denominator discipline.** That statistic holds only because those 20 were selected as the *governance* literature. **§11 must never be run on the `Interview_I*` cluster** — method-craft papers would return false nulls, empirical practitioner studies guaranteed positives. Methodology sources run §12 instead (template variant v2.4-M).

⚠ The classification above was read off verdict lines by the Opus session, not taken from the harvest agent's own summary table. Cross-check if that table is still available.

---

## Word budget decision (Oct 2, 2026, Albert)

Chapters 2 and 3 may run over their budgets (after the sensemaking edits: 2.1 1,176 · 2.5 1,430 · 2.6 1,005 · 3.4 792). No trimming now; the 25,000 total is rebalanced when Chapters 4–6 are planned.

## S6 add-reference pass (Oct 2, 2026) — sensemaking sources

- **Why:** Albert adopted sensemaking as a **second lens** (Ch.2 §2.6) on the supervisor's suggestion, Oct 2, 2026. Sources: the supervisor's suggestion plus Balasooriya & Sedera (2026)'s reference list.
- **Done:** seven PDFs → NotebookLM (one notebook each), Step 0 ID table approved by Albert, v2.4-T for all (Query 2 = §7–§10 + §13 THESIS ANCHOR; **no §11, no §12**). Notes `G4`–`G10` compiled; raw answers plus a "Verification against the PDF" section in `literature/_raw/G4.md … G10.md`; seven bib entries; `search_log.md` §S6; `reference_list.md` regenerated (Cluster G 10 entries).
- **Counts:** Cluster G **3 → 10**. Governance corpus **unchanged at 36**. **§11 tally unchanged at 28–29 of 36 (78–81%)**; G4–G10 are outside the denominator.
- **Sources:** G4 Weick, Sutcliffe & Obstfeld 2005; G5 Maitlis & Christianson 2014; G6 Gioia & Chittipeddi 1991; G7 Balogun & Johnson 2005 (**OCR only, no text layer**); G8 Balasooriya & Sedera 2026; G9 Balogun & Johnson 2004; G10 Rouleau 2005. G7 and G9 are the same case (not independent). G6 and G9 print no DOI; G10's DOI is a watermark only; Crossref was not reachable.
- **NotebookLM errors found (never quote its answers unchecked):** wrong page numbers throughout; "eight properties" for Weick et al. (paper has seven headed properties); G7's span (12 months, actually about 16); the G5 typology is Maitlis 2005's; a "hold-out informant" in G6 not in the PDF. G8's "Weick and Weick (1995)" is a paper error and is not reproduced; Weick (1995) the book was not added.
- **Do not attribute this thesis's own terms** (working rule, carriers/recipients, receiving end) to these authors. They write "change recipients", "sensegiving", "schemata".
- **Albert's own notebook questions:** none were recorded in any of the seven notebooks at compile time (chat histories empty). Add them to §"Albert's Questions" in each note if you have them.
- **Open:** G7, G8 and G10 first-page titles were read; Orchestration review Oct 2: all quotes re-checked against the PDFs; G8 issue 6 confirmed in the PDF download stamp; G6 and G9 DOIs added from Crossref. Chapters not edited. Nothing committed or pushed.

## S5 add-reference pass (Sep 29, 2026) — results

**§11 tally, two figures, not merged.**
- **Before B9:** documented absence in **23 of 35** governance notes. Derived from the Sep 4 harvest (14 of 20) plus the 15 S3 notes' §11 verdict lines (nine documented absence: A8, A10, A11, A12, B8, C9, E2, E3, E4; three substantive or partial with data: A9, C10, D7; C7 partial; D6 substantive-secondary; C8 normative with no field data). Sensitivity: **22–24 of 35** depending on how A12, B8 and C8 are read. ⚠ Read off the verdict lines by this session, not re-verified against the full §11 texts; consistent with the "22–24 of 35" range in `planning/s5_addref_prompt.md`.
- **After B9:** **23 of 36** (range 22–24 of 36). **Superseded Oct 1, 2026 → 24 of 36, range 23–25 (64–69%)** after D6 recoded to documented absence against the PDF (see "D6 recode" below). B9 is counted as a **positive** (working-tier data via the survey and executive testimony), with sub-question (d), practitioner channels to influence policy, a documented absence. **Confirmed positive by Albert (Sep 30, 2026).** Chapter 2 §2.6 used 22–24 of 36 (61–67%) until Oct 1; **now 23–25 of 36 (64–69%)** (2.6 v1.2).
- E5, E6, G1, G2, G3 are **not in either figure** (v2.4-T, no §11).

**B9 scoop-or-position verdict: POSITION, not scoop.** B9 is the first source in the corpus with primary empirical data on unauthorised AI use, so claim K5's "no source observes shadow use directly" now holds only within the other 35 notes. It observes bypass through executive testimony and awareness items at population level. It has no BI unit of analysis (respondent roles "ranging from analysts to senior managers", no role or sector split), no critical incidents, no separation of use *before* a rule existed from use *around* an existing rule (K11 vs K5), and no measure of upward feedback. Its own limitations state that the findings "may underrepresent challenges faced by mid-level managers or employees". Cite B9's interview count as eight and flag the abstract's "10" (internal inconsistency). Do not cite the "official tools as misaligned" sentence as a Silic finding; it is Walters (2021).

**Verification findings that change how the notes may be used** (details in each `_raw/<ID>.md`):
- NotebookLM errors were found in all six, including a fabricated attribution (B9), wrong proposition number and count (G3), a spliced quote (G2), policy framing not in the paper (E6), and altered quotes (G1). **Never quote a NotebookLM answer without checking the PDF page.**
- E6 and E5 contain no policy or rules content; G2 states no limitations of its own review; G1 states none; G3 has no printed DOI.

**Corpus counts after S5.** Governance corpus 35 → **36** notes (B9). Cluster B 9 entries / 8 notes; Cluster E 6 notes (E1–E4 governance, E5–E6 context); **Cluster G = 3** (new). Bib 64 entries, TODO-verify 17.

**Claims map.** `planning/ch2_claims_map_2026-09-29.md` not edited. K5's line "No source in the corpus observes shadow use directly" needs a B9 exception before Chapter 2 is drafted.

---

## §2.5 source pre-check (Oct 1, 2026) — results

Orchestration session, pdftotext on the staged PDFs, while writing the §2.5 brief. Pages are printed pages. Leads for the writing session, not a sign-off per quote.

- **C10 Asatiani — PDF-checked for its 2.5 use.** The feedback loop is observed but at **system level**: user and data-scientist feedback adjusts the AI application at set review intervals (p. 275); caseworkers tune thresholds (p. 273); dialogue with caseworkers "the difficult part" (p. 274). Printed page = PDF page + 258 (the note's pages are article-relative). Not a channel to change usage rules. The note's "no workarounds" is not a located quote. The open item "C10 not PDF-verified" is closed for 2.5; the §11 verdict text itself was not re-read.
- **D6 Lu 2024 — RESOLVED Oct 1 (Albert approved).** Full PDF check (`planning/d6_pdf_check_2026-10-01.md`: text layer all 35 pp. + OCR of all figures): no champion, conduit, escalation, "Continuous AI Ethics/Governance Checks" pattern or "Product Management Patterns" section; the note's §3–5, §7–9, §11 came from a NotebookLM Query 2 that invented the paper's structure (Query 1 was accurate). **§11 recoded substantive-secondary → documented absence** (prescriptive only; the only feedback flows down, committee → project team, p. 173:10). **Tally 22–24 → 23–25 of 36 (64–69%)**; 2.6 ¶2 updated (v1.2). Range composition aligned to 2.6/3.7: the two conceptual audit papers **C7 and C8** (the older "A12, B8, C8" wording above is superseded). D6 removed from K8/K9 in the claims map; kept for 2.1 (verified) and, in 2.4, only as a case-by-case approval body (p. 173:10). Note rewritten from the PDF. **Pattern:** D7 and D6 (both S3, Sep 11) had invented Query-2 content → §11 spot-check of the other S3 notes briefed in `planning/s3_section11_spotcheck_prompt.md`.
- **G2 Morrison:** "lateral voice" does not occur in the PDF; Morrison restricts voice to upward (p. 80). The protocol (§E3a) and codebook attribute "lateral voice" to G2; keep the code, but do not cite Morrison for the term.
- **Note page errors:** B1 Taeihagh "iteratively responding" p. 7 and "red teaming…" p. 8 (note: p. 6); B5 Weinberg feedback loops pp. 9, 12 (note: p. 8); B8 Janssen "governance should also evolve" p. 44 (note: p. 43). D5 Ackerman's 9% is only in Fig. 7 (text: "least selected", p. 14). B4 "slow, rigid, or absent" not found in the PDF.

---

## §11 tally — FINAL under rule R1 (Oct 1, 2026, Albert approved)

**28–29 of 36 governance sources (78–81%)** contain no account of how staff below the rule-setting level receive AI governance.
- Not-absence (7): A9, B6, B9, C10, D4, D5, D7.
- Range: A12 (information governance, executive-reported).
- Every verdict was PDF-checked: S3 notes line by line; Sep 4 batch by method-signal scan, with the six not-absences read in full.
- Recodes: B4, D1, D2, C7, C8, D6 → absence; C10 → partial.
- Applied to 2.6 ¶2 (v1.3), 3.7 ¶2, READMEs and notes.
- **This supersedes every earlier figure in this file (14/20, 22–24, 23–25).**
- C7 re-checked on the publisher PDF (Oct 1): verdict unchanged.

## S3 §11 spot-check (Oct 1, 2026) — results (decision taken: R1, see above)

Log: `planning/s3_section11_spotcheck_2026-10-01.md`. The 12 remaining S3 notes were checked against their PDFs (C7 by OCR: its PDF is an image-only browser print-out).
- **Proposed recodes:** C7 partial → **documented absence** (its one practitioner finding is cited from Vakkuri et al. 2019); C8 → **documented absence** (normative framework, hypothetical worked example); C10 substantive → **partial** (no tally effect). **A12 contested**: executive-reported user data, but on *information* governance (2013), not AI. The other 8 absences are confirmed.
- **Consequence:** the 2.6/3.7 explanation of the range ("two conceptual audit papers", C7/C8) no longer holds. Recount: **25–26 of 36 (69–72%)** under the verdicts as they now stand.
- **Rule decision needed:**
  - **R1** — not-absence only with *data* on staff reception of AI governance (applied to A9, D6, C7, C8). Recommended. Needs a **phase 2** PDF check of the Sep 4 not-absences B4, B6, D4, D5, D1, D2; B4, D1 and D2 are likely absences under R1, giving ~28–29 of 36.
  - **R2** — "names the gap" counts as partial (the Sep 4 practice). Under R2, A8 and A10 become partial, giving ~23–24 of 36.
- **2.6 ¶2 and 3.7 ¶2 are not changed** until the rule is decided (and phase 2 is run under R1).
- **Also found:** claims map K6 should drop C8 (an over-reading); E2 has two quotes not in the PDF (the "research agenda" gap statement does not exist); 8 S3 notes had header bib keys that are not in `references.bib` (fixed Oct 1).

## Note fixes (Oct 1, 2026) — applied

- **PDF page-check blocks** added to 14 notes: A8, A10, A12, B1, B4, B5, B8, C7, C8, C10, D1, D5, E2, G2. Each block gives the printed-page offset, the corrected pages, quotes not in the PDF, and the proposed §11 verdict where one changes.
- **Bib-key headers corrected** in A8, A9, A10, A12, C9, D7, E3, E4, so that every note's key matches `references.bib`.
- **`literature/search_log.md` S1:** databases and strings partially reconstructed from Research Plan §2.4. These are the planned sources, not a record of S1; ⚠ Albert to confirm before 3.7's `[FILL]` is replaced.

---

## Established findings for the synthesis memos

1. **BI gap — 21/21** on the literal terms, but state it precisely: *the literature increasingly gestures at analytics contexts but no study takes the BI workflow as its unit of analysis.* Absence of the term is the evidence; absence of the unit of analysis is the gap. Papagiannidis cites analytics literature; Khandan is built on predictive analytics. Do not overclaim "nobody mentions analytics."
2. **Working-tier absence — 14/20.** See above.
3. **Tier convergence, four independent sources:** Batool 5-level (A1 §4.2 p.14), Joshi strategic/tactical/operational (B4 p.2), Lee L1/L2/L3 (B6 §4.1 pp.7–8), NTT DATA via Ismail (A3 §4.3 p.129). None observes the bottom of the hierarchy empirically.
4. **Lifecycle convergence:** Batool "When", Joshi 6-stage, Weinberg 4-phase, Xue & Pang 4-stage. The three interview phases compress this — grounded, not invented.
5. **Engagement gap — fourth convergence:** `responsibleaigovreview` p.1; `stickystories2025` §2.1 p.4; `agenticaiperceptions2025` §3.8 p.13; `ethicaltheoriesgovmodels2025` §1 p.2.
6. **Almost no organizational-level empirical work.** Only Lee (8 projects, 2 interview rounds; 28 companies) and Nahar (single-org field study) did fieldwork. Papagiannidis self-states "lack of empirical testing" (p.15) — a top-journal invitation addressed to a study like this.
7. **Exploitable tension:** Cluster A proposes static comprehensive architectures; B and D push adaptive/emergent. Luna self-states "static snapshot"; Weinberg self-states longitudinal studies needed.
8. **Instrument assets:** Lee's 245-question bank; Ismail's five-topic architecture; Luna's three-cycle coding method and Covered/Partial/Not rubric; Nahar's six-indicator reflection scheme and two-month follow-up items; Papagiannidis's Table 5 research questions; **Mökander & Floridi's full Appendix 1 protocol, verbatim with page locations, in `Interview_I9`**.
9. **Load-bearing risks:** Priyanshu (CMU course paper), Ozman (low-tier, no self-limitations), C1 and C3 (grey-tagged). Supplementary use only.

---

## Design decisions in force

**Theory spine:** Papagiannidis, Mikalef & Conboy (JSIS 2025) — structural / procedural / relational practices + Antecedents–Practices–Effects, after Tallon, Ramirez & Short (2013, *JMIS*). Chosen because it is processual (fits *evolution*), sits in an IS lineage, and **relational practices are what the working tier can actually observe**. Luna's H-GenAIGF retained as coding instrument and jurisdictional comparator.

**Reframed to the working tier.** No participant authored a GenAI policy, so the study is an account of how policy is *encountered, interpreted and adapted* by people producing analytical outputs, and whether that adaptation feeds back upward. Phase 3's upward-feedback items become the central test. Interview Phase 1 renamed **Policy Encounter & Interpretation**.

**Sampling — superseded Nov 18, 2026: strata dropped; 7 single-participant cases (see the Nov 18 section). Original text kept for the record:** **Sampling — embedded multiple-case**, two strata never pooled. Depth: Shopee TW (n=4, three levels, zh-TW, likeliest document source, highest confidentiality risk) and Smartly FI (n=3). Breadth: Toyota TW, Delivery Hero TW, JPMorgan US, Twipe BE, Roku US, Amazon JP, Nordea FI. Evidence tiers: 1–2 document-anchored cases used to *assess recall quality* in the interview-only cases.

**BI-forcing:** critical-incident anchor, bounded three-type menu, each process-traced with the same four questions. Warranted by Nahar's revealed-preference method (§6.1.5, p.18); the risk it avoids is named by Ackerman (§2.3, p.4).

**Language:** English master, interpreted live, except core items fixed bilingually in `wording_card_bilingual.md`. Albert translates himself; verification is pilot-based, not independent back-translation. Pilot with #5 or #6 (Chinese-speaking breadth participant) so no depth informant is spent.

**Coding:** hybrid. Papagiannidis spine; three phases and Luna's constituents secondary; inductive for everything BI-specific. **No a priori code may be the answer to the RQ.** Nahar's engagement profiles are a discussion-stage comparison only — adopting them wholesale reduces the contribution to "it also applies in Taiwan and Finland."

**Confidentiality:** the risk is *inside* Shopee. Report Depth A by tier without persistent pseudonyms. **Recruitment template A (individual) for all 14** — several participants are under NDA; do not approach employers unprompted.

**Lit chapter structure — ADOPTED Sep 29, 2026 (Albert):** loop structure, a Plan 1 funnel ordered by the findings sequence — 2.1 how rules are assumed to arrive · 2.2 practice first / unclear rules · 2.3 asking or acting (bypass explanations) · 2.4 rulings and intermediaries · 2.5 does anything go up · 2.6 lens and gap; ~5,400 words. Plan 3 (cluster-mirroring) rejected: the claims Chapter 5 needs each span 2–4 clusters. BI-work context moved to Chapter 1. Spec: `planning/ch2_outline_draft_2026-09-29.md` (v2); claims: `planning/ch2_claims_map_2026-09-29.md`.

---

## Outstanding, in order

1. ~~**Ethics determination**~~ **DONE Oct 6, 2026** — supervisor: no review or approval needed; consent form v1.1 on his template replaces the information sheet, consent form and privacy notice. See "Supervisor meeting, Oct 6" below and `research-design/ethics_determination_note.md` §5.
2. **§12 protocol-craft pass + bib backfill + doc migration** — one Sonnet session, `planning/section12_protocol_craft_prompt.md` Parts A, B and C.
3. **Structure and interview-framework discussion** (Opus) — now unblocked by the §11 finding.
4. **~~S3 gap-fill~~ DONE (Sep 11)** — 15 frequency-ranked targets in `literature/search_log.md`; 14 kept (Rakova et al. 2021 included — closest published study to the reframed design), `algobiasbianalytics2025` excluded. Cluster loading landed as planned: +4 into C, +3 into E.
5. ~~**S4 methods foundation**~~ **DONE Sep 30, 2026** — new **Cluster M** (11 notes, all PDF-checked): M1 Braun & Clarke 2006, M2 Braun & Clarke 2021, M3 Fereday & Muir-Cochrane 2006, M4 Gremler 2004 (replaces Flanagan, cited only "as cited in Gremler"), M5 Butterfield et al. 2005, M6 Baxter & Jack 2008 (replaces Yin), M7 Nowell et al. 2017, M8 Malterud et al. 2016, M9 Temple & Young 2004, M10 Corbin Dwyer & Buckle 2009, M11 Eisenhardt & Graebner 2007. **Analysis label decided: codebook thematic analysis, not reflexive TA** (M2 note, decision block). Interview-design group I1–I14 also verified Sep 30 (metadata only; content still NotebookLM-compiled). Chapter 3 methods foundation: in place.
6. **Title-line spot-check** across all 35 notes against PDFs — triggered by the Mitchell metadata failure (amendment A2).
7. **S1 reconstruction** — databases and query strings from the research plan §2.4.
8. Synthesis memos A–E → `literature/cluster-memos/` (still empty).
9. ~~Protocol pilot in Mandarin → v1.0~~ **DONE Oct 14** (pilot only, not data; see "Pilot and protocol v1.0" below). Cluster F when PDFs arrive.
10. **Rolling-coding discipline** — familiarization memo within 48h of each interview, one log line per interview in `analysis/`. Named the #1 schedule risk in the Sep 1 verification and still unimplemented.

## Supervisor meeting, Oct 6, 2026 — decisions

- **Ethics:** no ethical review or prior approval needed; interviews may start once each participant consents. Record: `research-design/ethics_determination_note.md` §5.
- **Consent:** supervisor's template, one merged form → `research-design/Consent_form_interview_v1.1.docx` (v1.0 superseded same day) (signature or email reply; six optional permissions). `participant_information_sheet.md`, `consent_form.md`, `privacy_notice.md` marked SUPERSEDED.
- **AI rule changed (Albert):** third-party AI tools may process recordings and transcripts (transcription, draft translation, analysis support), identifying details removed where possible, every output checked, uses logged. Replaces "no AI on interview content". **Resolved:** Yong approved AI on **de-identified data only**; recordings stay in Teams (form v1.1).
- **Thesis must include a short research ethics and integrity section** → 3.6 retitled and rewritten (v1.3), citing TENK (2023) as `tenk2023ri` (M12). 3.5 gains one sentence on AI draft translation.
- **Sample:** fewer than 14 is acceptable (3.2 v1.2). **Depth A** may be partial; threshold extended to three or fewer participants before any Depth A interview (3.4 v1.3).
- **"Logic gaps":** Yong judged the current reference structure sufficient for a master's thesis. Strengthening it is optional and weighed against time; no gap to fix now.
- Also from Yong's instructions: default grade target is 3, so tell him at the start if aiming for 5; re-email if no reply within two working days; cite page numbers for original text.

## Pilot and protocol v1.0 (Oct 9–14, 2026)

- **TENK (M12) verified Oct 9:** PDF in Group M; printed p. 9 (PDF p. 10) supports the 3.6 paraphrase; colophon matches the bib. M12 ✅; `[CHECK]` removed from 3.6 (prose unchanged).
- **Fieldwork kit (Oct 9):** `research-design/consent_email_v1.1.md` (EN / 繁中; consent by reply with the six Yes/No answers), `participant_preparation_note.md` (one concrete situation; does not ask for dates), `pilot_runbook.md`, `analysis/templates/ai_use_log_template.md`. `recruitment_email.md` has a banner: its attachment lines and "I'd check anything I quote with you first" do not match form v1.1.
- **Google Docs (not in the repo):** pilot recording sheet with a bilingual interview script tab (`1_E0uYYHJFvls7iMPQ48Wa6ExH3U0rzUldkxUUGTDGcA`; blank template, filled copies on OneDrive only); interview design document for the supervisor (`10Td0AGzztzLABq5Xd6tJF_H93Vxfv3pQ097byz5Gxr0`; questions mapped to theory and references, Section 7 = v1.0 changes). Three mappings still `[CHECK: page]`: Lee et al. (C2), Ismail & Ahmad (D2), Taeihagh (E2).
- **Citation fix:** the Ackerman quote ("responses reflecting organizational policies rather than individual views") is on printed p. 5, not p. 4; Nahar et al. §6.1.5 confirmed on p. 18.
- **Supervisor reply (Oct 12):** design looks good; many questions, likely overtime; announce the document option in advance; asked what the Depth A change threshold means (explained in the design doc §1: a rule within Depth A, not a comparison between organisations); seminar presentation may be booked.
- **Pilot (Albert):** questions clear; over 60 min, mostly Section B. **Pilot only, not data.**
- **Protocol v1.0 (Oct 14):** Opening 3 · A 3 · B 18 · C 7 · D 7 · E 7 · G 3 (≈48 min + buffer). Cut A4, C3, D1, D4, E4, E5; one incident by default; tier branches only if time allows; E1–E2 only for participants who were there before the rules; G2 depth cases only; Section F a separate optional call (~10 min, consent item 3). Section B and the fixed items unchanged. 3.3 is planned from v1.0 and must say the pilot used v0.98.
- **Git:** PRs #16 (`interview-v1.0-pilot`) and #17 (`readme-update-oct14`) merged into `main` (e986e1a).

## Open questions for Albert

- Amazon (#13, Business Operations) — confirm against the inclusion criterion and assign a tier.
- Optional: five Ackerman Likert items pre-interview would give one comparable structured datum across all 14 for a case table. Cheap — but does it prime the incident narrative?
- Cluster F contents.
- ~~`algobiasbianalytics2025` (E1) is tagged as the closest topical match to the thesis and is unverifiable ResearchGate content — verify or exclude; do not leave in limbo.~~ **RESOLVED (Sep 11, 2026): excluded**, same grounds as A2/B2/Mitchell. It no longer holds an E-slot — `E1` now = Khandan (2025), `E2`–`E4` = the three new S3 Cluster-E sources (Abraham 2019, Janssen 2020, Zhang 2022).

## Standing constraints

Full draft end-Nov; **hard deadline Dec 15**. **Word budget revised Sep 30, 2026 (Albert): target 25,000 words** (≈62 body pages at ~400 words/page, TNR 12, 1.5 spacing, + ~7 pages references ≈ 70; Aalto general guideline 60–100 pages — confirm with supervisor whether references/appendices count). Split: intro 8% (2,000) · lit review 25% (6,250) · method 12% (3,000) · findings 32% (8,000) · discussion 17% (4,250) · conclusion 6% (1,500). **Oct 1:** Chapter 3 allowed to run to ~3,350 (Albert); the ~350 over is taken from findings and discussion. *(Restored Oct 1: this revision had been lost when the file was overwritten from an older copy during the S4 pass. **Lost again and restored a second time Oct 1 (orchestration session, §2.5 brief):** the repo copy on disk still had the 18–24k line although the Claude-project mirror had the restore. Before editing this file, check this paragraph is present.)* Markdown + pandoc `[@key]` now, LaTeX in Nov. Interviews Oct 5–19 (done by Nov 18: 7 interviews).

**Model assignment:** Fable = orchestration/QA; Opus = synthesis, drafting, method, review; Sonnet = search, citation-check, mechanical loops; Haiku = filing; NotebookLM = reading. Escalate one tier after two failed QA passes.

**Per-reference truth lives ONLY in `references.bib`** (amendment A4). This file summarises; it never holds per-reference status. `literature/reference_list.md` is a generated audit view.

## Infrastructure

- **NotebookLM:** stale auth → `nlm login`; missing `nlm` → `pip install --upgrade notebooklm-mcp-cli`. MCP queries do **not** persist to the UI chat history — accepted for §11/§12 only, with repo-side provenance blocks as the mitigation. v1 combined notebook `f05b434b-adac-4c5d-b352-a584435095f3` — keep or delete, Albert's call.
- **Repo (system of record):** `D:\Master\Org-Policy-Dev-for-Gen-AI-Integration-in-BI-Workflows`. Albert pushes manually; cloud git push is proxy-blocked, don't retry.
- **Source PDFs:** `D:\Master\Thesis\Thesis Content`. New references: PDF here first, then the pipeline — never NotebookLM-only.
