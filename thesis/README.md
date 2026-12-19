# Thesis final draft

**Current version:** `final_draft_v1_2026-12-19_Aalto.docx` – the final draft in the Aalto Word template (19 December 2026). Also: `final_draft_v1_2026-12-19.md` (source) and a plain pandoc `.docx`.

## What it contains
- Chapters 1–6 from `chapters/ch1`–`ch6`. Those section files hold the accepted text of the six Google Docs ("Ch1 rewrite (Albert)", "Ch2 rewrite (Albert)", "Ch3 revised" … "Ch6 revised") after the supervisor citation check and the academic wording pass. Grey plan lines, "✎ Write" markers and source cards are left out.
- APA 7 in-text citations and a reference list, made by pandoc from `literature/references.bib` with `apa.csl`.
- Figures 2.1 and 2.2 as links to `chapters/figures/*.png`, with the AI-use note under each figure.

## Aalto template version
- The template is `template/Governance_Seen_from_Below_Aalto_template.docx` (your file). `build_aalto_docx.py` keeps the cover, abstract page, preface, AI statement, abbreviations, table of contents and appendices. It replaces Chapters 1–6 and the references with the final draft and uses the template's own styles and table formats.
- One sentence is added to the AI statement: "I created Figures 2.1 and 2.2 myself by running that Python code; no AI tool generated the figure images."
- The template's figure images were removed (AI-made). The final text no longer refers to Figures 4.1 and 4.2 or Table 5.2, so they are not in this version.
- In Word, accept "update fields" when asked, so that the table of contents and page numbers refresh.

## How to rebuild
Run these from the repository root:
1. `python thesis/build_final_draft.py`
2. `pandoc thesis/final_draft_v1_2026-12-19.md --citeproc --bibliography literature/references.bib --csl thesis/apa.csl --resource-path thesis -o thesis/final_draft_v1_2026-12-19.docx`

## Open items before submission
0. **Front matter dates and counts.** The abstract page still says Date 08.12.2026 and 79 pages, and the preface is dated 08.12.2026. The LibreOffice render of the new file has 90 pages in total, so the number may need to change. Check that it follows the Aalto counting rule. Check the abstract against the final text.
1. **Figures.** Run `chapters/figures/code/make_figures.py` yourself, put the two PNG files in `chapters/figures/`, then rebuild. Until then the Word file shows only the figure captions.
2. **Figure captions.** The captions for Figures 2.1 and 2.2 in `build_final_draft.py` are short placeholders. Check them and change them to your own wording.
3. **AI disclosure (Aalto).** Section 3.7 has the sentence on the figure code. It does not yet have the general sentence on how Claude was used (planning, language editing, verification). Add it in your own words, in the Doc and in `chapters/ch3/3.7_literature_review_method.md`.
4. **Ch1 Google Doc.** The Doc still shows the last tracked suggestions as open. The export used the accepted text. Accept them in the Doc as well, so the Doc and the repo match.
5. **Tables from earlier drafts.** Tables 1.1, 2.1, 2.2, 3.2 and 3.3 are not in the current chapter text. Add them back only if you still want them.
6. **Front matter.** The abstract, acknowledgements, table of contents and appendices are not part of this build.

## Version 1.1 (19 December 2026)
- `final_draft_v1.1_2026-12-19_Aalto.docx` = Albert's own Word edits of v1, plus correct page numbers in the table of contents (70 entries).
- The page numbers come from a PDF render with the real fonts (Georgia, Arial, Times New Roman) installed. The document has 80 pages.
- Only the cached TOC page numbers changed. The TOC links (bookmarks) are intact, so in Word, right-click the TOC → Update Field → "Update page numbers only" also works after later edits.
- Synced to the repo on 19 December 2026: 2.4 and 3.6 lists as plain paragraphs; 6.4 split into paragraphs without "First/Second/Third/Fourth"; figure note shortened to "Created by the author in Python (matplotlib)."; Albert's figure images saved as `chapters/figures/fig2_1_rule_path.png` and `fig2_2_screening.png`; the v1.1 file (with Albert's edited AI statement) is now the template copy used by `build_aalto_docx.py`. A rebuild reproduces v1.1 text; layout differences: the Figure 2.2 note is a separate line, and the first paragraph after the 6.4 opening uses the indented style.
