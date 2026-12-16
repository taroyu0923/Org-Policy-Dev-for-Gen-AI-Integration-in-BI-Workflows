# Transcript processing brief v2 (lessons from P01)

## Why
The first transcript (P01) went through the clean-up and translation process. The run showed gaps in the v1 brief. This PR adds v2 and keeps v1 in the archive.

## What changed
- **New:** `planning/transcript_processing_prompt.md` v2.
  - Teams speaker labels and the meeting header are replaced automatically, not a stop.
  - Public third-party software names, company size, job roles and quarter-level timing may stay.
  - Three reference files in the transcript folder: wording card copy, term list, shared glossary.
  - A pre-check of file name, metadata and images before the text is read.
  - Rules for protocol notes, merged or split turns and missing timestamps; a fixed format for uncertain words.
  - The first report gives a check list for the Teams recording.
  - Step 4: apply the researcher's verified corrections. Step 5: finalise only after "approve".
  - The Chinese column is built from the clean file by script, so the two files stay identical.
- **Moved:** v1 to `planning/archive/transcript_processing_prompt_v1.md`.
- Already on `main` (commit 45d5bce): `interviews/transcripts/` is in `.gitignore`.

## Checks
- No transcript text, participant data or organisation names in the repo.
- Rule unchanged: only de-identified transcripts go into AI tools; each use is logged.

## Still open
- 3.5 (and possibly 3.6): one sentence to update for the full draft translation. Paragraph plan for approval to follow.
- Data location: de-identified transcripts are in the repo folder on D:, but the consent form and 3.6 say Aalto OneDrive. To be resolved.

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_01ENDv5CPVj4rt8pd7pdt93u
