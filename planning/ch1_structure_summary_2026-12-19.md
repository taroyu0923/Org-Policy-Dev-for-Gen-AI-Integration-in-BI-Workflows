# Chapter 1 – Structure summary for the author's rewrite

New revise method (Dec 19, 2026), tested on Ch1. Claude gives the plan: the job of each section, how the logic runs, and a pattern for each paragraph, with the content points and sources as notes. The author writes every sentence. The notes are fragments on purpose, so that no sentence can be copied as it is.

Google Docs: summary https://docs.google.com/document/d/1opv_Ij2etrcQhxlPL4uO_zl4Erk8-EZXSRShslmVe_A/edit · blank rewrite Doc (section headings only) https://docs.google.com/document/d/1f0pfGvvdAD7KJHo_b6i1DrDCQdcwKjdwh5M7nUbhH04/edit

Target length: about 2,000 words (the current draft has about 2,200). Paragraphs: about 110–150 words, like the essay.

## 1. What the chapter must do

Take the reader from "GenAI is changing BI work" to "this study looks at the rules from the receiving end, in this way, and adds this". Each section answers one question and hands the reader to the next one.

## 2. Logic flow

| Step | Section | Question the section answers | Hand-over to the next section |
|---|---|---|---|
| 1 | 1.1 | Why does BI work matter, and how is GenAI changing it? | BI work is where GenAI risk meets the organisation's data → organisations make rules. |
| 2 | 1.2 | What do organisations do about it, and what makes this hard? | Rules arrive on a moving target and sometimes on use that is already happening → how does the literature see this? |
| 3 | 1.3 | What is missing in what we know? | The literature sees rules only from where they are made → so this study asks from below. |
| 4 | 1.4 | What exactly does the study ask? | Aim + main question + SQ1 (downward) + SQ2 (upward) + key definitions → how will it answer them? |
| 5 | 1.5 | How does the study answer, and what does it leave out? | Method in brief + three limits + governance, not adoption → what will it add? |
| 6 | 1.6 | What does it add, and how is the thesis organised? | Three intended contributions + chapter map. |

Test for the whole chapter: if you read only the first sentence of each paragraph, the six steps above should still be clear.

## 3. Paragraph patterns (legend)

The codes below are used in the section tables. They come from your essay's moves. Do not use the same pattern in two paragraphs in a row.

| Code | Pattern | Moves | Essay example of the move |
|---|---|---|---|
| **DEF** | Definition funnel | broad statement → source definition → parts → "in this study, X means …" | "Nvidia is a fabless manufacturing company, which means …" |
| **CON** | Contrast + evidence | "However, …" claim against the common view → evidence with a number → example → what it means | "Nevertheless, most of the foundry is located in …" |
| **CEX** | Claim + example + number | claim → "For example / For instance, …" with a source and a number → consequence | "For example, in 2021, Taiwan experienced a severe drought …" |
| **CAU** | Cause first | "Since / Because / Due to …, …" → implication → link to the next point | "Due to high water consumption, …" |
| **PRS** | Problem → response | problem → "To solve this / To address this, …" → what the study does | "To solve this problem, buying companies can …" |
| **LST** | Announced list | "X has three …:" → items in one or two sentences (colon or semicolons) → one sentence on why | "its semiconductor foundry partners: TSMC and Samsung" |
| **ARG** | Own argument | "I argue that …" → reason → what follows for the study | (your stance; use at most twice in Ch1) |

## 4. Section plans

### 1.1 Generative AI arrives in business intelligence work (about 550 words, 4 paragraphs)

Job: set the scene and show why BI work is worth studying now.

| ¶ | Job | Pattern | Content points (notes, not sentences) | Sources | Hand-over |
|---|---|---|---|---|---|
| 1 | Define BI and BI work | DEF | BI = between an organisation's data and its decisions · BI system definition (keep as the one direct quote here) · usual parts: data warehouse, OLAP, dashboards · two outputs: reporting (drag and drop) and analytics (deeper statistical work) – paraphrase · one person produces, another acts · "BI work" and "BI practitioners" for this study; full definition in 1.4 | `@ain2019bisuccess` (quote p. 1; paraphrase, no page) | → who has been studied |
| 2 | Show that the user side is studied least | CON | most BI research: organisation and system views; user view less often (review of 111 studies) · surveys drew mostly on managers, BI professionals, executives · yet the value of BI depends on the end users · resistance or underuse → workflow problems, "strategy blindness", weaker performance · end on: the person doing the work is the least studied level (no "In other words") | `@ain2019bisuccess` (all paraphrase) | → GenAI changes this person's work |
| 3 | Show how GenAI changes BI work | CEX | LLM assistants turn natural-language requests into code and a finished analysis · analysts move from writing analyses to checking AI-made ones (you may keep this one quote) · checking is hard: little tool support, automation bias even in experts, outputs that look right but are wrong · For example: study of 22 professional analysts from one large software company – some reached wrong conclusions because they relied on the AI's procedure | `@gu2024analystsverify` | → why errors matter |
| 4 | Why it matters + your motivation | CAU | Since analysis results feed high-impact decisions (paraphrase) → an error the analyst misses goes into a decision · so BI work = where GenAI risk meets the organisation's concern for its data and decisions · the work that GenAI rules apply to (→ 1.2) · your background: four to five years in BI-related roles, several industries, start-ups to large companies · reflexivity in 3.5 | `@gu2024analystsverify` (paraphrase) | → 1.2 rules |

### 1.2 Rules arrive, and practice may already be there (about 350 words, 3 paragraphs)

Job: show that organisations answer with rules, and name the two things that make this hard (a moving target; use that started first).

| ¶ | Job | Pattern | Content points | Sources | Hand-over |
|---|---|---|---|---|---|
| 1 | Organisations answer with rules | CAU | Because GenAI spread fast (open-source libraries, cloud computing, easy interfaces made it widely available) → the tool reaches the analyst before the organisation decides anything · the main risk is data: what users know about the system and how careful they are affects whether they share sensitive information · so the response takes the form of rules: policy document, approval step, blocked website, ruling on one request · meaning of "rule" in 2.1 | `@taeihagh2025govgenai` (paraphrase, no pages) | → but the target moves |
| 2 | Rules are written for a moving target | CON | However: the literature on governing AI is still underdeveloped compared with the technology · responsible AI principles keep changing; each new type of AI brings new conditions (ChatGPT as the example) · end: organisations write rules while the tool and the thinking about it both change (state it plainly; no "In my view") | `@taeihagh2025govgenai`; `@responsibleaigovreview` (you may keep "a continuous state of flux" as a short quote) | → and use may already be there |
| 3 | Use may come before the rule | DEF → CEX | use without approval is older than AI: shadow IT (keep the definition as a quote) · its GenAI form so far seen through executives' reports: employees go on using unapproved AI tools despite restrictions (paraphrase) · so a rule may land on use already under way · the study keeps open whether such use began before the rule or continued around it → 2.2, 2.3 | `@haag2017shadowit` (quote p. 469); `@silic2025shadowai` (paraphrase) | → 1.3 what the literature misses |

### 1.3 The problem: governance seen only from above (about 300 words, 3 paragraphs)

Job: state the research problem. This is the turning point of the chapter.

| ¶ | Job | Pattern | Content points | Sources | Hand-over |
|---|---|---|---|---|---|
| 1 | The literature sees rules from where they are made | DEF → CON | governance = a system of rules, practices and processes that keeps conduct within acceptable limits · rules described as cascading from strategic to operational tiers, travelling through documents and training, in place before use (2.1) · However: mostly prescription, little observation – models say how rules should arrive, few check how they do · the end of the cascade, where a rule meets a person at work, is rarely asked about | `@mantymaki2022definingaigov` (paraphrase, no page) | → who is missing |
| 2 | The people receiving rules are missing | LST | the evidence has three gaps: (a) 28 or 29 of 36 governance sources screened have no account of how staff below the rule-setting level receive AI governance (2.6); (b) practitioners studied so far chose responsible AI work: carriers of governance, not recipients; (c) working around rules is known only through executives (1.2) · plus: no field study takes BI work as its setting | none (cross-references only) | → why this matters |
| 3 | Why the gap matters | ARG | I argue: whether a rule works is decided where it is received · without the recipient's account we cannot know if a rule shapes work as intended, is reinterpreted, or is worked around · nor if anything learnt goes back to the rule-setters · so: this study looks from below (→ 1.4) | none | → 1.4 aim |

Keep the 28-or-29-of-36 count the same as 2.6 and 3.7.

### 1.4 Aim and research questions (about 330 words, aim + list + 3 paragraphs)

Job: state exactly what the study asks. **Do not rewrite the aim or the three questions**: Chapters 3–6 quote them word for word. You can rewrite the paragraphs around them.

| ¶ | Job | Pattern | Content points | Sources | Hand-over |
|---|---|---|---|---|---|
| Aim | One-sentence aim | – | keep as it is | – | – |
| List | Main question, SQ1, SQ2 | – | keep the wording exactly | – | – |
| 1 | How the questions relate | LST (short) | SQ1 follows the rule downward into the work · SQ2 follows requests and concerns upward · SQ2 does not assume that anything travels: "nothing is escalated" or "nothing comes back" is a full answer | none | → key term |
| 2 | Define BI practitioners and rule | DEF | produce, maintain or directly supervise analytical outputs that others use for decisions · neither set the GenAI rules nor hold a formal responsible-AI or AI-governance role · includes first-line managers (Because they receive the rules as their teams do – cause first) · excludes rule-makers (governance seen from the receiving end) · clauses explained in 3.2 · "rule" in the broad sense of 2.1, including unwritten expectations | none | → what is not assumed |
| 3 | What the questions do not assume | CAU | Since all participants joined before the rules existed (3.2), the questions do not assume that the rules changed while they worked under them · change examined only where the accounts allow it · reported only as what the participant could and could not see (3.4) | none | → 1.5 how |

**Check before you write ¶2:** your new 3.2 ¶1 changed the definition (it now lists the roles and drops "nor hold a formal responsible-AI or AI-governance role" from the first sentence). The repository rule says 1.4 and 3.2 carry the same definition. Choose one wording and use it in both places.

### 1.5 Approach and scope (about 300–380 words, 3 paragraphs)

Job: the method in brief, and the limits. Details belong in Chapter 3, so give pointers, not explanations.

| ¶ | Job | Pattern | Content points | Sources | Hand-over |
|---|---|---|---|---|---|
| 1 | Method in brief | CEX (facts in order) | qualitative, interpretive · evidence = practitioners' own accounts in semi-structured interviews, anchored in incidents chosen from a fixed menu (3.3) · seven practitioners, each in a different organisation, interviewed 15 October – 5 November 2026 · six analysed: three EU, three Asia; the seventh's work was not BI work (3.2) · multiple-case design, organisation = case; each case alone first, then compared (3.1) · codebook thematic analysis; structural/procedural/relational typology as starting frame (2.6, 3.4); sensemaking as a second, sensitising lens (how people turn a situation into words they can act on) | `@weick2005organizing` (paraphrase, no page) | → what is left out |
| 2 | Three limits | LST | from below only: no rule-setter interviewed, so the rule-making side = what reached participants · GenAI tools used in analytical work, not AI systems the organisation builds (lifecycle models, 2.1) · BI work only: no claim about knowledge work in general or about how common a practice is | none | → one more boundary |
| 3 | Governance, not adoption | CON | adoption research (incl. the BI adoption work in 1.1) asks whether and why people take up a technology · here the use is often already happening or wanted (1.2) · so the open question: how rules shape this use and what practitioners do in response (ARG only if you did not use "I argue" in 1.3) | `[@ain2019bisuccess]` | → 1.6 contribution |

**Facts to match your new Ch3:** the interview dates (15 October – 5 November 2026); the interview language ("mainly in English, mixed with Mandarin" if that is final); the Netherlands, once Table 3.1 shows which case it is. If you name countries here, they must match Table 3.1.

### 1.6 Intended contribution and thesis structure (about 240 words, 2 paragraphs)

Job: say what the study aims to add, then give the map.

| ¶ | Job | Pattern | Content points | Sources | Hand-over |
|---|---|---|---|---|---|
| 1 | Three intended contributions | LST | (i) accounts of receiving GenAI rules from the BI practitioners themselves, traced through incidents (not surveys, not executives) · (ii) whether anything practitioners raise is escalated to the rule-setters; "nothing" is a possible answer · (iii) governance read from the receiving end through two lenses (typology + sensemaking); expectation: relational practices are the ones practitioners see most directly | none | → map |
| 2 | Chapter map | (plain sequence) | Ch2: literature along the path a rule is assumed to take, from arrival to whether anything is escalated, ending with the lens and the gap · Ch3: design, sampling, data, analysis, trustworthiness, ethics, literature method · Ch4: findings case by case, then three themes, short answers · Ch5: discussion against Ch2 and the lens, limitations · Ch6: contribution, implications, further research | none | end |

Only one of 1.5 ¶2 and 1.6 ¶1 should use "First / Second / Third". In the other, use a colon list.

## 5. Source cards (original argument in short)

From the source notes in `literature/notes/` (E5, E6, B1, D1, G1, B9, A8, G4). The same cards are in the rewrite Doc, under each paragraph and at the end.

- @ain2019bisuccess – review of 111 BI studies (2000–2019). Argues: BI research looks mostly from the organisation and system side; the user side less often; BI value depends on how end users use it; over 70% of BI projects miss expected returns.
- @gu2024analystsverify – user study, 22 professional analysts at one large software company, AI-generated analyses. Argues: LLM assistants move analysts from writing analyses to checking them; tools give little support; even experts over-rely. Detail: analysts first check the procedure (what did the AI do?), then the data (does it make sense?).
- @taeihagh2025govgenai – conceptual review for a special issue. Argues: governance research lags behind GenAI; GenAI risks (hallucination, sensitive information, opacity) exceed reactive regulation; calls for adaptive governance. Detail: names seven GenAI risk types.
- @responsibleaigovreview (Papagiannidis et al., 2025) – review of 48 articles. Argues: firms have responsible AI principles but struggle to put them into practice; principles keep changing with each new AI type; offers the structural/procedural/relational typology used later.
- @haag2017shadowit – conceptual overview. Argues: shadow IT = IT built, introduced or used without approval; use can be open or hidden; restricting it can push use into secrecy.
- @silic2025shadowai – survey of 140 IT professionals and executives + eight executive interviews. Argues: Shadow AI inherits shadow IT risks and adds new ones; policies lag behind practice ('governance drift zone'). Detail: approval awareness 4.4 of 7; training received 3.2 vs importance 5.8.
- @mantymaki2022definingaigov – conceptual paper. Argues: AI governance research is fragmented; defines AI governance as a system of rules, practices, processes and tools that aligns AI use with strategy, law and ethics; places it inside corporate and IT governance.
- @weick2005organizing – conceptual essay. Argues: sensemaking is how people notice and label unclear cues and act on them; plausibility matters more than accuracy.


## 5b. Original and paraphrase for each source point (Dec 19)

Originals are the verified wording (pages checked against the PDFs; see `chapters/ch1/README.md` and `literature/notes/`). Paraphrases are models only: put them in your own words, and cite them without a page number.

**1.1 ¶1**
- Original: “a suite of technological solutions that facilitates organizations to amass, integrate and analyse vast stocks of data in order to understand their opportunities, strengths and weaknesses” (p. 1) – KEEP as quote  
  Paraphrase: a set of technologies that lets an organisation collect, combine and analyse large amounts of data to understand its position
- Original: reporting “involves the creation of reports through dragging and dropping” (p. 10)  
  Paraphrase: reporting means building reports with drag-and-drop tools
- Original: analytics involves “business knowledge discovery and deep analysis with advanced statistical functions” (p. 10)  
  Paraphrase: analytics means deeper analysis with statistical methods to find business insight

**1.1 ¶2**
- Original: organisational and system perspectives “were considered frequently while investigating the adoption, utilization or success of BI systems while the user perspective was less frequently considered” (p. 8)  
  Paraphrase: in the 111 studies, the organisation and system views were common; the user's view was rare
- Original: survey studies drew mostly on “managers, BI professionals and executives who were using BI systems” (p. 4)  
  Paraphrase: the surveys mostly asked managers, BI professionals and executives
- Original: the return on BI depends on use, which “in turn depends on the end-users” (p. 10)  
  Paraphrase: the return on BI depends on use, and use depends on the end users
- Original: resistance or underuse leads to “workflow problems, that ultimately produce strategy blindness and negative business performance” (p. 10)  
  Paraphrase: when users resist or underuse BI, work suffers, and the firm can lose sight of its strategy and perform worse

**1.1 ¶3**
- Original: assistants translate “natural language instructions into code” (p. 1)  
  Paraphrase: assistants turn plain-language requests into analysis code
- Original: “analysts’ focus now shifts from writing and validating their own analyses to understanding and evaluating the analyses generated by AI assistants” (p. 1) – optional KEEP  
  Paraphrase: analysts now spend more effort checking analyses made by AI than writing their own
- Original: “even experts can be susceptible to automation bias and overreliance” (p. 1)  
  Paraphrase: even experts may trust the AI too much
- Original: assistants can misread intent or “make seemingly correct erroneous outputs” (p. 1)  
  Paraphrase: they can misunderstand the request or give wrong results that look right
- Original: 22 analysts from one “large data-driven software company” (p. 8)  
  Paraphrase: 22 professional analysts from one large software company
- Original: participants “sometimes formed incorrect conclusions due to their reliance on the AI’s procedure” (p. 11)  
  Paraphrase: some analysts reached wrong conclusions because they relied on how the AI did the analysis

**1.1 ¶4**
- Original: “conclusions from data analyses often inform high-impact decisions in science, business, and government” (p. 1)  
  Paraphrase: the results of data analysis often feed important decisions in business and elsewhere

**1.2 ¶1**
- Original: open-source libraries, cloud computing and friendly interfaces “have democratized access to generative AI” (p. 3)  
  Paraphrase: these made GenAI available to almost anyone and sped up its spread across sectors
- Original: users’ familiarity, or “their commitment to protecting their personal data and their organization’s sensitive information, can affect the likelihood of them sharing sensitive information with the models” (p. 4)  
  Paraphrase: how well users know the system, and how careful they are with data, affects whether they share sensitive information with it

**1.2 ¶2**
- Original: the literature is “still significantly underdeveloped relative to the developments in the field” (p. 2)  
  Paraphrase: research on governing AI has not kept up with the technology
- Original: responsible AI principles “are in a continuous state of flux” (p. 7) – optional KEEP  
  Paraphrase: the principles keep changing
- Original: each new type of AI “comes into a new set of conditions that must be considered” (p. 7); ChatGPT named as the example  
  Paraphrase: each new kind of AI, such as ChatGPT, brings new conditions to consider

**1.2 ¶3**
- Original: “hardware, software, or services built, introduced, and/or used for the job without explicit approval or even knowledge of the organization” (p. 469) – KEEP as quote  
  Paraphrase: technology that employees build, bring in or use for work without the organisation's approval or knowledge
- Original: drawing on executive interviews: “employees continue to use unauthorized AI tools despite formal restrictions” (p. 11)  
  Paraphrase: the executives they interviewed said that employees keep using unapproved AI tools even when rules forbid them

**1.3 ¶1**
- Original: “a system of rules, practices, processes, and technological tools that are employed to ensure an organization’s use of AI technologies aligns with the organization’s strategies, objectives, and values; fulfills legal requirements; and meets principles of ethical AI followed by the organization” (p. 604)  
  Paraphrase: a set of rules, practices, processes and tools that keeps an organisation's AI use in line with its strategy, the law and its ethical principles
- Original: its elements are “methods of regulating behavior to keep it within acceptable boundaries and enable desirable behavior” (p. 605)  
  Paraphrase: ways of steering behaviour so that it stays within acceptable limits

**1.5 ¶1**
- Original: “Sensemaking involves turning circumstances into a situation that is comprehended explicitly in words and that serves as a springboard into action” (p. 409)  
  Paraphrase: people turn what is happening into a situation they can describe in words and act on

**1.5 ¶3**
- Original: no quote used: whole-work reference to adoption, utilisation and success research  
  Paraphrase: adoption research asks whether and why people take up a technology (cite without page)

**Points added so that every point of the old draft has a place** (marked (+) in the Doc): 1.1 ¶3 assistants can misread intent; closing sentence (analysts now also check analyses they did not write) · 1.2 ¶1 speed explains the urgency; spread across sectors · 1.3 ¶2 BI work produces the outputs behind many decisions · 1.5 ¶1 each incident traced with the same questions · 1.5 ¶2 rule-making side = what reached participants; tool examples (chat assistant, AI feature in an existing tool).

## 6. Checklist for the rewrite (from the reviewer feedback and the style comparison)

- Direct quotes: at most 4 in the chapter (Ain BI-system definition, optionally Gu "analysts' focus", optionally "a continuous state of flux", Haag shadow-IT definition). Everything else paraphrased.
- Page numbers only after direct quotes. No page after a paraphrase.
- No "goes up / went up"; use "is escalated".
- "I argue" / "In my view" / "I suggest": at most two in Ch1.
- No "In other words" or "In short" closers that repeat the paragraph.
- Reason first ("Since …", "Because …", "Due to …") in about one sentence in four, as in your essay.
- At least two "For example / For instance" with a number or a date.
- Keep the aim and the three questions word for word.
- Cross-references stay as section numbers (2.1, 2.6, 3.2 …).

## 7. After you write

Tell me when the chapter is done. I will then (1) check grammar as tracked suggestions, (2) check facts and cross-references against Ch2–Ch6, and (3) compare the chapter's style with your essay using the same measures as before.
