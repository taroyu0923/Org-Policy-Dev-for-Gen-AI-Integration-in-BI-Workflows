# Thesis final draft

**Current version:** `final_draft_v8.1_2026-12-29_Aalto.docx` – the final draft in the Aalto Word template (29 December 2026). Also: `final_draft_v8.1_2026-12-29.md` (source) and a plain pandoc `.docx`. Earlier versions: v1 and v1.1 (19 December), v2 and v3 (21 December), v4 and v4.1 (27 December), v5, v5.1 and v6 (28 December), v7 and v8 (29 December).

## What it contains
- Chapters 1–6 from `chapters/ch1`–`ch6`. Those section files hold the accepted text of the six Google Docs ("Ch1 rewrite (Albert)", "Ch2 rewrite (Albert)", "Ch3 revised" … "Ch6 revised") after the supervisor citation check and the academic wording pass. Grey plan lines, "✎ Write" markers and source cards are left out.
- APA 7 in-text citations and a reference list, made by pandoc from `literature/references.bib` with `apa.csl`.
- Figures 2.1 and 2.2 as links to `chapters/figures/*.png`, with the AI-use note under each figure.

## Aalto template version
- The template is `template/Governance_Seen_from_Below_Aalto_template.docx` (your file). `build_aalto_docx.py` keeps the cover, abstract page, preface, AI statement, abbreviations, table of contents and appendices. It replaces Chapters 1–6 and the references with the final draft and uses the template's own styles and table formats.
- One sentence is added to the AI statement: "I created Figures 2.1 and 2.2 myself by running that Python code; no AI tool generated the figure images."
- The template's figure images were removed (AI-made). The final text no longer refers to Figures 4.1 and 4.2 or Table 5.2, so they are not in this version.
- The table of contents opens with the correct page numbers. After later edits in Word: click the table of contents → Update Table → "Update page numbers only".

## How to rebuild
Run from the repository root: `sh thesis/build_all.sh` (Markdown, citations, Aalto template, contents page numbers, plain Word file). The version name is set in `build_final_draft.py`.

## Open items before submission
0. **Front matter dates and counts.** The abstract page still says Date 08.12.2026 and 79 pages, the preface is dated 08.12.2026 and the AI statement gives access dates until 08.12.2026. v8.1 has 83 pages in a LibreOffice render. Check that the page number follows the Aalto counting rule.
0b. **Anonymity.** The preface names four former employers and says that colleagues took part as interviewees. Section 3.6 promises that organisations stay anonymous. The author decides.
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

## Version 2 (21 December 2026)
- `final_draft_v2_2026-12-21_Aalto.docx`, built from the template (= v1.1 with Albert's Word edits) and the current `chapters/`.
- Changes since v1.1: Ch4 = Albert's rewrite (Google Doc "Ch4 rewrite (Albert)"), Tables 4.1–4.3 kept, Table 4.3 rows renumbered to the decided themes (1; 2; 3a; 3b); Ch5 openers "Theme 1/2/3"; Ch5–6 citation fixes (Silic, Abraham/Tallon, Asatiani; six Ch6 citations; Gremler citation removed); Ch1–Ch3 redo edits that Albert accepted in the Docs (Ch1 16, Ch2 4, Ch3 14).
- Titles and subtitles: one line (12 pt) before and after; table captions 12 pt before; Ch4 quotes of 40+ words as APA block quotations (style "Block quotation": whole block indented 1.27 cm, no quotation marks, 6 pt before and after); paragraphs that continue the point after a quote start without indent (`::: noindent` in the chapter files). Bulleted lists (3.6 consent form topics and permissions; Ch1 research questions) with a hanging indent: bullet at 0.63 cm, text at 1.27 cm, lowercase phrase items (APA 7, 6.52). All set in `build_aalto_docx.py`. The TOC page numbers were checked against a fresh render: all 70 entries point to the page of their heading. Each built heading carries the `_Toc` bookmark that its TOC entry refers to (47 added by the build; the front matter and appendices keep the template's), so "Update Table" in Word now gives the real pages; Word is no longer asked to refresh fields on opening. 81 pages (LibreOffice render with the real fonts). Table of contents: 70 entries, page numbers taken from that render; 12 entries changed (for example 1.5 → 12, 4.3 → 44, 5.6 → 62). In Word, "Update page numbers only" keeps them in step after later edits.
- Rebuild: `python thesis/build_final_draft.py`, then pandoc to `-t json`, then `build_aalto_docx.py` with the template, as above but with the v2 file names; then `python thesis/update_toc_pages.py <built>.docx thesis/final_draft_v2_2026-12-21_Aalto.docx` for the TOC page numbers.

## Version 3 (21 December 2026)
- `final_draft_v3_2026-12-21_Aalto.docx` = v2 plus the Ch5–Ch6 structure changes: paragraphs open with a topic sentence or critical point; "First/Second/…" only in announced lists (5.6, 6.2); no "To sum up"; ten short paragraphs merged (5.1 answers; closings of 5.2–5.4; 5.5 intro; 5.6 announcement; 6.2 intro; 6.4 intro and "Studies over time" + "Research could examine").
- Also in v3: TOC bookmarks on every heading (Word "Update Table" works), APA block quotes, bulleted lists in 3.6, heading and caption spacing. 81 pages; TOC page numbers from a render, checked 70/70.
- `final_draft_v2_2026-12-21_Aalto.docx` is kept as it was before these Ch5–Ch6 changes.
- The editing process is stored as a project skill: `.claude/skills/thesis-editing/SKILL.md`.

## Version 4 (27 December 2026)
- `final_draft_v4_2026-12-27_Aalto.docx`: Chapters 1–6 synced from the six Google Docs (all suggestions resolved; every Doc paragraph checked verbatim against `chapters/`). Ch5 and Ch6 are now the author's own rewrites. Tables 3.1, 4.1–4.3 and 5.1 included.
- Build changes: narrative citations use "and" (32 places); table rows stay on one page, header rows repeat.
- 81 pages (LibreOffice render); 70 table of contents entries updated from that render, the 44 numbered headings checked.

## Version 4.1 (27 December 2026)
- `final_draft_v4.1_2026-12-27_Aalto.docx` = v4 plus the corrected sentence on the AI tasks in Section 3.6 (author's edit). No other text change; 81 pages.

## Version 5 (28 December 2026)
- `final_draft_v5_2026-12-28_Aalto.docx`: Chapters 1–3 synced again after the author's tone edit and the language check; Chapters 4–6 unchanged since v4.1. All Doc paragraphs checked verbatim against `chapters/`; 47 references, none lost; 80 pages; table of contents updated.

## Version 5.1 (28 December 2026)
- Appendix C added: `chapters/appendices/C_governance_sources.md`, Table C.1 with the 36 governance sources and their verdicts (from `planning/s3_section11_spotcheck_2026-10-01.md`, section 7). Section 3.7 refers to it. 14 sources are new in the reference list (47 → 61).
- Figure 2.2: the code now has the counts of the final screening log (4 partial, 3 substantive); the image changes when the author runs the code again.

## Version 6 (28 December 2026)
- `final_draft_v6_2026-12-28_Aalto.docx`: Chapter 3 = the author's own rewrite (Google Doc, all suggestions resolved); the other chapters are unchanged since v5.1. Appendices A, B and C are now mentioned in the text (3.3, 3.6, 3.7). 60 references (Braun and Clarke 2006 is no longer cited); 84 pages.

## Version 7 (29 December 2026)
- `final_draft_v7_2026-12-29_Aalto.docx`: Chapters 1–6 synced after the author's last edits and the whole-thesis check; no pending suggestions. 82 pages, 60 references, contents page numbers checked.
- Still open: new images for Figures 2.1 and 2.2 (the author runs `make_figures.py`); front matter (dates, page number, employer names, AI statement).

## Version 8 (29 December 2026)
- `final_draft_v8_2026-12-29_Aalto.docx`: author's rewrite of 2.3 and of nine paragraphs in 3.1–3.3, corrected facts in 3.7 (seven search passes, 15 of 15 targets), wording changes in all chapters. 83 pages, 60 references, contents page numbers checked.
- Still open: new images for Figures 2.1 and 2.2; front matter.
- v8.1 (29 December): two sentences corrected (1.1 and 3.2). 83 pages.
