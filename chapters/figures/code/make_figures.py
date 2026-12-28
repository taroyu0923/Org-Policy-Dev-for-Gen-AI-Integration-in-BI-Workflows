"""
make_figures.py - draws Figure 2.1 and Figure 2.2 of the thesis.

Author of the figures: Yu-Shu (Albert) Liu.
AI-use statement: an AI assistant (Claude, Anthropic) helped me to write
this plotting code. The content of the figures (the boxes, labels and the
counts) comes from my own literature review (Chapter 2, Section 3.7).
I check, run and edit this code myself, and I create the figures by
running it. No AI tool generated the figure images.

How to run (Python 3 with matplotlib installed):
    pip install matplotlib
    python make_figures.py
The script writes four files into the folder where it is run:
    fig2_1_rule_path.png, fig2_1_rule_path.pdf
    fig2_2_screening.png, fig2_2_screening.pdf
Use the PDF files in LaTeX (vector quality) and the PNG files in Word or
Google Docs.
"""

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

# ---------------------------------------------------------------------
# Common settings. Change colours or font size here.
# ---------------------------------------------------------------------
BLUE = "#2a78d6"        # step boxes and the "up" arrow
LIGHT_BLUE = "#e8f0fb"  # fill of the step boxes
GREY = "#555555"        # outlines and small text
LIGHT_GREY = "#f0efeb"  # fill of the top box
BAR_GREY = "#b8b7b2"    # "no account" bars in Figure 2.2

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["font.size"] = 10


def box(ax, x, y, w, h, edge, fill, dashed=False, lw=1.5):
    """Draw one rounded box with its lower-left corner at (x, y)."""
    ax.add_patch(FancyBboxPatch(
        (x, y), w, h,
        boxstyle="round,pad=0,rounding_size=0.12",
        edgecolor=edge, facecolor=fill, linewidth=lw,
        linestyle="--" if dashed else "-"))


def arrow(ax, x1, y1, x2, y2, colour="black", dashed=False):
    """Draw an arrow from (x1, y1) to (x2, y2)."""
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1),
                arrowprops=dict(arrowstyle="-|>", color=colour, lw=1.8,
                                linestyle="--" if dashed else "-"))


# ---------------------------------------------------------------------
# Figure 2.1 - the path that the literature assumes a rule takes
# ---------------------------------------------------------------------
def figure_2_1():
    # The five steps of Chapter 2: (section, title, explanation)
    steps = [
        ("2.1", "Rule\narrives", "documents, training,\ntool blocks, rulings"),
        ("2.2", "Practice may\ncome first", "use already under way;\nthe rule may be unclear"),
        ("2.3", "Ask or\nact now?", "the fork at an\nunclear case"),
        ("2.4", "Ruling or\nintermediary", "a working rule\ntakes shape"),
        ("2.5", "Is anything\nescalated?", "and what\ncomes back?"),
    ]

    fig, ax = plt.subplots(figsize=(10, 4.8))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 4.8)
    ax.axis("off")

    # Top box: the people who set the rules
    box(ax, 0.2, 4.0, 9.6, 0.5, GREY, LIGHT_GREY)
    ax.text(5.0, 4.25,
            "Rule-setters: the organisation's GenAI rules (shaped by regulation)",
            ha="center", va="center", fontsize=12, weight="bold")

    # The five step boxes in one row
    w, h, gap, y = 1.75, 1.5, 0.21, 1.95
    for i, (num, title, text) in enumerate(steps):
        x = 0.2 + i * (w + gap)
        last = (i == len(steps) - 1)
        box(ax, x, y, w, h, BLUE, "white" if last else LIGHT_BLUE, dashed=last)
        ax.text(x + w / 2, y + 1.3, num, ha="center", va="center",
                fontsize=12, weight="bold", color=BLUE)
        ax.text(x + w / 2, y + 0.85, title, ha="center", va="center",
                fontsize=11, weight="bold")
        ax.text(x + w / 2, y + 0.3, text, ha="center", va="center",
                fontsize=8.5, color=GREY)
        if not last:  # arrow to the next box
            arrow(ax, x + w + 0.02, y + h / 2, x + w + gap - 0.02, y + h / 2)

    # Arrow down from the rule-setters to step 2.1
    arrow(ax, 0.2 + w / 2, 3.97, 0.2 + w / 2, y + h + 0.02)
    ax.text(0.2 + w / 2 + 0.1, 3.7, "down", fontsize=10, color=GREY)

    # Dashed arrow up from step 2.5 to the rule-setters
    x_last = 0.2 + 4 * (w + gap) + w / 2
    arrow(ax, x_last, y + h + 0.02, x_last, 3.97, colour=BLUE, dashed=True)
    ax.text(x_last - 0.1, 3.7, "SQ2: up?", fontsize=10, color=BLUE, ha="right")

    ax.text(5.0, 1.7, "In BI practitioners' work (SQ1: downward)",
            ha="center", fontsize=10.5, style="italic", color=GREY)

    # Bottom box: Section 2.6
    box(ax, 0.2, 0.1, 9.6, 1.3, GREY, "white")
    ax.text(0.4, 1.15, "2.6  Two lenses and the gap", fontsize=11.5, weight="bold")
    lens_text = (
        "Typology: what governance reaches the practitioner "
        "(structural, procedural, relational).\n"
        "Sensemaking: how the practitioner reads it and acts on it; "
        "sensegiving: what is sent back up.\n"
        "The gap: the literature prescribes each step but has rarely asked "
        "the people at the receiving end.")
    ax.text(0.4, 0.55, lens_text, fontsize=9, color=GREY, va="center",
            linespacing=1.5)

    fig.tight_layout()
    fig.savefig("fig2_1_rule_path.png", dpi=300)
    fig.savefig("fig2_1_rule_path.pdf")
    plt.close(fig)


# ---------------------------------------------------------------------
# Figure 2.2 - screening of 36 governance sources (Section 3.7, rule R1)
# ---------------------------------------------------------------------
def figure_2_2():
    # Counts from my screening of 36 sources (rule R1); same as Table C.1.
    # Order: from top to bottom in the chart.
    labels = [
        "Documented absence",
        "Borderline (information governance,\nexecutive-reported)",
        "Partial data",
        "Substantive data",
    ]
    counts = [28, 1, 4, 3]
    assert sum(counts) == 36, "The counts must add up to 36 sources."

    fig, ax = plt.subplots(figsize=(9, 3.2))
    positions = list(range(len(labels)))[::-1]   # first label at the top

    colours = [BAR_GREY, "white", BLUE, BLUE]
    hatches = ["", "///", "", ""]
    for pos, n, colour, hatch in zip(positions, counts, colours, hatches):
        ax.barh(pos, n, height=0.5, color=colour, hatch=hatch,
                edgecolor=BAR_GREY if colour != BLUE else BLUE, linewidth=1.5)
        ax.text(n + 0.4, pos, str(n), va="center", fontsize=11)

    ax.set_yticks(positions)
    ax.set_yticklabels(labels)
    ax.set_xlim(0, 32)
    ax.set_xticks([0, 10, 20, 30])
    ax.set_xlabel("Number of governance sources (n = 36)", color=GREY)
    ax.set_title("No account of staff reception: 28 or 29 of 36 (78–81%)",
                 loc="left", fontsize=11, weight="bold")

    # Light vertical grid; no frame except the bottom axis
    ax.grid(axis="x", color="#e6e6e6")
    ax.set_axisbelow(True)
    for side in ["top", "right", "left"]:
        ax.spines[side].set_visible(False)
    ax.tick_params(axis="y", length=0)

    fig.tight_layout()
    fig.savefig("fig2_2_screening.png", dpi=300)
    fig.savefig("fig2_2_screening.pdf")
    plt.close(fig)


if __name__ == "__main__":
    figure_2_1()
    figure_2_2()
    print("Done: Figure 2.1 and Figure 2.2 saved.")
