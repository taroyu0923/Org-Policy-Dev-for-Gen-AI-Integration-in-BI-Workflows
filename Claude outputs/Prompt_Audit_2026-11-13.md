# Prompt audit: Claude Code configuration (2026-11-13)

## Assumptions

- **Scope:** the Claude Code configuration that loads into sessions in this project.
  - Project root, nested folders and ancestors (`D:\Master`, `D:\`): **no** `CLAUDE.md`, `CLAUDE.local.md` or `AGENTS.md`, and no project `.claude/` folder.
  - `~/.claude/CLAUDE.md`: does not exist. `~/.claude/rules`, `commands`, `agents`, `output-styles`: empty or missing.
  - **Audited for edits (affect ALL projects, because they live under `~/.claude`):**
    - `~/.claude/skills/paper-writing/SKILL.md` (359 lines) plus the `author_profile/` files it tells Claude to load
    - `~/.claude/skills/research-paper-writing/SKILL.md` (99 lines)
  - **Report only, no edits proposed:**
    - `~/.claude/skills/synced/…/*` (10 Anthropic skills synced from claude.ai). Checked with greps only. Any edit would be overwritten on the next sync.
    - Installed plugins: `academic-research-skills`, `superpowers`, `arxiv-skills`, `paper-writing-skill`, `research-paper-writing-skills`.
  - Not read: settings files, `.mcp.json`, `~/.claude.json`. No managed-policy `CLAUDE.md` was found.
- **Target model:** Claude Opus 5.5 (`claude-opus-5-5`), the model this session runs on. Neither user skill pins a model.
- **Non-Anthropic marker:** `research-paper-writing/agents/openai.yaml` is UI metadata for the OpenAI Codex agent. Claude Code does not load it. Recorded here, not audited.
- **Provenance:** neither skill folder is a git repository, so `git blame` was not available. Where two passages disagree, the order between them could not be dated.

## Summary

The two user-level skills hold most of the findings, and every edit proposed here changes all of your projects. Three findings matter most:

1. **`paper-writing` tells Claude to "Read ALL files in `author_profile/`"** (line 40). That folder now also holds `shenker_voice_profile.md`, which says it *inverts* several base voice rules and should be used only when the user asks for it. Every time the skill triggers, Claude therefore loads ~1,075 lines that contradict each other. The skill's own table (lines 80–86) lists only the five base files.
2. **`paper-writing`'s description claims "ANY research writing task"**, cover letters included, under a "MANDATORY TRIGGERS" banner, and lists paper codenames one by one. This overlaps the sibling `research-paper-writing` skill, and the ARS `academic-paper` plugin claims the same territory. Routing between them is unpredictable.
3. **Pressure language throughout the `paper-writing` body**: "Claude MUST" appears 7×, plus "ANY", "This is not optional", and "SEPARATE from and IN ADDITION TO". Current models follow plain instructions closely, so this register over-applies.

**Counts:** Group 1 (dated prompt text): 3 findings. Group 2 (configuration files): 4. Group 3 (trigger/description routing): 2. Group 4: not applicable (no request-building code in scope). Plugin and synced report-only notes: 3.

---

## Findings (highest confidence first)

### F1 — Load-all instruction pulls in a voice file that inverts the base rules
- **Location:** `~/.claude/skills/paper-writing/SKILL.md:40` (and the table at 80–86)
- **Evidence:** `2. Read ALL files in \`author_profile/\` — these are the source of truth for editorial rules`
- **Pattern:** Group 2, Volatile specifics (the folder has outgrown the instruction) and Instruction files that contradict each other.
- **Why obsolete:** `author_profile/` now holds 7 files. `shenker_voice_profile.md:5` calls itself "a **register switch**… this profile *inverts* several base-profile rules", and says to use it only when the user asks. `kurose_voice_profile.md:3` also says to use it only on request. "ALL" makes Claude load and reconcile the inverted rules on every trigger.
- **Confidence:** High (the folder contents contradict the instruction).
- **Action:** rewrite. Load the five base files, and load the two voice switches only on request. Add both switches to the table. **Affects all projects.**

### F2 — Reference to a README that does not exist
- **Location:** `~/.claude/skills/paper-writing/SKILL.md:16`
- **Evidence:** `Students may customize by editing files in \`author_profile/\` — see the README for what to change.`
- **Pattern:** Group 2, Volatile specifics (named path does not resolve).
- **Why obsolete:** `~/.claude/skills/paper-writing/README.md` does not exist. The plugin copy of this skill has one, but this user-level copy does not.
- **Confidence:** High.
- **Action:** rewrite (drop the dangling clause). **Affects all projects.**

### F3 — Description says "MANDATORY TRIGGERS … ANY research writing task" and lists codenames
- **Location:** `~/.claude/skills/paper-writing/SKILL.md:3`
- **Evidence:** `MANDATORY TRIGGERS: Use this skill whenever … or any task involving .tex files … Also trigger when the user mentions any paper by name (NetBurst, NetForge, BQT+, TurboTest, etc.) … This skill should activate for ANY research writing task — sections, abstracts, rebuttals, camera-ready edits, cover letters, or response to reviewers.`
- **Pattern:** Group 2, Trigger-case enumeration. Group 3, near-duplicate overlapping tools.
- **Why obsolete:** Routing text may carry calibrated urgency (keep-list 6), but "ANY research writing task" claims the whole territory that `research-paper-writing/SKILL.md:3` ("Use when drafting or revising Abstract, Introduction…") also covers. The body is specific to systems/networking/ML conference papers (`\smartparagraph`, NSDI/SIGCOMM venues, line 108), so the blanket claim pulls the skill into writing it was not designed for. The list of paper names grows one name per missed trigger.
- **Confidence:** Medium.
- **Action:** rewrite to intent categories that match what the body covers. **Affects all projects.** See F8 for the decision about which skill should own general academic writing.

### F4 — Pressure language in the `paper-writing` body
- **Location:** `~/.claude/skills/paper-writing/SKILL.md:35, 37, 55, 78, 114–116, 130, 136, 249`
- **Evidence:** `Claude MUST load them` · `When This Skill Triggers, Claude MUST:` · `Claude MUST read` (×2) · `Before presenting or committing ANY new or modified tex content, Claude MUST run … This is not optional, not triggered by the user` · `This gate is SEPARATE from and IN ADDITION TO` · `Claude MUST also read` · `Claude MUST automatically run these checks`
- **Pattern:** Group 1a, Pressure language.
- **Why obsolete:** Current models are highly responsive to plain instructions. When every step carries capitals, the markers stop carrying information, and the register over-applies: rigid gating even on trivial edits. Each instruction keeps its scope and its reason in the rewrite. Only the volume changes.
- **Confidence:** Medium.
- **Action:** rewrite at normal volume (hunks 4a–4g). **Affects all projects.**

### F5 — No-op step: "Read this SKILL.md (already loaded)"
- **Location:** `~/.claude/skills/paper-writing/SKILL.md:39`
- **Pattern:** Group 1c, Padding.
- **Why obsolete:** This step describes something that has already happened. It carries no information.
- **Confidence:** Medium.
- **Action:** remove and renumber. **Affects all projects.**

### F6 — Duplicate installs of both user skills
- **Location:** `~/.claude/skills/paper-writing/SKILL.md` and `~/.claude/skills/research-paper-writing/SKILL.md`
- **Evidence:** Both are byte-identical to the plugin copies in `plugins/cache/paper-writing-skill/…/12582d704105/SKILL.md` and `plugins/cache/research-paper-writing-skills/…/77e7c2c1ba06/research-paper-writing/SKILL.md`.
- **Pattern:** Group 3, near-duplicate tools.
- **Why it matters:** If both the plugin and the user copy are enabled, the same skill is listed twice. The two copies will also drift: the user copy is already missing the README.
- **Confidence:** Medium.
- **Action:** flag. You need to decide which copy to keep: uninstall the plugin, or delete the user copy. No edit is proposed.

### F7 — `/viz` command referenced, but no such skill is installed
- **Location:** `~/.claude/skills/paper-writing/SKILL.md:188, 359`
- **Evidence:** `it goes through \`/viz\`` · `Data figures … should go through \`/viz\``
- **Pattern:** Group 2, Volatile specifics.
- **Why:** `data-visualization-skill` is an external SNL skill and is not installed here. The command belongs to an outside tool, so its absence is not a contradiction under the audit rules.
- **Confidence:** Low.
- **Action:** flag. If you never plan to install it, consider rewording to "route to a data-visualization workflow".

### F8 — Three skills claim the same routing territory
- **Location:** `paper-writing/SKILL.md:3` · `research-paper-writing/SKILL.md:3` · ARS `academic-paper` plugin skill ("write paper, academic paper…")
- **Pattern:** Group 2, Instruction files that contradict each other (on routing).
- **Why:** All three activate on drafting or revising a paper section, and each prescribes a different workflow: the five-stage SNL pipeline, the reverse-outline plus output contract, and the 12-agent ARS pipeline. History cannot show which one is meant to win.
- **Confidence:** Low (no git history to order them).
- **Action:** flag. You need to decide which skill is the default for general academic or thesis writing. F3 narrows `paper-writing` regardless.

### F9 — Fixed output choreography on every edit
- **Location:** `paper-writing/SKILL.md:128` (a violations summary table after every edit) · `research-paper-writing/SKILL.md:92–99` (a four-part output contract on every rewrite)
- **Pattern:** Group 1f, Output-shaping choreography.
- **Why:** These may be the authors' intended method rather than a dated workaround. They do add the same fixed block to small edits.
- **Confidence:** Low.
- **Action:** flag.

---

## Report-only: plugins and synced skills (no edits proposed)

- **superpowers, `skills/using-superpowers/SKILL.md`** (injected at every session start): `If you think there is even a 1% chance a skill might apply … you ABSOLUTELY MUST invoke the skill … You cannot rationalize your way out of this.` This matches Group 1a (pressure language) and the "If in doubt, use [tool]" row. On current models it causes skills to over-trigger, for example a brainstorming skill being forced before simple tasks. If you see that behavior, disable or override this plugin skill.
- **academic-research-skills:** heavy caps emphasis in `academic-pipeline/agents/pipeline_orchestrator_agent.md` (51 MUST/NEVER/CRITICAL markers) and `devils_advocate_reviewer_agent.md` (33). The plugin runs its own monthly "harness-retirement" audits that target recent models, so this is a lower concern. Two cached versions are on disk (`368576224b72`, `3.21.1`). The SessionStart cost note ("measured on Opus 4.x") is labeled as provenance, which is fine.
- **Synced Anthropic skills (`~/.claude/skills/synced/…`):** the greps found no retired-model pins, step-by-step scaffolds, or emphasis hot-spots. They are managed by claude.ai and overwritten on sync.

---

## Proposed diff (not applied; every hunk edits `~/.claude`, so it affects all projects)

### Hunk F1 — load base files only; list the voice switches
```diff
--- a/~/.claude/skills/paper-writing/SKILL.md
+++ b/~/.claude/skills/paper-writing/SKILL.md
@@ -39,3 +39,3 @@
-1. Read this SKILL.md (already loaded)
-2. Read ALL files in `author_profile/` — these are the source of truth for editorial rules
+1. Read the five base files in `author_profile/` listed under Voice and Editorial Rules — these are the source of truth for editorial rules. Read `kurose_voice_profile.md` or `shenker_voice_profile.md` only when the user asks for that voice or register; Shenker inverts several base rules.
@@ -86,2 +86,4 @@
 | `author_profile/intervention_types.md` | 7 types of advisor interventions — use this to simulate advisor feedback on drafts |
+| `author_profile/kurose_voice_profile.md` | Optional, on request: textbook warmth and rhythm, layered on the base voice |
+| `author_profile/shenker_voice_profile.md` | Optional, on request: conceptual/position register that replaces several base rules |
```
*(This hunk also removes line 39, F5. Take it together with F1, or apply F5 alone with the hunk below.)*

### Hunk F5 (standalone version, if F1 is not taken)
```diff
@@ -39,1 +38,0 @@
-1. Read this SKILL.md (already loaded)
```
*(Renumber the remaining steps.)*

### Hunk F2 — drop the dangling README reference
```diff
@@ -16,1 +16,1 @@
-2. **The voice and editorial rules (defaults provided, customizable)**: Sentence-level style, structural rules, compression patterns, section checklists. These ship with the SNL lab's rules as defaults. Students may customize by editing files in `author_profile/` — see the README for what to change.
+2. **The voice and editorial rules (defaults provided, customizable)**: Sentence-level style, structural rules, compression patterns, section checklists. These ship with the SNL lab's rules as defaults. Students may customize by editing files in `author_profile/`.
```

### Hunk F3 — description by intent, matched to the body
```diff
@@ -3,1 +3,1 @@
-description: "Research paper writing assistant that enforces Arpit Gupta's editorial principles, voice profile, and writing workflow. MANDATORY TRIGGERS: Use this skill whenever the user mentions writing a paper, drafting a section, revising a section, editing a paper, reviewing a draft, rewriting an introduction, writing an evaluation, polishing prose, compressing text, or any task involving .tex files, Overleaf, conference submissions, or paper deadlines. Also trigger when the user mentions any paper by name (NetBurst, NetForge, BQT+, TurboTest, etc.) in a writing context. This skill should activate for ANY research writing task — sections, abstracts, rebuttals, camera-ready edits, cover letters, or response to reviewers."
+description: "Writing assistant for systems, networking, and ML conference papers that applies Arpit Gupta's (SNL, UCSB) editorial principles, voice profile, and five-stage writing workflow. Use when drafting, revising, reviewing, or compressing sections of such a paper (.tex/Overleaf, submissions, rebuttals, camera-ready), when the user names one of their SNL-style papers, or when they ask for this lab's voice, a Kurose pass, or a Shenker pass."
```

### Hunks F4 — normal volume, same scope
```diff
@@ -35,1 +35,1 @@  (4a)
-The three skills create a closed loop: … paper writing turns both into a publishable argument. **If the student has artifacts from the other skills, Claude MUST load them.**
+The three skills create a closed loop: … paper writing turns both into a publishable argument. If the student has artifacts from the other skills, load them.
@@ -37,1 +37,1 @@  (4b)
-### When This Skill Triggers, Claude MUST:
+### When This Skill Triggers
@@ -55,1 +55,1 @@  (4c)
-Claude MUST read `brainstorming_guide.md` and walk the student through its 6 phases interactively. The phases are:
+Read `brainstorming_guide.md` and walk the student through its 6 phases interactively. The phases are:
@@ -78,1 +78,1 @@  (4d)
-Claude MUST read these files from this skill's directory. They contain the detailed rules with examples.
+Read these files from this skill's directory. They contain the detailed rules with examples.
@@ -114,3 +114,3 @@  (4e)
-## Mandatory Style Audit (GATE — applies to ALL tex edits)
+## Style Audit (applies to every tex edit)
 
-**Before presenting or committing ANY new or modified tex content, Claude MUST run a sentence-level style audit.** This is not optional, not triggered by the user, and not limited to full section drafts — it applies to every edit, including paragraph-level changes, subsection additions, and overview rewrites.
+Before presenting or committing new or modified tex content, run a sentence-level style audit. It covers every edit — paragraph-level changes, subsection additions, and overview rewrites as well as full section drafts — without waiting for the user to ask.
@@ -130,1 +130,1 @@  (4f)
-This gate is SEPARATE from and IN ADDITION TO the structural section checklists below.
+This audit is separate from, and in addition to, the structural section checklists below.
@@ -136,1 +136,1 @@  (4g)
-After generating ANY section draft, Claude MUST also read the corresponding structural checklist and run it:
+After generating a section draft, also read the corresponding structural checklist and run it:
@@ -249,1 +249,1 @@  (4h)
-After compression and before submission, Claude MUST automatically run these checks using shell commands on the paper's `.tex` and compiled `.pdf` files. Do not ask the student to run them manually — execute them and report results.
+After compression and before submission, run these checks yourself with shell commands on the paper's `.tex` and compiled `.pdf` files, and report the results rather than asking the student to run them.
```
*(The "…" in 4a stands for the unchanged middle of line 35. Replace only the final bold sentence.)*

### Not in the diff
F6, F7, F8 and F9 are flags (decisions for you, or low confidence). The plugin and synced items are report-only.

## Verify before keeping

- F1/F5/F2: re-check that the paths resolve after the edit. This is mechanical.
- F3: ask a generic thesis-writing question in a project and a systems-paper question in another, and confirm which skill triggers in each.
- F4: draft one paragraph-level `.tex` edit with the skill and confirm the style audit still runs.
