# Ch5 and Ch6 – citation check (2026-12-21)

Source: `chapters/ch5/*.md` and `chapters/ch6/*.md` (current repository text). Checked against `literature/references.bib`, the source notes in `literature/notes/` and `_raw/`, and the source cards (original wording) in `planning/ch5_structure_summary_2026-12-19.md`. No text was changed; Albert rewrites Ch5–6 later.

## 1. Form (APA 7) – no issues

- 47 citations to 26 sources, all keys in `references.bib`.
- No page numbers on paraphrases; no direct quotes without page numbers (the four quotation marks in 5.6, 6.2 and 6.4 are terms, not quotes).
- No "In X's case" / "[@x] stated" forms; no hand-typed author–date citations.

## 2. Paraphrase accuracy – 39 citing sentences, all in Ch5

35 sentences match the source. Four need attention:

| # | Where | Current text | Problem | Suggestion |
|---|---|---|---|---|
| 1 | 5.2 | "Many employees are unsure whether approval is needed at all [@silic2025shadowai]" | Overstated. The survey asked 140 **IT professionals and executives**, not employees in general; the mean awareness of an approval requirement was 4.4 on a 1–7 scale (pp. 7–8), i.e. the middle of the scale, not "unsure … at all". | "In one survey, IT professionals and executives rated their awareness of an approval requirement only near the middle of a seven-point scale [@silic2025shadowai], …" |
| 2 | 5.3 | "Data governance research leaves the point at which users begin to feel constrained undefined [@abraham2019datagovframework]" | Wrong source for the claim. Abraham et al. warn that over-governance may motivate users to bypass policies (p. 435) but say nothing about the point being undefined. The undefined "inflection point" is Tallon et al. (p. 168): it cannot be found without speaking to users. | "Data governance research warns that over-governance may push users to bypass policies [@abraham2019datagovframework], but the point at which users begin to feel constrained stays undefined, because the interviews involved executives rather than users [@tallon2013informationartifact]." |
| 3 | 5.6 | "The critical incident technique has been criticised as open to recall bias [@gremler2004cit]." | Not verified. The source note says the recall-bias passages (pp. 67, 78) "were not checked and are not used". | Check pp. 67 and 78 of Gremler (2004) in the PDF. If the point is there, keep the sentence; if not, cite a source that makes it or remove the citation. |
| 4 | 5.4 | "users' feedback adjusted the applications and the thresholds at which they flagged cases [@asatiani2020blackbox]" | Partly mixed. The reviews adjusted the applications from user and data-scientist feedback (p. 275); changing a model's threshold was something team leaders could do in the "control tower" (p. 273), not a result of the feedback. | "…users' feedback adjusted the applications, and team leaders could mute a model or change its threshold [@asatiani2020blackbox], but nothing …" |

Note (no change needed): 5.4 cites @morrison2023voicesilence for the effect of explanations on later voice; Morrison reports this from King et al. (2019). Citing the review is correct; name King et al. only if you want the original study.

## 3. Ch6 – paraphrases without a citation

Ch6 has no citations. These sentences paraphrase a source and give only a section reference; APA asks for the citation each time a source is paraphrased:

| Where | Sentence | Add |
|---|---|---|
| 6.2 | "the route that the literature prescribes existed, but it was rarely travelled to its end" | [@abraham2019datagovframework; @responsibleaigovreview] (escalation route, employees raising concerns) |
| 6.2 | "this is what the typology mainly adds" | [@tallon2013informationartifact] at first mention of the typology in Ch6 |
| 6.2 | "Sensemaking added the order of events" | [@weick2005organizing] |
| 6.2 | "an account of governance from the receiving end, which the literature names as missing" | [@birkstedt2023themesgaps] |
| 6.3 | "Voice research suggests that an explanation makes later voice more likely …" | [@morrison2023voicesilence] |
| 6.4 | "consistent with issue selling but cannot show it" | [@dutton1993issueselling] |

## 4. Applied (2026-12-21, Albert: "Apply citation fixes")

- Section 2: fixes 1 (Silic), 2 (Abraham/Tallon; the following clause now starts "In addition, the shadow IT literature …") and 4 (Asatiani) applied as suggested.
- Fix 3 (Gremler) not changed: it needs the PDF. A hidden reminder (`<!-- CHECK … -->`, not shown in the built document) sits after the sentence in 5.6.
- Section 3: all six Ch6 citations added.
- Checked with pandoc + citeproc (APA): all new citations render, e.g. "(Abraham et al., 2019; Papagiannidis et al., 2025)", "(Dutton & Ashford, 1993)".
- Fix 3 (Gremler), Albert's decision: citation removed. Without a source, "has been criticised" would attribute the view to unnamed critics, so the sentence now states the point as the author's own: "The critical incident technique relies on recall, so it is open to recall bias." The hidden reminder was removed. Gremler (2004) stays in the reference list (cited in 3.3).
