# Coding guide v1 — codes, rules and examples (pass 1)

**Created:** Dec 2, 2026 (orchestration session) · **Codebook:** `codebook_v0.md` and `atlas_codebook_import_v1.xlsx` (35 codes) · **Use:** keep this open beside ATLAS.ti while you code.
**Examples are invented** for illustration. They come from no interview. Never paste real transcript text into this file.
**Rules that always apply:** a passage can carry several codes · code the participant's own account · no a priori code is the answer to the research question · sensemaking goes into memos, not codes · change over time = only what the participant could and could not see.
Rules C1–C7 from the Case 1 codebook review were approved by Albert on Dec 2 (§6).

---

## 0. Interview questions → likely codes (protocol v1.0)

**Use this as a hint, not a rule.** Code a passage by **what it says**, not by which question it answers: answers often come under another question, and reporting interview sections as themes is a known pitfall (Braun & Clarke 2006, p. 94; 3.4). "Fixed" = read as written (wording card v1.3). ~~Struck~~ = cut in v1.0, not asked.

| Q | Question (short) | Likely codes | Also record |
|---|---|---|---|
| Opening 1–5 | Introduction, purpose (fixed), consent, recording, "no right answers" (fixed) | none | — |
| A1 | Your role and a typical week | none (context) | attributes: tier, sector |
| A2 | Where does GenAI touch your work? Which tools, which tasks? | PH_IMP (if it describes use under the rules); otherwise none | candidate if BI-specific |
| A3 | When did GenAI first appear in your team's work? Formal or informal at first? | PH_ENC; context for INC_PRERULE | date + dating confidence |
| ~~A4~~ | ~~Who "owns" the rules?~~ | — | cut |
| B menu (fixed) | Pick one situation: (i) refused / restricted use · (ii) output not usable as it was · (iii) use that got approved | none | attribute: incident type |
| B1 (fixed) | What happened? Walk me through it from the beginning | INC_FORK_*; PH_IMP | deadline pressure (memo) |
| B2 (fixed) | What rule existed at the time? Written down? Did people know? How did you find out what was allowed? | INC_SOURCE_*; PRO; REL; PH_ENC | answer shape |
| B3 (fixed) | What changed afterwards? Way of working, written, announced, built into a tool, or did it just settle? | PH_ADA; PRO (written / tool); REL (announced / settled) | — |
| B3a (fixed) | If this came up again, would you ask again or already know? | INC_STANDING_* | — |
| B4 (fixed) | Who made the call? Who else had to agree? Did it go above / below your level? | STR; INC_FORK_ask; SQ2_DIST_* | — |
| Escalation probe (fixed, 6a) | When you passed it up, what came back: yes/no, explanation, new rule, nothing? | SQ2_BACK_* (only own incident, DIST 2–4); general answer → PRO/STR + comment 'general escalation answer' (H4) | — |
| Confidence probes (fixed, §7) | Roughly when? Written down somewhere, or people just know? | PRO (written) or REL (people know) | attribute: dating confidence |
| C1 | When did rules first reach you, how did you find out, where did they come from? | PH_ENC; REL or PRO; INC_SOURCE_* (incl. announcement); STR (where from) | date + confidence |
| C1a (fixed, 6b) | Before any rules, how were you using it? When rules arrived, what did you stop, change or keep doing? | INC_PRERULE_* | dates of both |
| C2 | Who wrote the rules? Was anyone who builds or uses reports involved, were you asked? | STR; PH_ENC | consulted y/n (memo) |
| ~~C3~~ | ~~What were the rules trying to prevent?~~ | — | cut |
| C4 | Anything specific to analytics or reporting work? | PRO; PH_ENC (what is left undefined) | candidate if BI-specific |
| C tier branch (operational) | How did you first learn what was allowed: training, document, colleague, trial and error? | INC_SOURCE_*; REL; PH_ENC | — |
| ~~D1~~ | ~~How did the rules reach people?~~ | — | cut |
| D2 | Technical controls, or guidance people are trusted to follow? | PRO; INC_SOURCE_tool-block; PH_IMP | — |
| D2a (fixed, 6c) | What do you do with data before it goes into an AI tool? How do you decide? How did you learn that? | PH_IMP; INC_SOURCE_* only if it is about an incident (H2), otherwise PRO/REL + comment | answer shape (rule- / case-shaped) |
| D3 | Gap between what the policy says and what people do under deadline? | PH_IMP; REL (norms); INC_FORK_act-now (if a concrete case) | — |
| ~~D4~~ | ~~Following the rule made the work impossible?~~ | — | cut |
| D tier branch (operational) | When unsure whether something is allowed, what do you actually do? | INC_FORK_*; REL | — |
| E1 (only if there before the rules) | How have the rules changed since the first version? | PH_ADA | what they could / could not see |
| E2 (same) | What triggers a change? | PH_ADA | candidate (trigger type) |
| E3 | Is there a route to say "this rule doesn't make sense"? Ever used? | STR (route); SQ2_DIST_* (if used in an incident); SQ2_BACK_* | attribute: route upward known |
| E3a (fixed, 6d) | If it didn't go above you, what made that the better choice? | SQ2_WHY_*; INC_FORK_lateral (peer-only talk) | own words only |
| ~~E4, E5~~ | ~~Work itself changed; where rules go next~~ | — | cut |
| E tier branch (operational) | Has anything you or a colleague raised ever changed a rule? | SQ2_DIST_*; SQ2_BACK_rule; PH_ADA | — |
| F1–F4 (optional call) | Look at the document together; versions; what prompted each change; anything never applied | PRO; PH_ADA | attribute: document-anchored; versions + dates only |
| G1 | Anything I should have asked? | any code; often candidates | — |
| G2 | Anyone here who sees it differently? (planned for depth cases) | STR / REL if answered | not used in the final design |
| G3 (fixed) | Willing to check a short summary? | none | member check (3.5) |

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
Second-hand incidents (another person's case) → no INC_/SQ2_ codes; STR/PRO/REL and PH_ codes allowed (H5) + comment "second-hand".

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

## 7. Rules after Case 1 coding (H1–H12, Dec 9)

| # | Rule |
|---|---|
| H1 | Practice before a rule **update** → PH_ADA_adaptation + quotation comment (candidate IND_RULEUPDATE_practice, §G) |
| H2 | INC_SOURCE only for the source used **in an incident**. A D2a answer outside an incident → PRO/REL + comment |
| H3 | An enablement read as permission (connector, network route, admin-set permission) → **IND_ENABLE_signal**, not INC_SOURCE_tool-block |
| H4 | General answer to the escalation probe → PRO/STR + comment "general escalation answer". SQ2_BACK only for an own incident at manager or higher |
| H5 | PH_ codes are allowed on second-hand passages; C5 restricts INC_/SQ2_ only; comment "second-hand" stays |
| H6 | INC_SOURCE once per incident by default; two passages allowed when one gives the content and the other the route; comment both |
| H7 | SQ2_DIST_0_none only when the participant says it stayed with them. Not addressed → no SQ2_DIST code; "not addressed" in the case summary |
| H8 | Announced rule update: PH_ENC = how it reached the participant; PH_ADA = why or how the rule changed; both only if both are in the passage |
| H9 | Answer to an **ad-hoc** either/or question from the researcher → comment "prompted"; claims resting on it get [CHECK]. Not for the fixed menus (incident menu, escalation probe), which offer options by design (confirmed Dec 9) |
| H10 | Protocol items not asked (e.g. C1a, E3a) → recorded per case as "not asked" (case summary, method memo); never coded as absence. B1 was asked in every interview but is not labelled in the transcripts |
| H11 | Workaround chosen without asking at an unclear case → INC_FORK_act-now |
| H12 | Inductive codes (group INDUCTIVE, §F, provisional until checked in Cases 2–7): IND_AGENT_data-access, IND_ENABLE_signal, IND_CERT_driver |
