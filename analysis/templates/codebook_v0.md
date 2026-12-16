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
| Location | BE · FI · TW · TW+SG | Table 3.1 (Dec 1); Case 2 = BE only (Albert, Dec 16) |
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

| Code | Definition | Include / exclude | First seen (Case) | Anonymised paraphrase example | Added (date) |
|---|---|---|---|---|---|
| IND_AGENT_data-access | What the AI agent may connect to or read: code repositories, ticket and wiki tools, log stores, databases and credentials. BI content that the D2a probe (data the user enters) does not cover | Include: accounts of rules or doubts about agent access to data sources and secrets. Exclude: what the user types or pastes into an AI tool (→ PH_IMP, D2a) | Case 1 | Rules and doubts about what an AI agent may reach (repositories, logs, databases, secrets). Why BI-specific: the rules concern agentic access to data sources more than prompts | 2026-12-09 (checked in Cases 2–7) |
| IND_ENABLE_signal | A technical enablement taught the participant what was allowed: a new connector, a network route or administrator-set permissions. The mirror of INC_SOURCE_tool-block | Include: accounts where a tool or an infrastructure change made a use possible and was read as permission. Exclude: a real block or control (→ INC_SOURCE_tool-block, C3); a written list in the policy (→ PRO) | Case 1 | An enablement (connector, network route, admin permission) read as permission. Departs from the spine: the rule travels through infrastructure, not through a document or a person | 2026-12-09 (checked in Cases 2–7) |
| IND_CERT_driver | An external certification or audit is given as the reason for the rules or as the trigger for a rule change. Links PH_ENC (why rules exist) and PH_ADA (what triggers change) | Include: the certification as the reason for the tool lists; an audit as the reason that a rule or document appeared. Exclude: legal or data-protection reasons without a certification or audit (→ PRO + comment) | Case 1 | Certification or audit as reason or trigger for GenAI rules | 2026-12-09 (checked in Cases 2–7) |
| IND_SELFSERVICE_dashboard | Who may build BI outputs (e.g. dashboards) with GenAI | Only when the passage is about who builds BI outputs; feature access by role in general → PRO (H15) | Case 2 | (see memo 11 §4; examples in ATLAS.ti) | 2026-12-10 to 2026-12-12 |
| IND_RULEUPDATE_practice | A use that began under the first rules, then changed after a later rule | Start unknown → neither code, comment 'start unknown' (H14); not INC_PRERULE (H1, H25) | Case 2 | (see memo 11 §4; examples in ATLAS.ti) | 2026-12-10 to 2026-12-12 |
| IND_GAP_reading | A gap or silence in rules that exist, read as a ban or as permission; the quotation comment gives the direction | Replaces §G IND_GAP_read-as-ban (H13); no rules at all is not a gap (H31, H37) | Case 2 (Case 1 candidate) | (see memo 11 §4; examples in ATLAS.ti) | 2026-12-10 to 2026-12-12 |
| IND_PACE_driver | Pace or productivity drives a request, an adoption, or a decision not to ask | Not on an answer to the B1 deadline probe alone (H22); cost as a reason → IND_COST_resource-limit (H36) | Case 3 | (see memo 11 §4; examples in ATLAS.ti) | 2026-12-10 to 2026-12-12 |
| IND_SCOPE_blast-radius | A limit drawn by how much harm a use could do | With IND_AGENT_data-access when an agent-access limit is drawn by harm (H21); a ban on agents as a whole with a harm reason (H24); mock or partial data because data is sensitive (H42) | Case 3 | (see memo 11 §4; examples in ATLAS.ti) | 2026-12-10 to 2026-12-12 |
| IND_PRECEDENT_peer-use | Another team's use as the basis for one's own use | With INC_SOURCE_colleague in an own incident; one source per incident still applies (H29) | Case 5 | (see memo 11 §4; examples in ATLAS.ti) | 2026-12-10 to 2026-12-12 |
| IND_TRUST_vendor-tool | A bought or IT-managed tool, or a vendor's assurance, read as safe | With IND_GAP_reading when both are read as permission (H30); on a whitelist passage only when the vendor contract or assurance is the reason (H43) | Case 5 | (see memo 11 §4; examples in ATLAS.ti) | 2026-12-10 to 2026-12-12 |
| IND_COST_resource-limit | A cost or resource limit constrains use or is given as a reason | Also PRO when a written or built-in limit exists; a resource request gets no SQ2_/INC_FORK codes (H33, H36) | Case 6 | (see memo 11 §4; examples in ATLAS.ti) | 2026-12-10 to 2026-12-12 |
| IND_VERIFY_human-judgement | Human judgement placed against AI output or advice | With PH_IMP on output-quality passages; no INC_FORK or SQ2_ codes (H26, H41) | Case 7 | (see memo 11 §4; examples in ATLAS.ti) | 2026-12-10 to 2026-12-12 |

## G. Candidates (not yet codes)

| Candidate | Why it might matter | Seen in | Decide by |
| **All four Case 1 candidates became codes by Dec 12** (IND_RULEUPDATE_practice, IND_GAP_reading, IND_SCOPE_blast-radius, IND_PACE_driver); later §G items (G10, G15, G16, G20, G22, G25) closed per H24, H42 and the inductive codes in §F | | | closed |
|---|---|---|---|
| IND_RULEUPDATE_practice | Practice before a rule *update* (C2 keeps INC_PRERULE for first rules only); may show a second before → after sequence | Case 1 | after Cases 2–7 are checked (H1) |
| IND_GAP_read-as-ban | A missing integration or tool read as "not allowed" (C3) | Case 1 | after Cases 2–7 are checked |
| IND_SCOPE_blast-radius | Whether to consult rule-setters depends on the size of the effect (own work vs production) | Case 1 | after Cases 2–7 are checked |
| Work pace as a driver | Pace of work named as a reason to try tools before asking | Case 1 | after Cases 2–7 are checked |

## H. Change log

| Date | Change | Reason |
|---|---|---|
| 2026-09-29 | v0 created | Before pilot |
| 2026-10-02 | §E: sensemaking named as a sensitising lens; no codes added | S6 sources; supervisor's suggestion (Oct 2); matches Chapter 3.4 |
| 2026-11-18 | §A: Case → Case 1–7; Sector and Location values from Table 3.1; Size added (all participants operational) | Strata dropped after fieldwork (supervisor); Ch3 3.2 v1.3 |
| 2026-11-30 | ATLAS.ti 26 import file `analysis/templates/atlas_codebook_import_v1.xlsx`: §C, §D and seven §B items as 39 prefixed codes (STR_, PRO_, REL_, PH_, OBJ_, INC_, SQ2_) in 5 code groups + empty INDUCTIVE group; other §B items stay attributes (`case_attributes_v1.xlsx`); no definition changed | Set-up kit (`analysis/templates/atlas_setup_checklist.md`) |
| 2026-12-16 | H13–H43 merged (subsection at the end of this file); §F: 9 inductive codes added (12 in total), Case 1 codes no longer provisional; §G closed | Analysis package, memo 11 §3–4 (Dec 15) |
| 2026-12-09 | §F: definitions of IND_AGENT_data-access, IND_ENABLE_signal, IND_CERT_driver replaced by Albert's own wording (drafts removed) | Albert, Dec 9 |
| 2026-12-09 | Rules after Case 1 (H1–H12, Albert): H1 practice before a rule update → PH_ADA + comment (§G IND_RULEUPDATE_practice); H2 INC_SOURCE only for the source used in an incident, a D2a answer outside an incident → PRO/REL + comment; H3 enablement read as permission → IND_ENABLE_signal, not tool-block; H4 general answer to the escalation probe → PRO/STR + comment 'general escalation answer', SQ2_BACK only for an own incident at manager or higher; H5 PH_ codes allowed on second-hand passages (C5 restricts INC_/SQ2_ only); H6 INC_SOURCE once per incident by default, two passages allowed (content + route), comment both; H7 SQ2_DIST_0_none only when the participant says it stayed with them, otherwise no SQ2_DIST code and 'not addressed' in the case summary; H8 announced update: PH_ENC = how it reached them, PH_ADA = why or how the rule changed; H9 answer to an ad-hoc either/or question → comment 'prompted', claims marked [CHECK] (fixed menu items excepted, see note; confirmed by Albert Dec 9); H10 protocol items not asked (e.g. C1a, E3a) are recorded per case as 'not asked', not coded as absence; B1 was asked in every interview (opening of each incident) but is not labelled in the transcripts (Albert, Dec 9); H11 workaround chosen without asking at an unclear case → INC_FORK_act-now; H12 inductive codes IND_AGENT_data-access, IND_ENABLE_signal, IND_CERT_driver (§F, provisional), §G candidates kept | Case 1 coding (Dec 8–9); H2 and H11 decided Dec 8. H9 note: the incident menu and the escalation probe offer options by design (wording card §4–6a); answers to them are not 'prompted' |
| 2026-12-02 | Codebook review after Case 1 (C1–C7, approved by Albert): C1 new code INC_SOURCE_announcement; C2 INC_PRERULE first rules only; C3 tool-block real blocks only; C4 SQ2_BACK only for distance manager or higher; C5 no INC_/SQ2_ codes on second-hand incidents (comment 'second-hand'); C6 PRO vs REL rule; C7 SQ2_DIST actual route only. Import file 35 codes; comment texts in `atlas_comment_updates_2026-12-02.md` | Case 1 S1b review items (proposal memo, no interview text here) |
| 2026-12-01 | §D governed object (OBJ_DATA, OBJ_MODEL, OBJ_CONTENT, OBJ_ETHICS) removed; §B distance travelled → none · peer · manager · specialist function · rule owner; INC_PRERULE_* in new group MAIN_ENCOUNTER. Import file now 34 codes in 5 groups (+ INDUCTIVE by hand) | Albert, Dec 1: Luna et al.'s constituents describe the AI-system lifecycle (pp. 4–5, PDF-checked), outside the scope in 1.5 and unused in 3.4; the local BI / regional levels came from the dropped depth case |
| 2026-12-01 | §A: Sector "internet infrastructure" → "networking and telecommunications"; Location adds BE+NL; Language → Language variety + Interview language mix | Albert's participant list (Dec 1); Table 3.1 v1.4; `planning/ch3_table31_corrections_plan_2026-12-01.md` |

### H (continued) — Rules H13–H43 (Dec 10–12, 2026; merged Dec 16 from `analysis/codebook_draft_H13-H20.md`, where the example quotation IDs are kept)

| Rule | Source | Rule text |
|---|---|---|
| H13 | Case 1 §G, Case 2 (2026-12-10) | IND_GAP_reading replaces the §G candidate IND_GAP_read-as-ban. The quotation comment gives the direction (ban / permission). |
| H14 | Case 2 (2026-12-10) | Use that started after the first rules and changed after a later rule → IND_RULEUPDATE_practice, not INC_PRERULE. Start unknown → neither; comment "start unknown". |
| H15 | Case 2 (2026-12-10) | IND_SELFSERVICE_dashboard only when the passage is about who builds BI outputs. Feature access by role in general stays PRO. |
| H16 | Case 2 (2026-12-10) | "Prompted" only when the question offers options or a reason. A polite form is not prompting. |
| H17 | Case 2 (2026-12-10) | Detection is not escalation → no SQ2_DIST. Code PRO + comment "detection, not escalation". |
| H18 | Case 3 C13 (2026-12-10) | "Management" → SQ2_DIST_2_manager. SQ2_DIST_4_rule-owner only when the participant names the body that owns or sets the rules. |
| H19 | Case 3 C14 (2026-12-10) | A team request counts as the participant's own INC_FORK_ask when the participant is part of the team ("we"). Otherwise it is second-hand (C5). |
| H20 | Case 3 C15 (2026-12-10) | A researcher summary that the participant only confirms is not coded (comment only). Content that the participant adds is coded. |
| H21 | Case 3 pass 2 (2026-12-10) | Code IND_SCOPE_blast-radius and IND_AGENT_data-access both when a limit on agent access is drawn by the harm that the access could do. Code IND_AGENT_data-access alone when the passage gives no harm reason. |
| H22 | Case 3 pass 2 (2026-12-10) | IND_PACE_driver is not coded on an answer to the B1 deadline probe alone (fork probe, not a code). Code it only when productivity or pace is given as a driver outside the probe answer. |
| H23 | Case 3 pass 2 (2026-12-10) | IND_ codes are allowed on second-hand passages and on general answers; C5 limits only INC_ and SQ2_ codes. The quotation comment says "second-hand" or "general". |
| H24 | Case 3 pass 2 (2026-12-10) | A ban on agents as a whole, with a harm reason, → IND_SCOPE_blast-radius (limit by tool type), not IND_AGENT_data-access. Closes the Case 2 issue "IND_AGENT_data-access does not cover a ban on agents as a whole". Confirmed by the researcher, 2026-12-14. |
| H25 | Case 5 Q3 / C18 (2026-12-11) | INC_PRERULE only on a C1a answer. A timeline that shows use before the first rule is not enough. |
| H26 | Case 5 Q4 / C16 (2026-12-11) | SQ2_ and INC_FORK codes are for questions of permission. An output-quality problem gets PH_IMP / REL and a comment. |
| H27 | Case 5 Q2 / C17 (2026-12-11) | When several points were asked in one incident, SQ2_DIST is the furthest point. SQ2_BACK may be coded for each point that answered. A data team counts as a specialist function. |
| H28 | Case 5 Q5 (2026-12-11) | A D2a answer may hold an own incident. Then INC_ and SQ2_ codes are allowed, and D4 still applies (one source per incident). |
| H29 | Case 5 pass 2 (2026-12-11) | In an own incident where another team's practice is the working rule, code IND_PRECEDENT_peer-use with INC_SOURCE_colleague. D4 still applies. Promotion by colleagues counts as use, because colleagues test a tool first (K2 decision). |
| H30 | Case 5 pass 2 (2026-12-11) | Code IND_TRUST_vendor-tool and IND_GAP_reading together when one passage reads both the vendor or enterprise status and no reaction from IT as permission. |
| H31 | Case 5 pass 2 (2026-12-11) | IND_GAP_reading only for a gap or silence in rules that exist. No rules at all is not a gap. |
| H32 | Case 6 Q1 (2026-12-11) | H19 applies only when the participant's own team made the request. In an account of a company-wide, top-down adoption, the request is the company's; no INC_FORK, SQ2_ or INC_SOURCE codes. |
| H33 | Case 6 Q4 / C19 (2026-12-11) | A request for resources (tokens, accounts, space) is not a question of permission; no SQ2_ or INC_FORK codes; PRO/REL and a comment. |
| H34 | Case 6 Q5 / C20 (2026-12-11) | An answer of which the participant is not sure, to a researcher question that holds outside information, is not coded; it is recorded in the S1b log. |
| H35 | Case 6 Q3 (2026-12-11) | H20 also covers a confirmation with a short general addition. |
| H36 | Case 6 pass 2 (2026-12-11) | A cost or resource limit (tokens, shared accounts, a model limit to save cost, a cost check for new tools) → IND_COST_resource-limit; also PRO when a written or built-in limit exists. Cost as a reason → IND_COST_resource-limit, not IND_PACE_driver. A resource request still gets no SQ2_ or INC_FORK codes (H33). |
| H37 | Case 6 pass 2 (2026-12-11) | H31 limit: when some rules exist (for example security training) and they are silent on a matter, a reading of that silence as permission → IND_GAP_reading. Only "no rules at all" is excluded. [CHECK] |
| H38 | Case 7 Q1 / C21 (2026-12-12) | SQ2_BACK_rule only when a new rule comes back. An existing rule document that is shared → SQ2_BACK_explanation. |
| H39 | Case 7 Q2 (2026-12-12) | An own action outside the B probes can be a separate incident (INC_FORK + INC_SOURCE). SQ2_ codes only when the route was asked about. [CHECK] open: rule or note |
| H40 | Case 7 pass 1 (2026-12-12) | A C1a answer "no use before the rules" → PH_ENC; no INC_PRERULE; mark it as a negative case. |
| H41 | Case 7 pass 2 (2026-12-12) | An output-quality passage that names human judgement → IND_VERIFY_human-judgement + PH_IMP. Still no INC_FORK or SQ2_ codes (H26). |
| H42 | Case 7 pass 2 (2026-12-12) | Mock or partial data used because the data is sensitive → IND_SCOPE_blast-radius. Closes §G G25. |
| H43 | Case 7 pass 2 (2026-12-12) | IND_TRUST_vendor-tool on a whitelist passage only when the vendor contract or assurance is the reason. The whitelist as such → PRO. |

Related decisions: the researcher's knowledge from outside the interview is not data (comment only, not coded); D4: the fork, the source and the furthest point of an incident sit on the incident quotation, not on the B2 answer; D1–D3: claim verdict scale and counting rules (Dec 12); analysis set n of 6, Case 4 deferred; variation by location and incident type only (decision A, Dec 15). Code comments: the AI edited the IND_COST_resource-limit and IND_PACE_driver comments once (researcher-approved exception, Dec 11).
