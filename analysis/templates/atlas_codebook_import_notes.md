# Notes for `atlas_codebook_import_v1.xlsx`

**Moved here Dec 1, 2026:** ATLAS.ti 26 imported the notes worksheet as codes (9 extra codes). The import file now has one worksheet only (`codebook_import`, 34 codes).

| Item | Note |
|---|---|
| Format | Sheet 'codebook_import': column 1 code name, column 2 comment, column 3+ code groups; headers optional (turn on 'My data contains headers'). Source: https://manuals.atlasti.com/Win/en/manual/Codes/CodeImportExportCodeList.html |
| Menu path | Import & Export tab > Codebook > Import from Excel (also Code Manager > Tools). |
| [CHECK: ATLAS.ti 26] | Does the import read only the first worksheet? If it reports an error, save a copy without this sheet and import the copy. |
| [CHECK: ATLAS.ti 26] | The manual says codes that share a prefix are imported as subcodes (example uses 'benefit: creative'). These names use '_' and no colon, so they should import as flat codes. Check after import. |
| INDUCTIVE group | An empty code group cannot be made by import (a group needs a member). Create the empty code group INDUCTIVE by hand in the Code Manager after import. |
| Code groups | SPINE_STR_PRO_REL, PHASES, SQ1_DOWNWARD, SQ2_UPWARD, MAIN_ENCOUNTER (import); INDUCTIVE (by hand). INC_FORK_* is in SQ1 and SQ2 (the fork joins both). INC_PRERULE_* is in MAIN_ENCOUNTER: protocol §0 maps C1a to the main question. GOVERNED_OBJECT and the four OBJ_* codes were removed Dec 1, 2026 (Albert): Luna et al.'s constituents describe the AI-system lifecycle, outside the scope in 1.5; 3.4 does not use them. |
| Kept as attributes (not codes) | Incident type; Dating confidence; Answer shape; Route upward known. Reasons: incident type and answer shape describe a whole incident, not a segment; dating confidence is a rating of the account; route known is one value per case (with one participant per organisation, the 'corroborated by another informant' part no longer applies). See case_attributes_v1.xlsx. |
| No inductive codes | Inductive codes are added during coding and logged in codebook_v0.md §F and §H. |
| Definitions | From codebook_v0.md §C (verbatim) and protocol v1.0 (§B items). No new definitions, except SQ2_DIST levels made generic on Dec 1, 2026 (0 none, 1 peer, 2 manager, 3 specialist function, 4 rule owner; Albert), replacing the depth-case levels local BI and regional. 35 codes in 5 imported groups (Dec 2: + INC_SOURCE_announcement; C1–C7 rules added to the comments). |
| Result Dec 1, 2026 | ATLAS.ti 26 reads **all** worksheets of the import file (the [CHECK] above is answered: yes). Codes with `_` and no colon import as flat codes. |
