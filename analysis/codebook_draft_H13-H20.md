# Draft §H rules H13–H43 (not yet in the codebook)

Status: draft. AI-proposed from the per-case sessions; researcher-approved in chat.
For the main repo agent: merge into codebook §H. Quotation IDs (8 characters) refer to the ATLAS.ti project "thesis_genai_bi".

| Rule | Source | Rule text | Examples |
|---|---|---|---|
| H13 | Case 1 §G, Case 2 (2026-12-10) | IND_GAP_reading replaces the §G candidate IND_GAP_read-as-ban. The quotation comment gives the direction (ban / permission). | ff7684c8, f3cdf452 (Case 2, permission); e2203015 (Case 1, ban) |
| H14 | Case 2 (2026-12-10) | Use that started after the first rules and changed after a later rule → IND_RULEUPDATE_practice, not INC_PRERULE. Start unknown → neither; comment "start unknown". | f1a16ad3, 57dd6c81 (Case 2); 0c70b1d2, 8a82d136 (Case 3) |
| H15 | Case 2 (2026-12-10) | IND_SELFSERVICE_dashboard only when the passage is about who builds BI outputs. Feature access by role in general stays PRO. | fe70e810, c96de5e3 (Case 2) |
| H16 | Case 2 (2026-12-10) | "Prompted" only when the question offers options or a reason. A polite form is not prompting. | 8e87aff2 (Case 2, not prompted); d5e26fc2, e831e07e (Case 3, prompted) |
| H17 | Case 2 (2026-12-10) | Detection is not escalation → no SQ2_DIST. Code PRO + comment "detection, not escalation". | f0a517ea, 8401d641 (Case 2); 76c79687 (Case 3) |
| H18 | Case 3 C13 (2026-12-10) | "Management" → SQ2_DIST_2_manager. SQ2_DIST_4_rule-owner only when the participant names the body that owns or sets the rules. | 8a82d136 (Case 3) |
| H19 | Case 3 C14 (2026-12-10) | A team request counts as the participant's own INC_FORK_ask when the participant is part of the team ("we"). Otherwise it is second-hand (C5). | 8a82d136 (Case 3) |
| H20 | Case 3 C15 (2026-12-10) | A researcher summary that the participant only confirms is not coded (comment only). Content that the participant adds is coded. | 20f2045e (not coded), 0f59946b (coded) (Case 3) |
| H21 | Case 3 pass 2 (2026-12-10) | Code IND_SCOPE_blast-radius and IND_AGENT_data-access both when a limit on agent access is drawn by the harm that the access could do. Code IND_AGENT_data-access alone when the passage gives no harm reason. | 0c70b1d2, 479a6608 (Case 3) |
| H22 | Case 3 pass 2 (2026-12-10) | IND_PACE_driver is not coded on an answer to the B1 deadline probe alone (fork probe, not a code). Code it only when productivity or pace is given as a driver outside the probe answer. | 8a82d136 (Case 3: the 00:04:11 part, not the 00:03:56 probe answer) |
| H23 | Case 3 pass 2 (2026-12-10) | IND_ codes are allowed on second-hand passages and on general answers; C5 limits only INC_ and SQ2_ codes. The quotation comment says "second-hand" or "general". | 76c79687 (Case 3); cd168d8f (Case 2); 6966dbd3, 976dac99 (Case 1) |
| H24 | Case 3 pass 2 (2026-12-10) | A ban on agents as a whole, with a harm reason, → IND_SCOPE_blast-radius (limit by tool type), not IND_AGENT_data-access. Closes the Case 2 issue "IND_AGENT_data-access does not cover a ban on agents as a whole". Confirmed by the researcher, 2026-12-14. | 4990cc92 (Case 2) |
| H25 | Case 5 Q3 / C18 (2026-12-11) | INC_PRERULE only on a C1a answer. A timeline that shows use before the first rule is not enough. | 17c83bc3 (Case 5) |
| H26 | Case 5 Q4 / C16 (2026-12-11) | SQ2_ and INC_FORK codes are for questions of permission. An output-quality problem gets PH_IMP / REL and a comment. | 3febcf90, 0138be80 (Case 5) |
| H27 | Case 5 Q2 / C17 (2026-12-11) | When several points were asked in one incident, SQ2_DIST is the furthest point. SQ2_BACK may be coded for each point that answered. A data team counts as a specialist function. | 7510765f (Case 5) |
| H28 | Case 5 Q5 (2026-12-11) | A D2a answer may hold an own incident. Then INC_ and SQ2_ codes are allowed, and D4 still applies (one source per incident). | 7510765f (Case 5) |
| H29 | Case 5 pass 2 (2026-12-11) | In an own incident where another team's practice is the working rule, code IND_PRECEDENT_peer-use with INC_SOURCE_colleague. D4 still applies. Promotion by colleagues counts as use, because colleagues test a tool first (K2 decision). | 7510765f (Case 5); 76c79687 (Case 3) |
| H30 | Case 5 pass 2 (2026-12-11) | Code IND_TRUST_vendor-tool and IND_GAP_reading together when one passage reads both the vendor or enterprise status and no reaction from IT as permission. | f3cdf452 (Case 2) |
| H31 | Case 5 pass 2 (2026-12-11) | IND_GAP_reading only for a gap or silence in rules that exist. No rules at all is not a gap. | 083e7f1d (Case 5) |
| H32 | Case 6 Q1 (2026-12-11) | H19 applies only when the participant's own team made the request. In an account of a company-wide, top-down adoption, the request is the company's; no INC_FORK, SQ2_ or INC_SOURCE codes. | 0dc2508b, 1c1c91a9 (Case 6) |
| H33 | Case 6 Q4 / C19 (2026-12-11) | A request for resources (tokens, accounts, space) is not a question of permission; no SQ2_ or INC_FORK codes; PRO/REL and a comment. | 2e95562c (Case 6) |
| H34 | Case 6 Q5 / C20 (2026-12-11) | An answer of which the participant is not sure, to a researcher question that holds outside information, is not coded; it is recorded in the S1b log. | Case 6, after 00:08:31 to 00:09:33 (no quotation) |
| H35 | Case 6 Q3 (2026-12-11) | H20 also covers a confirmation with a short general addition. | 5aaec365 (Case 6) |
| H36 | Case 6 pass 2 (2026-12-11) | A cost or resource limit (tokens, shared accounts, a model limit to save cost, a cost check for new tools) → IND_COST_resource-limit; also PRO when a written or built-in limit exists. Cost as a reason → IND_COST_resource-limit, not IND_PACE_driver. A resource request still gets no SQ2_ or INC_FORK codes (H33). | 2e95562c, 1c1c91a9 (Case 6); 17c83bc3 (Case 5); 006b9aae (Case 3); c96de5e3 (Case 2) |
| H37 | Case 6 pass 2 (2026-12-11) | H31 limit: when some rules exist (for example security training) and they are silent on a matter, a reading of that silence as permission → IND_GAP_reading. Only "no rules at all" is excluded. [CHECK] | c516170c (Case 6); compare 083e7f1d (Case 5, no rules) |
| H38 | Case 7 Q1 / C21 (2026-12-12) | SQ2_BACK_rule only when a new rule comes back. An existing rule document that is shared → SQ2_BACK_explanation. | 97cb10f8 (Case 7) |
| H39 | Case 7 Q2 (2026-12-12) | An own action outside the B probes can be a separate incident (INC_FORK + INC_SOURCE). SQ2_ codes only when the route was asked about. [CHECK] open: rule or note | 2fdd8369 (Case 7) |
| H40 | Case 7 pass 1 (2026-12-12) | A C1a answer "no use before the rules" → PH_ENC; no INC_PRERULE; mark it as a negative case. | ead96a64 (Case 7) |
| H41 | Case 7 pass 2 (2026-12-12) | An output-quality passage that names human judgement → IND_VERIFY_human-judgement + PH_IMP. Still no INC_FORK or SQ2_ codes (H26). | c9945be9, e7286e1a, 52995a93 (Case 7); dc7ee805, 24a3a21e (Case 6); 0138be80, 3febcf90, a31cec1d (Case 5) |
| H42 | Case 7 pass 2 (2026-12-12) | Mock or partial data used because the data is sensitive → IND_SCOPE_blast-radius. Closes §G G25. | e345ed9c, 3e2c9c9f (Case 7) |
| H43 | Case 7 pass 2 (2026-12-12) | IND_TRUST_vendor-tool on a whitelist passage only when the vendor contract or assurance is the reason. The whitelist as such → PRO. | 3e2c9c9f vs 7036fe30 (Case 7) |

Related decision (confirmed in Case 3, D2): the researcher's knowledge from outside the interview is not data. It may be recorded in a quotation comment, but it is not coded. (Case 2 rule; 8a82d136.)

Proposed code-comment change (not a §H rule; researcher to decide): IND_RULEUPDATE_practice include list + "a use whose scope was narrowed or widened by a later ruling" (0c70b1d2, Case 3). [CHECK]

[CHECK] The examples for H13–H17 come from the code comments and the last session summary; the Case 1 and Case 2 quotations were not read again in the Case 3 session.

Related decision (Case 5, Q1, 2026-12-11): D4 (Case 3) also places the fork, the source and the furthest point of an incident on the incident quotation, not on the B2 answer (1c7cb532, 083e7f1d).

Closed codebook items (Case 5 session, 2026-12-11): C16 → H26; C17 → H27; C18 → H25.

New inductive codes (Case 5 session, 2026-12-11; created by the researcher): IND_PRECEDENT_peer-use (replaces §G G10 and G16); IND_TRUST_vendor-tool (replaces §G G15).

Closed codebook items (Case 6 session, 2026-12-11): C19 → H33; C20 → H34.

New inductive code (Case 6 session, 2026-12-11; created by the researcher): IND_COST_resource-limit (replaces §G G22). §G G20 closed: covered by IND_GAP_reading.

Code-comment edit (Case 6 session, 2026-12-11): the AI edited the IND_COST_resource-limit and IND_PACE_driver code comments, a one-time exception approved by the researcher.
