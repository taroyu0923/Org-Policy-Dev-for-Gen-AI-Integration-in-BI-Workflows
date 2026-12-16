# Session handoff — orchestration session (Nov 18 – Dec 16, 2026)

**Replaces as entry point:** `planning/session_handoff_2026-11-18.md` (keep it: §1 setup notes and its log are still the record).
**Role of the next session:** orchestration. Plans, reviews, verifies, writes prompts for sub-agent sessions, keeps the pipeline files current. Chapter prose is edited only from paragraph plans that Albert has approved.
**Discussion style:** ASD-STE100 Simplified Technical English with Albert. Thesis prose follows `planning/writing_style_albert.md`.
**Deadline:** extension to **Dec 18, 2026**; Albert wants to finish as early as possible.

---

## 1. Setup (every session)

As in the Nov 18 handoff §1, plus:
- Use a copy of the git index for read-only git commands from the VM: `cp .git/index /tmp/idx; GIT_INDEX_FILE=/tmp/idx git --no-optional-locks status --short`. This prevents `.git/index.lock`.
- Project mirror to sync after each `Pipeline_State.md` change: `claude/Pipeline_State.md` (`project_read` first, then stage the repo file, Read it in full, `project_write` with `local_path`).
- Never connect the ATLAS.ti MCP server to this session.

## 2. Read first (in order)

1. This file.
2. `planning/Pipeline_State.md` — the **Dec 16** entry (top section).
3. `planning/ch4_plan_2026-12-16.md` (approved) · `planning/ch4_writing_prompt.md` v2 (updated Dec 16) · `planning/ch5_planning_prompt.md`.
4. `planning/ch3_closing_plan_2026-12-16.md` v2 (applied) · `chapters/ch3/README.md` · `chapters/ch2/README.md`.
5. `analysis/orchestration_package_2026-12-16.md` (de-identified memos, counts only, no quotation text) · `analysis/templates/codebook_v0.md`.
6. `planning/writing_style_albert.md`.

## 3. Settled — do not reopen

Everything in the Nov 18 handoff §3 that is not replaced below, plus:
- **Design:** 7 interviews, one participant per organisation; depth/breadth strata dropped (supervisor). **6 cases analysed** (Cases 1, 2, 3, 5, 6, 7); **Case 4 excluded**: did not meet the BI-work inclusion criterion (3.2 ¶1). All counts "n of 6".
- **Case 2 = Belgium only.** Table 3.1, codebook §A and `case_attributes_v1.xlsx` are corrected. The package's "Netherlands" for Case 2 is wrong.
- **Title:** "Governance Seen from Below: How BI Practitioners Encounter, Interpret and Act on Their Organisations' Rules for Generative AI".
- **Analysis:** codebook TA (Braun & Clarke 2021), hybrid (Fereday); sensemaking = memos only; 35 a priori + 12 inductive codes; rules C1–C7, H1–H43 in the codebook. ATLAS.ti 26.2.0, built-in AI off. Claude Code (desktop) + Claude Opus 5.5 through the ATLAS.ti MCP server, proposals in memos only (plan v2).
- **Themes (Option B):** T1 working rules assembled at use (6/6); T2 requests stop at the rule-holding function, decisions hidden (6/6, 5/6; counter-case Case 3); T3 rules shape form, not use (5/6; counter-case Case 6).
- **Decision A:** variation by incident type only (not location, sector, size, tier).
- **Claim verdicts:** K9 confirmed; K1, K2, K7, K11 mixed; others not addressed. They go to Ch5, not Ch4.
- **Method facts (Albert, Dec 16):** pre-interview memos before each interview and contact summaries within 24 h are true as written; re-coding of all six about one week after first coding, no changes; no supervisor review of coded excerpts; member checking 6 offered, 6 accepted, 0 corrections; probes not asked: C1a 3/6, B3a 2/6, Section E 1/6; **E3a not applicable** (not "missed") in 3/6; de-identified copies on OneDrive; recordings and identifiable transcripts deleted after the thesis is accepted; every MCP session is in the AI use log.
- **Sample adequacy** is stated as a **Ch5 limitation**, not in 3.2.
- **Ch4 plan** approved (≈6,900 words; 4.1–4.6; Tables 4.1–4.3).

## 4. Hard rules

- Only de-identified interview material in any AI tool. If identifiable content is pasted, stop and remind Albert.
- **Never read transcripts, translations, filled templates or the quote list in this session.** At most the de-identified package, contact summaries or a sub-agent's counts. Do not `project_read` or `project_search` the project doc **"Quote list – Ch4.docx"**.
- No organisation names in chapters. PENDING / FILL / CHECK markers. Verified sources only; every quote checked on the printed PDF page.
- Paragraph plans approved before any chapter edit.
- Never commit or push. Give Albert PowerShell commands and a PR summary.
- Python read-modify-write; assert each old string once; CRLF back. If `.git/index.lock` appears, `mv` it to `.git/stale-index-lock-claude-<date>` and tell Albert.
- **Security:** the ATLAS.ti MCP token must never appear in a chat, the repo or a file (Albert renews it if it leaks; crop command lines from screenshots). `ATLAS.ti.mcpb` is not in the repo (checked Dec 16); keep it out. The filled `case_attributes` copy and the quote list master stay on OneDrive.

## 5. Where things stand (Dec 16)

| Area | Status |
|---|---|
| Ch1 | Drafted. 1.5 v1.5 (six analysed cases). 1.6 contributions may need a check against Ch5 |
| Ch2 | 2.1, 2.5, 2.6 drafted and reviewed. **2.2–2.4 drafted (≈1,190 / 1,190 / 1,130 words), NOT reviewed yet** |
| Ch3 | Closed Dec 16 (3.2 v1.6, 3.3 v1.4, 3.4 v1.7, 3.5 v1.5, 3.6 v1.7). One marker: 3.5 `[PENDING: translation of quoted passages]` — close when the Ch4 session reports that all quotes are final. `chapters/ch3/README.md` state lines need a Dec 16 update |
| Ch4 | Drafting session to run with `planning/ch4_writing_prompt.md` v2, inside the Claude project (it reads the quote list there). Gate 1 plan comes to this session for review |
| Ch5 | Stage A planning prompt written: `planning/ch5_planning_prompt.md` (≈4,000 words, 5.1–5.7, limitations list). Stage B after the Ch4 draft is approved |
| Ch6 | No prompt yet |
| Analysis | Done. Package and codebook draft H13–H20 in `analysis/` |
| Git | PR 1 `analysis-ch3-close-dec16` (analysis, Ch4 plan/prompt, Ch3 closing, Pipeline_State) and PR 2 `drafts-guides-dec16` (Ch2 drafts, guides, prompts, Claude outputs) given to Albert Dec 16; merge state `[FILL: ask Albert]`. This handoff, `planning/ch5_planning_prompt.md` and the Dec 16 prompt update are in PR 2 |

## 6. Open problems

1. **Word budget.** Target 25,000. Ch3 ≈4,000 (budget 3,000), Ch4 ≈6,900, Ch5 ≈4,000, Ch2 ≈7,000 with 2.2–2.4. Recount after the Ch4 draft and decide cuts with Albert.
2. **Quote list in the Claude project.** Remove it from the project after Ch4 is final (Albert does this in claude.ai).
3. **Thesis template and formatting:** the Aalto `.dotx` is in the repo root (untracked). Final format (Word template, LaTeX or pandoc) `[FILL: ask Albert]`; abstract, references list, appendices (protocol, consent form) not started.
4. **17 references still TODO-verify** in `references.bib` — uncitable until verified.
5. Google Docs thesis draft lacks the Oct–Dec chapter changes.

## 7. Next-step options

1. Review the Ch4 Gate 1 paragraph plan against `planning/ch4_plan_2026-12-16.md` and the package (counts, Case 2 = Belgium, no Case 4, E3a wording, hedged [CHECK] claims).
2. Review the Ch5 Stage A plan (claims wording: "not addressed" ≠ "contradicted"; literature verified; limitations complete).
3. Review Ch2 2.2–2.4 drafts (sources PDF-checked, claims map K-numbers, links to 2.5/2.6, word count).
4. Write the Ch6 prompt (conclusion ≈1,500: answers, contributions vs 1.6, future research) after the Ch5 plan is approved.
5. After Ch4 is final: close the 3.5 marker; update `chapters/ch3/README.md`, `chapters/ch4/README.md`, Pipeline_State; check 1.5/1.6 against Ch4–Ch5.
6. Full-thesis pass: word count, abstract, front matter, references, appendices, Google Docs or template export.

---

## Copy-paste prompt for the new session

```
This is the orchestration session for my master thesis. Read
planning/session_handoff_2026-12-16.md in my repo first, then the files it lists under
"Read first", in that order.

Setup: my repo "D:\Master\Org-Policy-Dev-for-Gen-AI-Integration-in-BI-Workflows" and
"D:\Master\Thesis\Thesis Content" (PDFs) are connected; the device shell mounts them under
$HOME/mnt/. Edit in place there, keep CRLF line endings, use git --no-optional-locks,
never commit or push (I push myself). Talk with me in ASD-STE100 Simplified Technical English.

Do not reopen anything under "Settled". Follow the hard rules: only de-identified interview
material in any AI tool; never read transcripts, translations or the project doc
"Quote list – Ch4.docx" in this session; no organisation names in chapters;
PENDING/FILL/CHECK markers; verified sources only with quotes checked against the PDF page;
paragraph plans approved before any chapter edit.

When you have read everything, confirm in a few lines: what is done, what is blocked on me
(the [FILL] items in the handoff), the open problems in section 6, and the next-step
options in section 7. Then wait for my choice.
```
