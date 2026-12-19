# Thesis final draft

**Current version:** `final_draft_v1_2026-12-19.md` (+ `.docx`), built on 19 December 2026.

## What it contains
- Chapters 1–6 from `chapters/ch1`–`ch6`. Those section files hold the accepted text of the six Google Docs ("Ch1 rewrite (Albert)", "Ch2 rewrite (Albert)", "Ch3 revised" … "Ch6 revised") after the supervisor citation check and the academic wording pass. Grey plan lines, "✎ Write" markers and source cards are left out.
- APA 7 in-text citations and a reference list, made by pandoc from `literature/references.bib` with `apa.csl`.
- Figures 2.1 and 2.2 as links to `chapters/figures/*.png`, with the AI-use note under each figure.

## How to rebuild
Run these from the repository root:
1. `python thesis/build_final_draft.py`
2. `pandoc thesis/final_draft_v1_2026-12-19.md --citeproc --bibliography literature/references.bib --csl thesis/apa.csl --resource-path thesis -o thesis/final_draft_v1_2026-12-19.docx`

## Open items before submission
1. **Figures.** Run `chapters/figures/code/make_figures.py` yourself, put the two PNG files in `chapters/figures/`, then rebuild. Until then the Word file shows only the figure captions.
2. **Figure captions.** The captions for Figures 2.1 and 2.2 in `build_final_draft.py` are short placeholders. Check them and change them to your own wording.
3. **AI disclosure (Aalto).** Section 3.7 has the sentence on the figure code. It does not yet have the general sentence on how Claude was used (planning, language editing, verification). Add it in your own words, in the Doc and in `chapters/ch3/3.7_literature_review_method.md`.
4. **Ch1 Google Doc.** The Doc still shows the last tracked suggestions as open. The export used the accepted text. Accept them in the Doc as well, so the Doc and the repo match.
5. **Tables from earlier drafts.** Tables 1.1, 2.1, 2.2, 3.2 and 3.3 are not in the current chapter text. Add them back only if you still want them.
6. **Front matter.** The abstract, acknowledgements, table of contents and appendices are not part of this build.
