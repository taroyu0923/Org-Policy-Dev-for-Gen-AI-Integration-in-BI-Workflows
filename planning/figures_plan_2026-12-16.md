# Figures and tables plan — Dec 16, 2026 (orchestration session)

**Status:** APPROVED by Albert Dec 16 ("approve for figure plan and optional"): items 1–5. Applied Dec 16.
**Rule:** every number in a new figure or table is taken from the chapter text named in the Source column; no new findings.

| # | Item | Where | Pointer sentence (added) | Caption | Source of every number |
|---|---|---|---|---|---|
| 1 | Figure 2.1 (exists: `chapters/figures/fig2_1_rule_path.png`) | 2.1, before ¶1 | "This chapter follows the path that the literature assumes a rule takes (Figure 2.1). …" (one new opening paragraph, about 60 words) | Figure 2.1. The path a rule is assumed to take, as followed in this chapter | — (structure of Ch2) |
| 2 | Figure 2.2 (exists: `fig2_2_screening.png`) | 2.6, after ¶2 | "(Figure 2.2)" after "…receive AI governance" | Figure 2.2. Governance sources by what they report about how staff below the rule-setting level receive AI governance (n = 36; screening method in Section 3.7) | 2.6 ¶2 and Pipeline_State §11 tally (28 absence, 1 contested, 2 partial, 5 substantive) |
| 3 | Figure 4.2 (new: `fig4_2_findings_path.png`, script `make_fig4.py`) | 4.6, after the SQ2 paragraph | "Figure 4.2 places these answers on the path that Chapter 2 followed (Figure 2.1)." | Figure 4.2. The path of a rule in the six analysed cases (Sections 4.3 to 4.5) | 4.3 (narrow written rule 5 of 6; T1 6 of 6), Table 4.1 note (act now 5 incidents in 4 of 6; ask 4 incidents in 4 of 6), 4.4 (T3 5 of 6), 4.5 (rule owner 0 of 6; new rule 0; intermediaries 6 of 6; decisions out of view 6 of 6; counter-cases Case 3, Case 6) |
| 4 | Table 5.2 (new) | 5.5, after ¶4 | "Table 5.2 sums up what each lens made visible from the receiving end." | Table 5.2. What the two lenses made visible from the receiving end | 5.5 ¶2–¶3 (procedural, relational, structural; silence read 5 of 6; acting first Cases 2, 5, 7; sensegiving from below did not reach) |
| 5 | Figure 4.1 (new: `fig4_1_upward_route.png`) | 4.5, after the Case 2 quote that follows ¶2 | "(Figure 4.1)" after "In 0 of 6 cases did an own request reach a rule owner" | Figure 4.1. How far own requests and concerns travelled (number of analysed cases; see Table 4.2) | 4.5 ¶2 and Table 4.2 (route known 6; past a peer 4; specialist function 3; management 1; rule owner 0) |

**Build:** figures are inserted in the source as `![alt text](../figures/<file>.png){width=100%}\` (the backslash keeps pandoc from adding its own caption) followed by a `Figure n.n. …` caption line; alt text describes the figure for screen readers (Aalto accessibility guidance).
**Words:** about +60 (2.1), +20 (4.6), +12 (5.5) in prose; table and captions not counted.
**Open (proposal, not applied):** 4.6 ¶1 still says "Participants met a narrow written rule"; Figure 4.2, 5.1 v1.2 and 6.1 v1.1 say "where one existed (5 of 6)".
