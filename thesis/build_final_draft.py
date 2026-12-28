"""Assemble the thesis final draft from chapters/ch1-ch6 section files.

Run from the repository root:  python thesis/build_final_draft.py
Then (optional) make a Word file with APA 7 references:
  pandoc thesis/final_draft_v5.1_2026-12-28.md --citeproc \
    --bibliography literature/references.bib --csl thesis/apa.csl \
    --resource-path thesis -o thesis/final_draft_v5.1_2026-12-28.docx
"""
import glob, re, os

OUT = "thesis/final_draft_v5.1_2026-12-28.md"
TITLES = {1: "Introduction", 2: "Literature review", 3: "Method",
          4: "Findings", 5: "Discussion", 6: "Conclusion"}
# Figures are created by the author with chapters/figures/code/make_figures.py
FIGS = {
    "(Figure 2.1)": ("Figure 2.1. The path a rule is assumed to take, as followed in this chapter",
                     "../chapters/figures/fig2_1_rule_path.png"),
    "(Figure 2.2)": ("Figure 2.2. Governance sources by what they report about how staff below the rule-setting level receive AI governance (n = 36; screening method in Section 3.7)",
                     "../chapters/figures/fig2_2_screening.png"),
}
NOTE = "*Note.* Created by the author in Python (matplotlib)."

parts = ["---",
         "title: \"Governance Seen from Below: How BI Practitioners Encounter, Interpret and Act on Their Organisations' Rules for Generative AI\"",
         "author: \"Yu-Shu (Albert) Liu\"",
         "subtitle: \"Master's thesis, MSc Business Analytics, Aalto University – Final draft v5.1 (28 December 2026)\"",
         "lang: en-GB",
         "---", ""]
for ch in range(1, 7):
    parts.append(f"# Chapter {ch} {TITLES[ch]}\n")
    for f in sorted(glob.glob(f"chapters/ch{ch}/{ch}.[0-9]_*.md")):
        t = open(f, encoding="utf-8").read()
        t = re.sub(r"<!--.*?-->\s*", "", t, flags=re.S).strip()
        out = []
        for para in t.split("\n\n"):
            out.append(para)
            for key, (cap, path) in FIGS.items():
                if key in para:
                    out.append(f"![{cap}]({path})")
                    out.append(NOTE)
        parts.append("\n\n".join(out) + "\n")
parts.append("# References\n\n::: {#refs}\n:::\n")
for f in sorted(glob.glob("chapters/appendices/[C-Z]_*.md")):  # A and B are in the Word template
    parts.append(re.sub(r"<!--.*?-->\s*", "", open(f, encoding="utf-8").read(), flags=re.S).strip() + "\n")
os.makedirs("thesis", exist_ok=True)
open(OUT, "w", encoding="utf-8").write("\n".join(parts))
print("written", OUT)
