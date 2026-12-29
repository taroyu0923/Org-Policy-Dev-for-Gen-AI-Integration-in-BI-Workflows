---
name: thesis-editing
description: Albert's editing process for the thesis "Governance Seen from Below" – use whenever editing, checking or rewriting a chapter, a Google Doc rewrite or the chapter files (grammar, academic wording, CLUESS, CGPS, paragraph patterns, sentence variety, APA 7, quotes, building the Word file).
---

# Thesis editing process (Albert's rules)

Agreed with Albert between 18 and 21 December 2026. The working log is `planning/ch3-6_feedback_response_2026-12-18.md`.

## 1. Non-negotiable rules

1. **Participant quotes are Albert's own translations.** Never change their words. Formatting is allowed: APA quote form, removing the outer quotation marks of block quotes, ellipsis spacing.
2. **Keep Albert's sentence structure** unless there is a real language or content error. Edit at the smallest unit that fixes the error. Never rewrite a sentence for style alone. Restructuring is a *comment*, not an edit.
   - **Active voice (Albert's tone).** A grammar fix must not turn Albert's active sentence into a passive. Where his sentence has an actor or an active verb (even a wrong one), keep it active and keep the actor as subject ("participants read X as Y", not "X was read as Y"; "I discuss", not "are discussed"; "the probe did not ask" → "I did not ask the probe", not "the probe was not asked"). Do not choose a passive yourself when the active is possible. Where his own sentence is passive (a correct passive, or a reduced passive that only needs "was/were"), keep it as it is and give no active option, in the Doc or in chat. The required term "escalated" is no reason for a passive: name who escalated ("whether the participant escalated it").
   - **Check before sending:** count passive forms in his sentence and in the suggestion; if the suggestion has more, rewrite it in the active.
   - **Light edits only (29 Dec 2026).** Keep his words, structure and sentence order. No synonyms for correct words; no merging, splitting or reordering when a smaller fix works. Wrong or unclear facts: ask, do not rewrite. Test each suggestion before sending: "Is this a grammar error?" If not, leave it out.
3. **A word count is never a reason to edit.** Do not cut, add or change words of Albert's paragraphs to reach a length. Word targets may stay in the rewrite plans as guidance for Albert. They are never a reason to change his text. If an earlier edit shortened his wording beyond the error, restore his wording and fix only the error.
4. **Grammar and wording go into tracked suggestions** (Google Docs SUGGEST mode). **Structure and content questions go into comments.** Plan lines (9 pt grey) and the repository files may be edited directly.
5. **Run-in case titles in Ch4** ("Role and how the rules arrived", "Incidents, the fork and the working rule", "Escalation and what could be seen") are not edited. Bold must not extend beyond them (set `bold:false` on every inserted run).
6. **Language and terms.** Use British spelling. Write "the participant", never he or she. Use "I" for the researcher, not "we". Use "escalated", never "went up". Use the defined terms (use, own incident, fork, working rule, ruling, intermediary) as defined in 1.4, 2.4, 3.3 and 4.1.
7. **Plan before action** for format or structure changes that affect many places. Ask before reversing an earlier decision of Albert's.
8. **AI cannot be an author** (Aalto policy). Disclose AI use. Figures are made by Albert's own run of the Python code.

9. **Author's tone (28 December 2026).** Take Ch4–Ch6 as the reference. Complex sentences are fine, but do not put several "that", "what", "how", "whose" or "whether" clauses in one sentence (three or more is too heavy: split it, or use a noun). Do not balance or restructure his lists with "and". Keep academic wording.

## 2. Edit order for a section

1. Read the Doc and take Albert's text only: exclude 9 pt plan lines, ✎ lines and suggested deletions.
2. **CGPS:** Capitalisation, Grammar, Punctuation, Spelling. Fix these with minimal tracked edits.
3. **Academic wording:** use "the interviews show" or "the analysis shows" (findings), not "claim" or "state"; keep "claim" for authorial claims and Chapter 2 claims. Remove informal phrases.
4. **CLUESS:** add each finding as a comment, labelled with the criterion.
   - **C**oherence: logical order, linkers that fit, terms used consistently, no "First" without a "Second".
   - **L**anguage: register, precision, no idioms, defined terms.
   - **U**nity: one job per paragraph.
   - **E**mphasis: the claim or critical point comes first, and your own point outweighs the contrast.
   - **S**upport: every claim backed by the coded data or a source. Check counts, cases and quotes against the data.
   - **S**entences: complete sentences, a mix of lengths and types, no choppy runs.
5. **Citation check (APA 7):**
   - page numbers only with direct quotes;
   - narrative citation `@key` when the author is named in the sentence, parenthetical `[@key]` otherwise;
   - after a narrative citation, give only "(p. N)" after the quote;
   - no "In X's case" and no "[@x] stated";
   - every paraphrase checked against the source note (`literature/notes/`) or source card;
   - every paraphrase cited each time, not only by a section reference.
6. **Humanizer check** of any wording Claude suggests.
7. Verify on a fresh read:
   - the accepted view equals the corrected text;
   - no inserted run is bold;
   - the titles are unchanged;
   - quotes are unchanged.

   Then log the round, commit and push.

## 3. Paragraph patterns (one per paragraph; not the same pattern more than twice in a row)

| Code | Pattern | Shape |
|---|---|---|
| THM | theme claim | claim → count ("5 of 6 cases") → cases → example |
| CLM | claim from Chapter 2 | what Chapter 2 said → what the cases show → verdict (confirmed / mixed / not addressed, never "refuted") |
| CAS | case account | context → event → outcome (4.2) |
| CEX | case examples | point → case-by-case examples |
| CON | contrast | contrast + evidence |
| CAU | reason first | reason or condition → consequence |
| QTE | quotation | lead-in sentence → quote → one sentence on what it shows |
| LST | announced list | sentence announcing n items → the items |
| DEF | definition | term → definition → scope |
| ARG | own argument | "In my view" / "I argue": at most once per section |

## 4. Sentence and paragraph variety

- **Open each paragraph with a topic sentence or critical point**, as in Albert's Ch4: "The interviews show that …", "The analysis also shows that …", "Rather than stopping use, the rules shaped its form."
- **"First / Second / Third / Finally"** only where a sentence announces the list (now 5.6 and 6.2). Never as openers in every paragraph. No "To sum up".
- **Mix sentence types.** Use simple, compound, complex and compound-complex sentences. Put a reason or condition first in about one sentence in four. Avoid three sentences in a row of similar length.
- **Vary openers.** No more than about a third of sentences should start with "The" or "In". Open some sentences with the case as subject ("Case 2 shows …").
- Measure with `tone.py`: mean length, CV, short and long shares, types, openers, hedges, "I"/"we", passive. The results are in `planning/sentence_variety_and_tone_by_chapter_2026-12-21.md`. Report variety findings as recommendations only.
- **Combine paragraphs** when they are short and serve the same job: a section's closing summary, a one-line introduction, or an announcement plus its first item. Merging changes no words except a linker.

## 5. APA format in the Word file (`thesis/build_aalto_docx.py`)

- Titles and subtitles: 12 pt before and after. Table captions: 12 pt before.
- Quotes of 40 words or more: block quotation (`> ` in Markdown, style "Block quotation"):
  - the whole block indented 1.27 cm;
  - no quotation marks;
  - "(Case n)" after the final punctuation.

  The paragraph after a quote continues without an indent (`::: noindent`) when it carries on the same point.
- Quotes under 40 words run in the sentence: “…” (Case n).
- Bulleted lists for unordered items: lead-in sentence ending with a colon, lowercase phrase items, no bold, hanging indent.
- Build steps:
  1. `python thesis/build_final_draft.py`
  2. `pandoc … -t json`
  3. `build_aalto_docx.py` (adds the `_Toc` bookmarks to the headings)
  4. `python thesis/update_toc_pages.py` (page numbers from a LibreOffice render)

  Check the table of contents against the render.

## 6. Sync

- The Google Doc is the master while Albert writes. Sync to `chapters/` only after all suggestions are resolved.
- Check every Doc paragraph verbatim against the Markdown.
- Rebuild the final draft and update the thesis README.
