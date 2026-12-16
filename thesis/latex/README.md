# Thesis — LaTeX version (Aalto common thesis template layout)

Built Dec 16, 2026 from `chapters/ch1`–`ch6` (Markdown) and `literature/references.bib`.
The Word version, built on the official Aalto template, is in `thesis/word/`.

## Compile

- **Locally (TeX Live or MiKTeX):** `latexmk -xelatex main.tex` (biber runs automatically). LuaLaTeX also works.
- **Overleaf:** upload this folder, then Menu > Compiler: **XeLaTeX**.

## Layout (taken from the Word template)

- A4. Main matter margins: top 3.7 cm, bottom 3.0 cm, left and right 3.4 cm. Cover and abstract: 2.5 / 2.0 cm.
- Body: Georgia 12 pt, line spacing 1.08, justified, first-line indent 0.53 cm (not after headings).
- Headings: Arial bold, 16 / 14 / 12 pt; chapters start on a new page.
- Fonts: Georgia and Arial if installed (Windows). Otherwise Gelasio and Liberation Sans (same metrics), otherwise TeX Gyre Termes and Heros (Overleaf). To force a serif font: `latexmk -xelatex -usepretex='\def\AaltoSerifFont{TeX Gyre Termes}' main.tex`.
- Page numbers centred in the footer, counted from the cover; none on the cover and copyright pages.
- Order: cover, copyright, abstract, table of contents, preface, AI statement, abbreviations, chapters 1–6, references (APA 7, biblatex-apa), appendices A–B.

## Fill in before submission

- `main.tex`, top block: author, programme, major, supervisor, advisor, date, number of pages, keywords (marked `[FILL]` / `[CHECK]`).
- `frontmatter.tex`: abstract, preface, statement on the use of AI.
- `appendices.tex`: interview protocol, consent form (generated from `chapters/appendices/*.md`).
- `details.tex`, `fm_abstract.tex`, `fm_preface.tex`, `fm_ai_statement.tex`: generated from `chapters/frontmatter/` (details.json, abstract.md, preface.md, ai_statement.md). Edit those sources, not the generated files.

## Files

| File | Content |
|---|---|
| `main.tex` | thesis details, packages, biblatex set-up, chapter order |
| `aaltostyle.sty` | page layout and typography from the Word template |
| `frontmatter.tex` | cover, copyright, abstract, TOC, preface, AI statement, abbreviations |
| `chapters/ch*.tex` | chapters, generated from the Markdown by pandoc (do not edit by hand) |
| `appendices.tex` | Appendix A (interview protocol v1.0) and Appendix B (consent form v1.1), generated |
| `references.bib` | copy of `literature/references.bib` (with `{vom Brocke}` fixed); biber ignores the internal `note` and `keywords` fields |
| `divstyles.lua` | pandoc filter for table captions, table notes and the research-question list |
| `figures/aalto-logo.png` | logo from the Word template header |
| `figures/fig*.png` | Figures 2.1, 2.2, 4.1 and 4.2 (copies of `chapters/figures/`; Figures 4.1–4.2 are made by `chapters/figures/make_fig4.py`) |

## Regenerate the chapters after a text change

1. Join the section files of each chapter in order, strip HTML comments, strip the typed section numbers from the headings (LaTeX numbers them), and add one `# Chapter title` line per chapter (Introduction, Literature review, Method, Findings, Discussion, Conclusion).
2. Change image paths `../figures/` to `figures/`; wrap image lines in `::: {custom-style="FigImage"}` and `Figure n.n. …` lines in `::: {custom-style="FigCaption"}`; wrap `Table n.n. …` lines in `::: {custom-style="TabCaption"}`, `Note. …` lines in `::: {custom-style="TabNote"}`, and the three research-question bullets in `::: {custom-style="RQItem"}`.
3. `pandoc thesis.md -t latex --biblatex --top-level-division=chapter --lua-filter divstyles.lua -o body_all.tex`, then split `body_all.tex` at each `\chapter` into `chapters/`.

The orchestration session can redo this in one step.
