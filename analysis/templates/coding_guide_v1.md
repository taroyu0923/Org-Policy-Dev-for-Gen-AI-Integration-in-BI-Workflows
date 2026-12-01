# Coding guide v1 — codes, rules and examples (pass 1)

**Created:** Dec 2, 2026 (orchestration session) · **Codebook:** `codebook_v0.md` and `atlas_codebook_import_v1.xlsx` (35 codes) · **Use:** keep this open beside ATLAS.ti while you code.
**Examples are invented** for illustration. They come from no interview. Never paste real transcript text into this file.
**Rules that always apply:** a passage can carry several codes · code the participant's own account · no a priori code is the answer to the research question · sensemaking goes into memos, not codes · change over time = only what the participant could and could not see.
Rules C1–C7 from the Case 1 codebook review were approved by Albert on Dec 2 (§6).

---

## 1. Spine — governance practices (group SPINE_STR_PRO_REL)

| Code | Use when the passage says… | Not when (use instead) | Invented example | Interview source |
|---|---|---|---|---|
| **STR_structural** | **who** holds decision rights: roles, committees, owners, approval points | how the decision was made (→ PRO) | "Only the data-protection officer can approve a new AI tool." | B4, C2, G2 |
| **PRO_procedural** | a **written or built-in** way the rules work: policy, approval form, approved-tool list, block, data restriction, review before publishing | informal "we just know" (→ REL) | "There is a list on the intranet of AI tools we may use; anything else needs a request form." | B2, C1, D2 |
| **REL_relational** | how rules **move between people**: announcements, training, asking colleagues, escalation, informal norms, who you ask when unsure | the formal existence of a process (→ PRO) | "When I'm not sure, I ask the senior analyst next to me; she usually knows." | B2, C1, D3, E3 |

**PRO or REL?** PRO = a required or written step exists. REL = the rule travels through talk, asking or norms. Code both only if both are in the passage.

## 2. Phases (group PHASES)

| Code | Use when… | Not when | Invented example | Source |
|---|---|---|---|---|
| **PH_ENC_encounter-interpretation** | how the rules **first reached** them, through what channel, how they read them, what they left undefined | daily use of the rules (→ PH_IMP); later change (→ PH_ADA) | "I first heard about the rules in a team meeting; nobody said what counts as client data." | C1, C2, C4 |
| **PH_IMP_implementation-change** | how the rules work **day to day**: controls, what they do with data before it goes into an AI tool, gap between rule and practice under deadline | first arrival (→ PH_ENC); change of the rules (→ PH_ADA) | "Before I paste a table into the chatbot I remove the customer columns." | D2, D2a, D3 |
| **PH_ADA_adaptation** | how the rules **changed**, what triggered the change, whether a route exists to say a rule does not make sense | first arrival; daily use | "After the audit, the list of allowed tools got shorter." | E1, E2, E3 |

## 3. The incident — downward (group SQ1_DOWNWARD; INC_FORK also in SQ2_UPWARD)

### 3a. The fork: what did they do at an unclear case? (code once per incident)

| Code | Use when… | Not when | Invented example |
|---|---|---|---|
| **INC_FORK_ask** | they **asked or checked** with someone above them (manager, specialist function, rule owner) or checked the rule **before** acting | peers only (→ lateral) | "I messaged my manager to ask if I could upload the sales file." |
| **INC_FORK_act-now** | they went ahead on **own judgement** first, without asking | acting after a ruling (→ ask) | "I just tried it on a small sample to see if it worked." |
| **INC_FORK_lateral** | they talked it over with **peers at the same level only** | anyone at manager level or above (→ ask) | "We discussed it in the analysts' chat and agreed it was fine." |

### 3b. One-off → standing rule (B3a)

| Code | Use when… | Invented example |
|---|---|---|
| **INC_STANDING_ask-again** | if the case came up again, they would **have to ask again** | "Next time I'd still have to check, it depends on the data." |
| **INC_STANDING_already-know** | they would **already know** what to do (a decision hardened into a working rule without a document changing) | "Now I know: dashboards yes, raw customer data no." |

### 3c. Source of the working rule (B2, D2a) — where did the rule they acted on come from?

| Code | Use when… | Invented example |
|---|---|---|
| **INC_SOURCE_document** | they learned it from the **rule document** (a rule-shaped answer is a signal, not proof) | "I read the AI policy; it says no personal data in prompts." |
| **INC_SOURCE_ruling** | they learned it from a **decision on a case** (a request answered) | "Legal said no to my request, so now I know that kind of use is out." |
| **INC_SOURCE_colleague** | a **colleague** told or showed them | "A teammate told me we can use the internal assistant for SQL." |
| **INC_SOURCE_tool-block** | a **block or control in a tool** taught them | "The site was blocked on the company laptop, so I stopped." |
| **INC_SOURCE_own-judgement** | they decided themselves, with no document, ruling, colleague or block | "There was nothing written, so I decided not to use client names." |
| **INC_SOURCE_announcement** (added Dec 2) | an **informal written notice from a function** to many staff (chat or e-mail announcement), not the policy document | "The data team e-mailed all analysts that the free chatbot may no longer be used." |

Decision help: delivered → read → used. Code the source of the rule **that was actually used** in the decision, not every source that existed. Missing integration read as "not possible": → own-judgement, not tool-block.

### 3d. Before the rules (C1a) (group MAIN_ENCOUNTER)

| Code | Use when… | Invented example |
|---|---|---|
| **INC_PRERULE_stopped** | when the rules arrived, they **stopped** a use they had before | "We used the free chatbot for summaries; after the policy we stopped." |
| **INC_PRERULE_changed** | they **changed** a pre-rule use | "I kept using it but only with anonymised numbers." |
| **INC_PRERULE_kept-doing** | they **kept doing** it (neutral; never infer bypass) | "Honestly, nothing changed for how I used it." |

Only for practice **before the first rules**. Practice before a rule **update** → PH_ADA + candidate.

## 4. Upward (group SQ2_UPWARD)

### 4a. Distance travelled — the furthest point reached, once per incident actual route only

| Code | Invented example |
|---|---|
| **SQ2_DIST_0_none** | "I didn't raise it with anyone." |
| **SQ2_DIST_1_peer** | "I only mentioned it to a colleague." |
| **SQ2_DIST_2_manager** | "I told my team lead it was slowing us down." |
| **SQ2_DIST_3_specialist-function** | "I opened a ticket with IT security / the data team / legal." |
| **SQ2_DIST_4_rule-owner** | "It went to the people who wrote the AI policy." |

Reading the rule document is consulting, not going up. A general route ("I could go to the policy owner") → STR_structural + case attribute "Route upward known".

### 4b. What came back (escalation probe) only when DIST 2–4

| Code | Invented example |
|---|---|
| **SQ2_BACK_yes-no** | "They just said no." |
| **SQ2_BACK_explanation** | "They explained it was about where the data is stored." |
| **SQ2_BACK_rule** | "Two weeks later a new rule was published for this." |
| **SQ2_BACK_nothing** | "I never heard back." |

### 4c. Why nothing went up (E3a) — the participant's **own** reason; never suggest one

| Code | Invented example |
|---|---|
| **SQ2_WHY_no-route** | "I wouldn't know who to ask." |
| **SQ2_WHY_efficacy** | "It wouldn't change anything anyway." |
| **SQ2_WHY_safety** | "I didn't want to look like I was breaking rules." |
| **SQ2_WHY_no-time** | "We had a deadline, no time for that." |
| **SQ2_WHY_not-needed** | "It was obvious, no need to ask." |
| **SQ2_WHY_other** | any other reason — write it in the quotation comment |

Peer-only talk is lateral voice, not "nothing" (→ INC_FORK_lateral, SQ2_DIST_1_peer).
Second-hand incidents (another person's case) → no INC_/SQ2_ codes; STR/PRO/REL + comment "second-hand".

## 5. Familiarisation memo — questions with invented example answers

| Section | Question | Invented example answer |
|---|---|---|
| 0 | What did I know before the interview? | "I knew they used a chatbot for reports; I did not know about any policy." |
| 1 | First impression (≤5 lines) | "Strict rules on paper, but the team mostly decides for itself." |
| 2 | How did the rules reach them, and how did they read them? | "Heard it from the manager first, found the policy later; read it as 'no customer data'." |
| 3 | The incident: type, fork, working rule and its source | "Type i; asked the manager; working rule from a ruling." |
| 3a | Sensemaking: cue, readings, chosen reading, who with | "Cue: an output looked wrong; reading: 'the tool cannot be trusted for numbers'; talked it over with the team lead." |
| 4 | What went up, how far, what came back, why not | "Went to the manager; came back as a yes; no new rule." |
| 5 | Against expectations K2, K5, P2, rulings (confirm / contradict / not addressed + timestamp) | "K2 confirmed: training session was the first channel [00:07:10]." |
| 6 | Surprises and code candidates (→ §G) | "Rules differ between teams in the same organisation." |
| 7 | S1b audit: proposals rejected or changed, passages I added | "Rejected one PRO_procedural proposal (no written step in the passage)." |

## 6. Codebook decisions (Case 1 review, approved Dec 2)

C1 new code INC_SOURCE_announcement · C2 INC_PRERULE first rules only · C3 tool-block stays narrow · C4 SQ2_BACK only for DIST 2–4 · C5 no incident codes for second-hand incidents · C6 PRO vs REL rule · C7 SQ2_DIST actual route only. Approved by Albert on Dec 2; logged in `codebook_v0.md` §H; comment texts in `atlas_comment_updates_2026-12-02.md`.
