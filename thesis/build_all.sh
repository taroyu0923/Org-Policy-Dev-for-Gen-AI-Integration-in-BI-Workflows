#!/bin/sh
# Build the Word file from chapters/ (run from the repository root): sh thesis/build_all.sh
set -e
V=$(sed -n 's/^OUT = "thesis\/\(.*\)\.md"/\1/p' thesis/build_final_draft.py); T=$(mktemp -d)
python3 thesis/build_final_draft.py
pandoc "thesis/$V.md" --citeproc --bibliography literature/references.bib --csl thesis/apa.csl -t json -o "$T/a.json"
python3 thesis/apa_narrative_and.py "$T/a.json" "$T/b.json"
python3 thesis/build_aalto_docx.py thesis/template/Governance_Seen_from_Below_Aalto_template.docx "$T/b.json" "$T/built.docx" chapters/figures
python3 thesis/update_toc_pages.py "$T/built.docx" "thesis/${V}_Aalto.docx"
(cd thesis && pandoc -f json "$T/b.json" --resource-path . -o "$V.docx")
