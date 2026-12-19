# Figure code – Figures 2.1 and 2.2

**Author of the figures:** Yu-Shu (Albert) Liu.

**AI-use statement.** An AI assistant (Claude, Anthropic) helped me to write the
plotting code in `make_figures.py`. The AI tool did not create the figure images.
I created the figures myself by running the code on my own computer. The content
of the figures comes from my own work: the structure of Chapter 2 (Figure 2.1)
and my screening of 36 governance sources under rule R1 (Figure 2.2, Section 3.7).
Under Aalto University guidance, an AI tool cannot be an author, and its use must
be disclosed. This file and the code header are that disclosure for the figures.

## How to create the figures

1. Install Python 3 and matplotlib: `pip install matplotlib`
2. Open a terminal in this folder (`chapters/figures/code/`).
3. Run: `python make_figures.py`
4. The script saves `fig2_1_rule_path.png/.pdf` and `fig2_2_screening.png/.pdf`
   in this folder. Move them to `chapters/figures/` and insert them in the thesis.

To change a label, a colour or a count, edit the clearly marked lists at the
top of each function and run the script again.

## Data for Figure 2.2 (rule R1, n = 36)

| Category | Count | Sources |
|---|---|---|
| Documented absence | 28 | – |
| Contested (information governance, executive-reported) | 1 | A12 |
| Partial data | 2 | A9, C10 |
| Substantive or positive data | 5 | B6, B9, D4, D5, D7 |

"No account of staff reception" = 28 (absence) or 29 (absence + contested) = 78–81%.

## Suggested note under each figure in the thesis

> *Note.* Created by the author in Python (matplotlib). An AI assistant was used
> to help write the plotting code.

## Suggested sentence for the AI-use disclosure (Section 3.7)

> Figures 2.1 and 2.2 were created by the author in Python; an AI assistant
> helped to write the plotting code, and the figure content is the author's own.
