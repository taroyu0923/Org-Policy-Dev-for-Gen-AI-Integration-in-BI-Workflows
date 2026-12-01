# Codebook v0 — "decode sheet"

**Version:** 0 (Sep 29, 2026, before the pilot) | **Status:** starting frame; expected to change after the pilot and the Shopee interviews
**Lives in:** repo (`analysis/templates/codebook_v0.md`) — definitions only. **Examples are anonymised paraphrases only** (no names, organisations, teams, products, dates or verbatim quotes), so this file may be worked on with AI tools. (Oct 6, 2026: AI tools may now also process de-identified interview material — see `analysis/README.md`.)
**Sources:** protocol v0.98 §10; `planning/ch2_claims_map_2026-09-29.md`.

> ⚠ **Rule (protocol §10): no a priori code may be the answer to the RQ.** The spine and seed codes organise the data; the findings come from the inductive codes and from where the data departs from the spine and the loop.

> ✅ **Label decided (Sep 30, 2026): codebook thematic analysis** (Braun & Clarke 2021, `braun2021onesize` — see the decision block in `literature/notes/M2_braun2021_one_size_fits_all.md`). Consequences: never say themes "emerged"; treat themes as analytic outputs, not the a priori codes; describe re-coding and the supervisor check as consistency checks, **not** reliability measures.

---

## A. Case attributes (one value per participant)

| Attribute | Values | From |
|---|---|---|
| Case | Case 1–7 (one participant each; numbered independently of participant numbers) | Table 3.1 (Nov 18) |
| Tier | operational · tactical · senior tactical | sampling frame |
| Sector | IT services · software · networking and telecommunications · logistics · supply chain · e-commerce platform | Table 3.1 (Dec 1) |
| Location | BE · BE+NL · FI · TW · TW+SG | Table 3.1 (Dec 1) |
| Size (staff) | under 100 · 100–500 · over 500 | Table 3.1 (Nov 18) |
| Language variety | Taiwanese Mandarin · Mandarin (mainland China) | Table 3.1 (Dec 1) |
| Interview language mix | Mandarin · Mandarin and English | Table 3.1 (Dec 1) |
| Tenure relative to rules | arrived before rules · arrived after rules | A3, C1 |
| Document-anchored | yes · no | Section F |

## B. Incident attributes (one set per incident)

| Attribute | Values | From |
|---|---|---|
| Incident type | (i) refused / restricted · (ii) output not usable as it was · (iii) use approved | Section B menu |
| Dating confidence (each date) | high · approximate · cannot say | confidence probes |
| Pre-rule practice | used before rules: stopped · changed · kept doing · n/a (first rules only; before a rule update → PH_ADA + §G, C2) | C1a |
| Source of working rule | document · ruling · colleague · announcement (informal written notice from a function, C1) · tool block (real block or control only, C3) · own judgement | B2, D2a |
| Answer shape | rule-shaped (categories, definitions) · case-shaped (examples, "last time…") · mixed | D2a |
| Branch at the fork | ask · act now · lateral (peers only) | B1–B4 |
| One-off → standing rule | ask again · already know | B3a |
| Route upward known | yes · no · unsure — corroborated by another informant in the same org? | E3 |
| Distance travelled | none · peer · manager · specialist function (BI, data, IT, security, legal, compliance, regional or central team) · rule owner — actual route in an incident only (C7) | B4, escalation probe |
| What came back | yes/no · explanation · rule · nothing · n/a — only when distance is manager or higher (C4) | escalation probe |
| Reason nothing went up | no route known · wouldn't change anything (efficacy) · felt risky (safety) · no time · not needed · other | E3a (G2 Morrison) |

## C. Spine — governance practices (a priori)

Working definitions adapted from D1 Papagiannidis et al. (2025) pp.10–13, A12 Tallon et al. (2013) Table 6 and E2 Abraham et al. (2019) §4.1. **Check wording against D1 before quoting in Chapter 3.**

| Code | Working definition (as the practitioner encounters it) | Include | Exclude |
|---|---|---|---|
| **STR — structural** | Who holds decision rights over GenAI use: roles, committees, owners, approval points | "Regional decides", named approvers, a governance team | How the decision was made (→ PRO) |
| **PRO — procedural** | Written or built-in ways the rules operate: policies, approval processes, approved-tool lists, blocks, data restrictions, review before publishing | Policy documents, blocked sites, request forms | Informal "we just know" (→ REL). C6: PRO = a required or written step exists; code both only if both are present |
| **REL — relational** | How rules move between people: communication, training, asking colleagues, escalation, informal norms, who you ask when unsure | Peer advice, local BI screening, training sessions, shared norms | The formal existence of a process (→ PRO). C6: REL = the rule travels through talk, announcements, asking or norms |

## D. Secondary seed codes (a priori, optional dimension)

| Dimension | Codes | Source |
|---|---|---|
| Phase | ENC encounter & interpretation · IMP implementation & change · ADA adaptation | protocol three phases |
| ~~Governed object~~ | ~~DATA · MODEL · CONTENT generation · ETHICS~~ — **removed Dec 1, 2026** (see §H) | ~~B3 Luna et al. (2024) pp.4–5~~ |

## E. Sensitising lens — not codes

Used to order analysis and memo-writing, not to label segments. Report where the data breaks it.

```
unclear case → FORK (ask / act now / lateral) → ruling or own judgement → working rule → up or not
```

**Sensemaking (second lens, added Oct 2, 2026; Chapter 2.6, Chapter 3.4):** a sensitising concept, as in Balasooriya & Sedera (2026, p. 7923). It guides the memos (cue, plausible reading, who it was talked over with, sensegiving; familiarisation memo §3a and §4) and **adds no codes or themes**. Sources: G4–G10.

Claims to hold the data against (from the claims map): K1 tier cascade · K2 formal channels · K5 bypass from over-control · K7 feedback loops · K9 intermediaries · K11 governance first · P2 bypass as continued habit.

## F. Inductive codes — add as they emerge

| Code | Definition | Include / exclude | First seen (P__) | Anonymised paraphrase example | Added (date) |
|---|---|---|---|---|---|
| | | | | | |

## G. Candidates (not yet codes)

| Candidate | Why it might matter | Seen in | Decide by |
|---|---|---|---|
| | | | |

## H. Change log

| Date | Change | Reason |
|---|---|---|
| 2026-09-29 | v0 created | Before pilot |
| 2026-10-02 | §E: sensemaking named as a sensitising lens; no codes added | S6 sources; supervisor's suggestion (Oct 2); matches Chapter 3.4 |
| 2026-11-18 | §A: Case → Case 1–7; Sector and Location values from Table 3.1; Size added (all participants operational) | Strata dropped after fieldwork (supervisor); Ch3 3.2 v1.3 |
| 2026-11-30 | ATLAS.ti 26 import file `analysis/templates/atlas_codebook_import_v1.xlsx`: §C, §D and seven §B items as 39 prefixed codes (STR_, PRO_, REL_, PH_, OBJ_, INC_, SQ2_) in 5 code groups + empty INDUCTIVE group; other §B items stay attributes (`case_attributes_v1.xlsx`); no definition changed | Set-up kit (`analysis/templates/atlas_setup_checklist.md`) |
| 2026-12-02 | Codebook review after Case 1 (C1–C7, approved by Albert): C1 new code INC_SOURCE_announcement; C2 INC_PRERULE first rules only; C3 tool-block real blocks only; C4 SQ2_BACK only for distance manager or higher; C5 no INC_/SQ2_ codes on second-hand incidents (comment 'second-hand'); C6 PRO vs REL rule; C7 SQ2_DIST actual route only. Import file 35 codes; comment texts in `atlas_comment_updates_2026-12-02.md` | Case 1 S1b review items (proposal memo, no interview text here) |
| 2026-12-01 | §D governed object (OBJ_DATA, OBJ_MODEL, OBJ_CONTENT, OBJ_ETHICS) removed; §B distance travelled → none · peer · manager · specialist function · rule owner; INC_PRERULE_* in new group MAIN_ENCOUNTER. Import file now 34 codes in 5 groups (+ INDUCTIVE by hand) | Albert, Dec 1: Luna et al.'s constituents describe the AI-system lifecycle (pp. 4–5, PDF-checked), outside the scope in 1.5 and unused in 3.4; the local BI / regional levels came from the dropped depth case |
| 2026-12-01 | §A: Sector "internet infrastructure" → "networking and telecommunications"; Location adds BE+NL; Language → Language variety + Interview language mix | Albert's participant list (Dec 1); Table 3.1 v1.4; `planning/ch3_table31_corrections_plan_2026-12-01.md` |
