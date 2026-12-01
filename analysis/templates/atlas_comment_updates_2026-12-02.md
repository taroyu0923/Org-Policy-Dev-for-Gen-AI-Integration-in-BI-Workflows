# Code comments to paste into ATLAS.ti (Dec 2, 2026; C1–C7 approved)

Add the new code first, then replace each listed code's comment with the full text below (Code Manager > select code > Comment). ⏎ = new line.

## PRO_procedural

Definition: Written or built-in ways the rules operate: policies, approval processes, approved-tool lists, blocks, data restrictions, review before publishing.
Include: Policy documents, blocked sites, request forms.
Exclude: Informal "we just know" (-> REL_relational).
Source: codebook_v0.md §C (adapted from D1 Papagiannidis et al. 2025 pp. 10-13, A12 Tallon et al. 2013 Table 6, E2 Abraham et al. 2019 §4.1)
Rule (C6, Dec 2): PRO = a required or written step exists. If the rule only travels through talk, asking or norms, use REL. Code both only if both are in the passage.

## REL_relational

Definition: How rules move between people: communication, training, asking colleagues, escalation, informal norms, who you ask when unsure.
Include: Peer advice, local BI screening, training sessions, shared norms.
Exclude: The formal existence of a process (-> PRO_procedural).
Source: codebook_v0.md §C (adapted from D1 Papagiannidis et al. 2025 pp. 10-13, A12 Tallon et al. 2013 Table 6, E2 Abraham et al. 2019 §4.1)
Rule (C6, Dec 2): REL = the rule travels through talk, announcements, asking or norms. If a required or written step exists, also code PRO. Code both only if both are in the passage.

## INC_SOURCE_tool-block

Definition: The working rule came from a block or restriction built into a tool.
Include: Account that a blocked service or a technical control taught the participant what was allowed.
Exclude: A source that was delivered but not used in the decision (delivered -> read -> used).
Source: codebook_v0.md §B (Source of working rule); protocol v1.0 B2, D2a, §10; ch2_claims_map (delivered -> read -> used)
Rule (C3, Dec 2): a real block or control only. A missing integration that the participant read as 'not possible' -> INC_SOURCE_own-judgement (+ candidate in §G).
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## INC_SOURCE_announcement (NEW — add to group SQ1_DOWNWARD)

Definition: The working rule came from an informal written notice from a function to many staff (for example a chat or e-mail announcement), not from the policy document.
Include: Account that an announcement told the participant what was allowed.
Exclude: The policy document itself (-> INC_SOURCE_document); a colleague's personal advice (-> INC_SOURCE_colleague); a source that was delivered but not used in the decision (delivered -> read -> used).
Source: added Dec 2, 2026 (codebook review C1 after Case 1); codebook_v0.md §B (Source of working rule)
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## INC_PRERULE_stopped

Definition: When the rules arrived, the participant stopped a GenAI use they had before the rules.
Include: Answers to C1a of the "stopped" kind.
Exclude: Use that began after the rules existed (not pre-rule practice). Never infer bypass; record it only if the participant names it (C1a note).
Source: codebook_v0.md §B (Pre-rule practice); protocol v1.0 C1a; ch2_claims_map K5 / K11 / P2
Rule (C2, Dec 2): first rules only. Practice before a rule UPDATE -> PH_ADA_adaptation + candidate in codebook §G.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## INC_PRERULE_changed

Definition: When the rules arrived, the participant changed a GenAI use they had before the rules.
Include: Answers to C1a of the "changed" kind.
Exclude: Use that began after the rules existed (not pre-rule practice). Never infer bypass; record it only if the participant names it (C1a note).
Source: codebook_v0.md §B (Pre-rule practice); protocol v1.0 C1a; ch2_claims_map K5 / K11 / P2
Rule (C2, Dec 2): first rules only. Practice before a rule UPDATE -> PH_ADA_adaptation + candidate in codebook §G.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## INC_PRERULE_kept-doing

Definition: When the rules arrived, the participant kept doing a GenAI use they had before the rules. "Kept doing" is neutral.
Include: Answers to C1a of the "kept doing" kind, whether or not the participant calls it bypass.
Exclude: Use that began after the rules existed (not pre-rule practice). Never infer bypass; record it only if the participant names it (C1a note).
Source: codebook_v0.md §B (Pre-rule practice); protocol v1.0 C1a; ch2_claims_map K5 / K11 / P2
Rule (C2, Dec 2): first rules only. Practice before a rule UPDATE -> PH_ADA_adaptation + candidate in codebook §G.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## SQ2_DIST_0_none

Definition: Distance travelled upward: Nothing went beyond the participant. Code the furthest point reached.
Include: Accounts that a request or concern stayed with the participant.
Exclude: Reading the rule document is consulting, not going up (protocol v1.0 §10).
Source: codebook_v0.md §B (Distance travelled); protocol v1.0 B4, escalation probe, §10
Rule (C7, Dec 2): the actual route in an incident only, once per incident. A general route the participant describes -> STR_structural + case attribute 'Route upward known'.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## SQ2_DIST_1_peer

Definition: Distance travelled upward: The request or concern reached a peer only. Code the furthest point reached.
Include: Peer-only discussion.
Exclude: Reading the rule document is consulting, not going up (protocol v1.0 §10).
Source: codebook_v0.md §B (Distance travelled); protocol v1.0 B4, escalation probe, §10
Rule (C7, Dec 2): the actual route in an incident only, once per incident. A general route the participant describes -> STR_structural + case attribute 'Route upward known'.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## SQ2_DIST_2_manager

Definition: Distance travelled upward: The request or concern reached the participant's manager. Code the furthest point reached.
Include: As defined.
Exclude: Reading the rule document is consulting, not going up (protocol v1.0 §10).
Source: codebook_v0.md §B (Distance travelled); protocol v1.0 B4, escalation probe, §10
Rule (C7, Dec 2): the actual route in an incident only, once per incident. A general route the participant describes -> STR_structural + case attribute 'Route upward known'.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## SQ2_DIST_3_specialist-function

Definition: Distance travelled upward: The request or concern reached a specialist or central function: BI, data, IT, security, legal, compliance, or a regional or central team. Code the furthest point reached.
Include: As defined.
Exclude: Reading the rule document is consulting, not going up (protocol v1.0 §10).
Source: codebook_v0.md §B (Distance travelled); protocol v1.0 B4, escalation probe, §10
Rule (C7, Dec 2): the actual route in an incident only, once per incident. A general route the participant describes -> STR_structural + case attribute 'Route upward known'.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## SQ2_DIST_4_rule-owner

Definition: Distance travelled upward: The request or concern reached whoever decides the rules. Code the furthest point reached.
Include: As defined.
Exclude: Reading the rule document is consulting, not going up (protocol v1.0 §10).
Source: codebook_v0.md §B (Distance travelled); protocol v1.0 B4, escalation probe, §10
Rule (C7, Dec 2): the actual route in an incident only, once per incident. A general route the participant describes -> STR_structural + case attribute 'Route upward known'.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## SQ2_BACK_yes-no

Definition: What came back after something went up: a yes or a no.
Include: Answers to the escalation probe of this kind.
Exclude: Cases where nothing went up (n/a: not coded).
Source: codebook_v0.md §B (What came back); protocol v1.0 escalation probe (wording card §6a)
Rule (C4, Dec 2): code only when the request reached a manager or higher (SQ2_DIST_2 to _4). A peer's reply is lateral: use INC_SOURCE_colleague / REL_relational instead.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## SQ2_BACK_explanation

Definition: What came back after something went up: an explanation.
Include: Answers to the escalation probe of this kind.
Exclude: Cases where nothing went up (n/a: not coded).
Source: codebook_v0.md §B (What came back); protocol v1.0 escalation probe (wording card §6a)
Rule (C4, Dec 2): code only when the request reached a manager or higher (SQ2_DIST_2 to _4). A peer's reply is lateral: use INC_SOURCE_colleague / REL_relational instead.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## SQ2_BACK_rule

Definition: What came back after something went up: a new rule.
Include: Answers to the escalation probe of this kind.
Exclude: Cases where nothing went up (n/a: not coded).
Source: codebook_v0.md §B (What came back); protocol v1.0 escalation probe (wording card §6a)
Rule (C4, Dec 2): code only when the request reached a manager or higher (SQ2_DIST_2 to _4). A peer's reply is lateral: use INC_SOURCE_colleague / REL_relational instead.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## SQ2_BACK_nothing

Definition: What came back after something went up: nothing.
Include: Answers to the escalation probe of this kind.
Exclude: Cases where nothing went up (n/a: not coded).
Source: codebook_v0.md §B (What came back); protocol v1.0 escalation probe (wording card §6a)
Rule (C4, Dec 2): code only when the request reached a manager or higher (SQ2_DIST_2 to _4). A peer's reply is lateral: use INC_SOURCE_colleague / REL_relational instead.
Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.

## All INC_ and SQ2_ codes (C5)

Append this line to the comment of every INC_ and SQ2_ code (already included above for the codes listed):

Rule (C5, Dec 2): the participant's own incidents only. Another person's incident (second-hand) -> no INC_/SQ2_ code; use STR/PRO/REL and add the quotation comment 'second-hand'.
