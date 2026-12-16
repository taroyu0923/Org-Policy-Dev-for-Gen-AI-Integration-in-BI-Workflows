# Sub-agent prompt — Chapter 3 closing pass (markers after analysis)

**Created:** Dec 2, 2026 (orchestration session). Model: Claude Sonnet 5.5 (marker filling and small edits; switch to Opus 5.5 only if a paragraph needs rewriting).
**Run when:** coding passes 1–2 are done for all cases, the consistency checks are done, and Albert has filled the FACTS block below (target Dec 8–9).

```
Task: close the open markers in Chapter 3 of my master's thesis from the facts I give
below. Gate 1: marker table + paragraph plan → STOP for my approval. Gate 2: edits.
Gate 3: checks.

Folder: D:\Master\Org-Policy-Dev-for-Gen-AI-Integration-in-BI-Workflows (request access
once). Talk with me in ASD-STE100 Simplified Technical English. Thesis prose follows
planning/writing_style_albert.md.

HARD RULES
- Never open interviews/, any transcript folder, OneDrive, or any filled template or memo.
  Use only the FACTS block. If a fact is missing, keep the marker.
- Do not change any quote, citation key or page. No new citations unless I approve.
- No organisation names; cases are Case 1–7 only.
- Paragraph plan approved by me before any edit. CRLF; python read-modify-write;
  git --no-optional-locks; never commit or push.

READ FIRST: chapters/ch3/README.md (open-marker list), chapters/ch3/3.1–3.7,
planning/Pipeline_State.md (Nov 18 – Dec 2 sections), analysis/templates/codebook_v0.md
§H (change log), planning/writing_style_albert.md.

FACTS (Albert fills; write "unknown" if not known)
- Interviews analysed: [7 / 6 + reason]
- Claude client and model used with ATLAS.ti MCP: [e.g. Claude Code, Claude Sonnet 5.5]
- Re-coding: [n] transcripts re-coded after [interval]; outcome in one line: [...]
- Supervisor review: [n] anonymised coded excerpts; outcome in one line: [...]
- Member checking: summaries offered to [n]; accepted [n]; corrections returned [n]
- Interview-protocol items not asked in every interview (e.g. C1a, E3a): [which, in how many]
- Codebook changes during coding (from §H): [e.g. OBJ codes removed; generic SQ2 levels;
  INC_SOURCE_announcement added; n inductive codes added]
- AI use log at the end: [n] uses; tools [...]; purposes [...]; any de-identification failure [none / ...]
- De-identified copies moved to OneDrive: [yes, date / no]
- Deletion of recordings and identifiable transcripts: [planned date / done]
- 3.2 adequacy sentence in my own words: [...]

GATE 1 — Marker table (STOP)
For every [PENDING]/[FILL]/[CHECK] in 3.1–3.7: section, paragraph, marker, proposed
replacement text (or "keep"), and the FACT it rests on. Flag any sentence that the facts
make untrue (for example a claim that every probe was asked). Add at most one sentence per
change; give the word-count effect. Wait for "approve".

GATE 2 — Edits
Apply only the approved rows. Update each file's HTML version comment.

GATE 3 — Checks
Quotes, keys and pages unchanged (diff list); markers left, with reasons; prose word
count per section and total; update chapters/ch3/README.md; git diff file list:
git --no-optional-locks diff --ignore-cr-at-eol --numstat | awk '$1!=0||$2!=0'
```
