# Chapter 2 – Structure summary for the author's rewrite

Same method as Ch1 (Dec 19, 2026). Google Doc with the plan under each paragraph: https://docs.google.com/document/d/19Ym6s8r2ftcvE8l5pAWD8EhVCAs0jygrmPCL7VDNDIg/edit

The old draft's 30 paragraphs become 37 shorter ones (the six paragraphs over 290 words are split at the points named in the Ch2 revised Doc comments). Every sentence of the old draft falls in exactly one new paragraph, and all 119 direct quotes are assigned (14 marked KEEP). Originals are copied from the verified draft; paraphrases are models only.

## Logic flow

| Section | Question | Hand-over |
|---|---|---|
| 2.1 | How does the literature assume a rule arrives? | top-down, as text, before use → but use may come first |
| 2.2 | What if practice comes first, or the rule is unclear? | rules unknown, ignored or unclear → what do practitioners do next? |
| 2.3 | Ask or act: how is bypass explained? | over-control asserted, not observed; time; act before asking → the asking branch |
| 2.4 | When they ask: rulings and intermediaries | prescribed or named, not observed from below → does anything go back? |
| 2.5 | Is anything escalated? | prescribed, local loops, individuals with standing; theory of voice → the lens |
| 2.6 | Lens and gaps | typology + sensemaking; four gaps → this study |

## Paragraph plans

### 2.1 How does the literature assume rules arrive?

Section job: show how governance models expect a rule to travel: from the top, as text, before use. ~1,200 words.

**¶1 – What the literature means by governance and a rule** · Pattern: DEF · old draft ≈ 189 words  
Points: governance = a way of regulating conduct · Mäntymäki definition (KEEP) + its elements as ways of steering behaviour · Birkstedt builds the review on the same four elements · data governance (source of much vocabulary) framed in parallel: formal policies + compliance checks · these are conceptual, not observed · still, they set what 'rule' means · THIS STUDY: rule = any expectation, written or unwritten, about what BI practitioners may do with GenAI, however it reaches them · For example: document, ruling on a request, blocked tool, colleague's advice  
Sources: `@mantymaki2022definingaigov`, `@birkstedt2023themesgaps`, `@abraham2019datagovframework`
- Original: “a system of rules, practices, processes, and technological tools that are employed to ensure an organization’s use of AI technologies aligns with the organization’s strategies, objectives, and values; fulfills legal requirements; and meets principles of ethical AI followed by the organization” [@mantymaki2022definingaigov, pp. 604–605] – KEEP  
  Paraphrase (model): a set of rules, practices, processes and tools that keeps an organisation's AI use in line with its strategy and values, the law and its ethical principles
- Original: “methods of regulating behavior to keep it within acceptable boundaries and enable desirable behavior” [@mantymaki2022definingaigov, p. 605]  
  Paraphrase (model): ways of steering behaviour so that it stays within acceptable limits and moves in the desired direction
- Original: “formalizes data policies, standards, and procedures and monitors compliance” [@abraham2019datagovframework, p. 426]  
  Paraphrase (model): data governance sets formal data policies, standards and procedures and checks that people follow them

**¶2 – Where rules come from: a hierarchy** · Pattern: LST (four forms – keep the numbers here OR in 2.3 ¶1, not both) · old draft ≈ 237 words  
Points: rule-making placed above the practitioner, in four forms: corporate governance sets principles · data governance adds reporting structures, bodies, a level of decision authority · pattern catalogues: industry/organisation/team levels + ethics committee · enterprise models: strategy tier above organisation and lifecycle tiers · GenAI frameworks state the cascade outright: operational staff follow strategic policies; risk questions from C-level down to practitioners · practitioners = the governed · they implement within limits set by law, norms and clients; power imbalance (Orr & Davis, as cited in Birkstedt) · so: prescribed, not observed · For example: 68 papers, 61 conceptual, 3 empirical  
Sources: `@mantymaki2022definingaigov`, `@abraham2019datagovframework`, `@lu2024raipatterns`, `@ismail2025frameworks`, `@joshi2025resai`, `@lee2024questionbank`, `@batool2024aigov`, `@batool2024rai`, `@birkstedt2023themesgaps`
- Original: “sets the principles through which organizations interpret and enact the desirable behavior of their agents” [@mantymaki2022definingaigov, p. 605]  
  Paraphrase (model): corporate governance sets the principles by which an organisation decides what good conduct by its staff means
- Original: “follow governance policies set at the strategic level” [@joshi2025resai, sec. IV.A]  
  Paraphrase (model): operational staff follow policies set at the strategic level
- Original: “who is being governed” [@batool2024aigov, p. 3]  
  Paraphrase (model): practitioners appear as the people who are governed
- Original: “the parameters are set by legislation, organizational norms and clients” [@birkstedt2023themesgaps, p. 147]  
  Paraphrase (model): law, organisational norms and clients set the limits within which practitioners put ethics into practice

**¶3 – How rules reach people: channels designed, delivery assumed** · Pattern: CON · old draft ≈ 223 words  
Points: code of ethics · communication keeps stakeholders aware; training · GenAI literacy programmes against uploading confidential content · However: only Tallon has fieldwork, from the top: executives explain why policies exist · authors admit they interviewed IT executives, not users → could not find when governance burdens people · Birkstedt: organisations rely on ethics documents and training; effect uncertain · end: the channel is designed, delivery assumed (no 'In other words') · ARG: no check whether a delivered rule is read or acted on  
Sources: `@lu2024raipatterns`, `@abraham2019datagovframework`, `@joshi2025resai`, `@tallon2013informationartifact`, `@birkstedt2023themesgaps`
- Original: “a set of rules that employees should uphold when developing an AI system” [@lu2024raipatterns, p. 173:10]  
  Paraphrase (model): a code of ethics sets out what employees should follow when they build an AI system
- Original: “uploading confidential content into GenAI tools like ChatGPT” [@joshi2025resai, sec. IV.D]  
  Paraphrase (model): literacy programmes should stop staff from putting confidential material into GenAI tools such as ChatGPT
- Original: “why governance policies are written in specific ways so that end users do not try to trivialize, circumvent, or ignore the rules” [@tallon2013informationartifact, p. 165]  
  Paraphrase (model): executives explained the reasons behind policies so that users would not play down, avoid or ignore the rules
- Original: “our interviews involved IT executives rather than users” [@tallon2013informationartifact, p. 168]  
  Paraphrase (model): the authors interviewed IT executives, not users (the same quote is used in 2.6 – keep it as a quote only there)
- Original: “but their effectiveness is uncertain” [@birkstedt2023themesgaps, p. 153]  
  Paraphrase (model): whether these documents and training work is not known

**¶4 – A rule as text, in layers and stages** · Pattern: DEF → CON · old draft ≈ 153 words  
Points: procedural mechanisms: strategy, policies, standards, processes, procedures · responsible AI adds documentation duties (e.g. data life cycle); procedural practices = actions at different levels · preprints extend the layering: five layers, more detail lower down (corporate governance out of scope); processes and sub-processes; each lifecycle phase a checkpoint · so: a rule has a date, an author and a place in a hierarchy · However: no source asks whether the governed can say when it reached them or who issued it  
Sources: `@abraham2019datagovframework`, `@responsibleaigovreview`, `@agarwal2025fivelayer`, `@luna2024paradigms`, `@joshi2025resai`
- Original: “concern a series of actions at different levels” [@responsibleaigovreview, p. 10]  
  Paraphrase (model): procedural practices are sequences of actions at different levels
- Original: “increasingly detailed guidance as one moves down the layers” [@agarwal2025fivelayer, p. 2]  
  Paraphrase (model): the guidance becomes more detailed at each lower layer
- Original: “a governance checkpoint” [@joshi2025resai, sec. IV.E]  
  Paraphrase (model): each lifecycle phase becomes a point where governance checks the work

**¶5 – Jurisdiction adds a level** · Pattern: CEX · old draft ≈ 135 words  
Points: For example: review of 21 documents: EU AI Act, four risk classes, binding, vs voluntary ASEAN guide · no common standard → multinational firms face unclear duties and uneven oversight · risk-based regimes cover more processes than principle- or outcome-based ones · the organisation must translate outside changes for its AI applications · so: one more level, same direction · regulation constrains the organisation; the organisation's rules constrain staff  
Sources: `@ismail2025frameworks`, `@luna2024paradigms`, `@responsibleaigovreview`
- Original: “face unclear obligations and inconsistent oversight” [@ismail2025frameworks, p. 131]  
  Paraphrase (model): firms that work in several countries face unclear duties and uneven supervision
- Original: “must develop appropriate mechanisms to identify external stimuli quickly and accurately and interpret how they affect their AI applications” [@responsibleaigovreview, p. 10]  
  Paraphrase (model): the organisation must notice outside changes quickly and work out what they mean for its AI applications

**¶6 – The sequence assumption: governance comes first** · Pattern: CAU / CEX · old draft ≈ 129 words  
Points: beneath tiers, channels, layers: governance first · anticipatory governance, risks assessed at design · assess behaviour before deployment · governance over the whole lifecycle · frameworks set up before wide deployment · object = an AI system the organisation develops or buys, then deploys · In contrast: a GenAI assistant in a browser passes no gate; may be in use before any rule exists  
Sources: `@ismail2025frameworks`, `@lu2024raipatterns`, `@responsibleaigovreview`, `@weinberg2025faigmoe`
- Original: “well in advance during the design stage” [@ismail2025frameworks, p. 128]  
  Paraphrase (model): ethical risks are assessed early, at the design stage
- Original: “before deploying AI systems in the real world” [@lu2024raipatterns, p. 173:18]  
  Paraphrase (model): a system's behaviour is assessed before it is deployed
- Original: “over the entire lifecycle” [@responsibleaigovreview, p. 6]  
  Paraphrase (model): throughout the whole lifecycle
- Original: “are established before widespread deployment” [@weinberg2025faigmoe, p. 10]  
  Paraphrase (model): frameworks are put in place before wide deployment

**¶7 – One doubt and the counter-evidence; close 2.1** · Pattern: CON · old draft ≈ 171 words  
Points: one doubt + one counterpoint (+ one from outside AI) · principles-first may backfire, clash with how the organisation works · Rakova's interviewees (responsible AI workers): information spread through personal ties; used ties to find their way in hidden structures · outside AI: UK utility restructuring (two papers): middle managers' readings came mostly from informal talk among peers · close: models assume the rule comes first and arrives as text; open: a rule landing on use already under way, and through whom it travels → 2.2 (no 'To sum up', no 'In my view')  
Sources: `@responsibleaigovreview`, `@rakova2021practitionerperspectives`, `@balogun2005changerecipient`, `@balogun2004restructuring`
- Original: “a principles-first approach may prove counterproductive and incompatible with the organizational modus operandi” [@responsibleaigovreview, p. 7]  
  Paraphrase (model): starting from principles may backfire and clash with how the organisation actually works
- Original: “obscured organizational structures” [@rakova2021practitionerperspectives, p. 7:15]  
  Paraphrase (model): organisational structures that were hard to see
- Original: “primarily from lateral, informal social processes of interaction between themselves” [@balogun2005changerecipient, p. 1574]  
  Paraphrase (model): mostly from informal conversations among the middle managers themselves

### 2.2 When practice comes first, and when rules are unclear

Section job: show that use may come before the rule, and that an existing rule may be unknown, ignored or unclear. ~1,050 words.

**¶1 – Practice may come first: the shadow IT explanation** · Pattern: CON · old draft ≈ 116 words  
Points: 2.1: rule first · However: research on unsanctioned technology suggests the reverse · use without approval is older than AI; definition in 1.2 · Haag: users who see approved IT or policies as obstacles create workarounds · here practice answers a rule already in place; the workaround keeps work going  
Sources: `@haag2017shadowit`
- Original: “create a workaround to circumvent the perceived obstacle” [@haag2017shadowit, p. 470]  
  Paraphrase (model): users who see the approved IT or the policy as an obstacle can find a way around it

**¶2 – GenAI: the rule may arrive after use** · Pattern: CEX · old draft ≈ 96 words  
Points: GenAI order differs: browser tool reaches the analyst first (1.2) · fieldwork shows the reverse order: For example, one firm: almost all employees had data access while small; restrictions came as it grew · data, not GenAI, but the same sequence  
Sources: `@papagiannidis2023towardaigov`

**¶3 – An existing rule may be unknown** · Pattern: CEX (numbers) · old draft ≈ 118 words  
Points: Silic survey: awareness of an approval requirement, mean 4.4 of 7 · authors: many unaware or unsure · training received 3.2 vs importance 5.8 · close (reason first fits): by the time a rule is written, some already use the tool, others do not know the rule  
Sources: `@silic2025shadowai`

**¶4 – An arriving rule does not settle practice: drift and token compliance** · Pattern: CON · old draft ≈ 254 words  
Points: studies of existing rules find drift and token compliance · Silic: governance as a negotiated process in informal routines and culture · However: rests on executives · closer look: non-champion preprint (CHI 2026): governance team coached, explained, monitored · data scientists disengaged, box-ticking · one developer: templates only if mandated; another team filled them in afterwards for clients · templates as a record for others, not a way of thinking about risk · authors: mechanisms need buy-in · Still: templates added work; a GenAI rule restricts a wanted tool → engagement may differ (state plainly)  
Sources: `@silic2025shadowai`, `@stickystories2025`
- Original: “a dynamic, negotiated process embedded in informal routines and organizational culture” [@silic2025shadowai, p. 11]  
  Paraphrase (model): governance as an ongoing, negotiated process that lives in informal routines and culture
- Original: “completing only minimal tasks to ‘check-the-box’ when directly asked by their managers” [@stickystories2025, p. 8]  
  Paraphrase (model): data scientists did only the minimum, ticking boxes when their managers asked
- Original: “carefully designed and actively supported governance mechanisms still require practitioner buy-in” [@stickystories2025, p. 8]  
  Paraphrase (model): even well-designed and well-supported mechanisms need practitioners to accept them

**¶5 – An unclear rule as a sensemaking cue** · Pattern: DEF · old draft ≈ 123 words  
Points: harder case: the rule exists but does not settle the case · rules cannot cover every situation (air traffic control; Hughes et al., as cited in Weick) · ambiguous cues trigger sensemaking (Maitlis) · 2.6 adopts this reading · an unclear rule asks the practitioner to work out its meaning for this case, then act on that reading (no 'In other words')  
Sources: `@weick2005organizing`, `@maitlis2014sensemaking`
- Original: “which can never cover every circumstance and condition” [@weick2005organizing, p. 418]  
  Paraphrase (model): rules can never cover every situation

**¶6 – Two defaults observed – in responsible AI work only** · Pattern: CEX · old draft ≈ 174 words  
Points: observed only in responsible AI work · non-champion study: 'no responsible AI concerns' (KEEP) · authors' guess: media framed fairness around gender and race → other risks (privacy) overlooked · where guidance was silent, they assumed none · Rakova: misaligned incentives → ad hoc work on own values · two defaults: assume no concern, or own judgement · Yet: duties they took on, not rules that limit their own tool use  
Sources: `@stickystories2025`, `@rakova2021practitionerperspectives`
- Original: “there are no responsible AI concerns for this project” [@stickystories2025, p. 7] – KEEP  
  Paraphrase (model): a data scientist said at once that the project raised no responsible AI concerns
- Original: “doing ad hoc work based on their own values and personal assessment of relative importance” [@rakova2021practitionerperspectives, p. 7:15]  
  Paraphrase (model): practitioners worked ad hoc, guided by their own values and their own sense of what mattered

**¶7 – What stays open; hand over to 2.3** · Pattern: LST → ARG · old draft ≈ 182 words  
Points: literature records (a) practice before rules, but via executives or for data access; (b) disengagement, but from rules that add work; (c) defaults when guidance is silent · However: not whether a practitioner stops, asks or carries on · ARG: this choice matters – the same unclear rule can lead to a question, a guess or no change · BI practitioners handle company data → each outcome has a different consequence · → 2.3 (no 'To sum up')  
Sources: none

### 2.3 Asking or acting: explanations of bypass

Section job: show that bypass is explained as a reaction to over-control, but this is asserted, not observed; time and sensemaking offer other reasons. ~1,000 words.

**¶1 – The over-control explanation, in three forms** · Pattern: LST · old draft ≈ 205 words  
Points: one main explanation: too much control · three forms: CISO: over-control creates more risk because people go around controls; users act on their own (KEEP) · data governance: the point where users feel constrained is unknown; bureaucracy could limit innovation and push bypass · Haag: blocking may push shadow IT into secrecy (vicious circle) – a topic for future research, not a finding  
Sources: `@tallon2013informationartifact`, `@abraham2019datagovframework`, `@haag2017shadowit`
- Original: “we will over-control and constrain and then we’ll generate actually more risk since people will go around the controls” [@tallon2013informationartifact, p. 167] – KEEP  
  Paraphrase (model): over-controlling creates more risk, because people go around the controls
- Original: “to go out and do it on their own” [@tallon2013informationartifact, p. 167]  
  Paraphrase (model): users will act on their own
- Original: “limiting data-led innovations and motivating users to bypass policies” [@abraham2019datagovframework, p. 434]  
  Paraphrase (model): by holding back data-driven innovation and pushing users to bypass policies
- Original: “may not limit shadow IT, but rather reinforce it by pushing shadow IT usage into secrecy” [@haag2017shadowit, p. 472]  
  Paraphrase (model): blocking shadow IT may strengthen it, because use goes underground

**¶2 – GenAI frameworks: concern without a cause** · Pattern: CEX · old draft ≈ 104 words  
Points: preprint white paper: staff may deploy AI tools on their own, bypassing controls · remedy: sandboxes instead of uncontrolled outside tools + usage policies limiting outside tools for sensitive tasks · so: asserted by an executive, proposed as a hypothesis, or implied by a remedy · none observes it among the people who go around rules  
Sources: `@joshi2025resai`
- Original: “bypassing any established governance controls” [@joshi2025resai, sec. I.C.2]  
  Paraphrase (model): skipping the governance controls in place
- Original: “rather than relying on external, uncontrolled tools” [@joshi2025resai, sec. IV.D]  
  Paraphrase (model): instead of external tools that nobody controls

**¶3 – The evidence comes from above** · Pattern: CON · old draft ≈ 232 words  
Points: Tallon: no user resentment found; but they spoke to executives → point of over-governance hard to find · Silic: executives say non-approved tools are hard to prevent; staff use personal devices even when blocked · shows bypass is possible and known · However: not why, nor whether the block came before or after use · survey asks about awareness, use, security, training – not bypass · Silic doubt the reaction story: old typologies (static, compensatory, subversive) vs AI use that often starts unplanned · close: the over-control claim rests on executives; the one shadow-AI study casts doubt (plain, no 'In my view')  
Sources: `@tallon2013informationartifact`, `@silic2025shadowai`
- Original: “employees can still access ChatGPT and other AI apps on their personal devices, even if we block them internally” [@silic2025shadowai, p. 9]  
  Paraphrase (model): employees can use ChatGPT and other AI apps on their own devices even when the company blocks them
- Original: “static, compensatory, or subversive (e.g., bypassing restrictions for productivity gains)” [@silic2025shadowai, p. 7 (previous citation)]  
  Paraphrase (model): older typologies treat unauthorised IT use as fixed, compensating or rebellious, for example working around restrictions to be more productive
- Original: “often emerges unintentionally” [@silic2025shadowai, p. 11]  
  Paraphrase (model): AI tool use often starts without anyone planning it

**¶4 – Time as a second force; acting before asking** · Pattern: CEX → CAU · old draft ≈ 215 words  
Points: time works whatever the strictness · non-champion study: responsible AI topics ranked below client deadlines; templates mostly ignored · passive neglect, not defiance · Rakova: time pressure → short-term, measurable goals · neither concerns a tool-limiting rule; but under pressure, duties gave way · sensemaking: 'what's going on here?' → 'what do I do next?' (KEEP both) · action and talk in cycles · so: the action may come first; the reading of the rule forms later, when explaining  
Sources: `@stickystories2025`, `@rakova2021practitionerperspectives`, `@weick2005organizing`
- Original: “consistently treated as low-risk compared to client deadlines” [@stickystories2025, p. 7]  
  Paraphrase (model): responsible AI topics were always seen as less important than client deadlines
- Original: “largely ignored” [@stickystories2025, p. 7]  
  Paraphrase (model): mostly not used
- Original: “time pressure within fast-paced development cycles leads individuals to focus on short-term and easier to measure goals” [@rakova2021practitionerperspectives, p. 7:13]  
  Paraphrase (model): time pressure pushes people towards short-term goals that are easy to measure
- Original: “what’s going on here?” [@weick2005organizing, p. 412] – KEEP  
  Paraphrase (model): what is happening here?
- Original: “what do I do next?” [@weick2005organizing, p. 412] – KEEP  
  Paraphrase (model): what should I do next?
- Original: “action and talk are treated as cycles rather than as a linear sequence” [@weick2005organizing, p. 412]  
  Paraphrase (model): action and talk alternate in cycles instead of following one fixed order

**¶5 – Two open questions; hand over to 2.4** · Pattern: LST · old draft ≈ 257 words  
Points: (1) sequence: use before any rule vs use continued around a rule · over-control fits only the second · vicious circle sits between: staff who already use shadow IT when a restriction arrives · surveys and executive interviews cannot separate them (2.6) · ARG: the distinction matters, different explanations · (2) the choice: ask, or act on one's own reading; deadlines push to act; not observed for tool-limiting rules · link: does an early user later ask, or carry on? · close: bypass explained as reaction, asserted not observed; pre-rule vs around-rule not separated → 2.4 (no 'To sum up')  
Sources: `@haag2017shadowit`
- Original: “who already use shadow IT” [@haag2017shadowit, p. 472]  
  Paraphrase (model): employees who already use shadow IT

### 2.4 Rulings and the people in between

Section job: show that rulings and intermediaries are prescribed or named, but not observed from the practitioner's side. ~960 words.

**¶1 – Rulings: where they could come from** · Pattern: DEF → CEX · old draft ≈ 278 words  
Points: asking → a ruling · THIS STUDY: ruling = a decision on one request or case, vs a rule for all cases · prescribed bodies: ethics committee advises after review; may lack expertise · data stewards turn requirements into specifications; governance office coordinates issues · escalation process → 2.5 · observed route: one firm: gates, ask the system's supervisor for permission; data scientists and developers had near-full access · told by technical staff; data, not GenAI · Tallon: a CIO: rules may need negotiation with users · so: known where rulings could come from · However: designed or reported from above  
Sources: `@lu2024raipatterns`, `@abraham2019datagovframework`, `@papagiannidis2023towardaigov`, `@tallon2013informationartifact`
- Original: “provides feedback and guidance to the project team after reviewing the proposal” [@lu2024raipatterns, p. 173:10]  
  Paraphrase (model): an ethics committee reviews a proposal and then advises the project team
- Original: “can translate those requirements into technical specifications” [@abraham2019datagovframework, p. 428]  
  Paraphrase (model): data stewards turn requirements into technical specifications
- Original: “employees had to ask for permission from the supervisor of the system” [@papagiannidis2023towardaigov, p. 132]  
  Paraphrase (model): employees had to ask the system's supervisor for permission
- Original: “basically everything” [@papagiannidis2023towardaigov, p. 132]  
  Paraphrase (model): almost full access
- Original: “some form of active negotiation with users” [@tallon2013informationartifact, p. 165]  
  Paraphrase (model): setting governance rules may require negotiating with users

**¶2 – Intermediaries: named, not studied** · Pattern: DEF → CON → ARG · old draft ≈ 219 words  
Points: THIS STUDY: intermediary = anyone who passes on, interprets or decides on a rule between those who write it and those who follow it · named, not studied · Birkstedt: analytics translators mentioned, roles hardly discussed (KEEP); call to study the whole stakeholder network · call not answered in these sources · Rakova: escalation to management emerging, not common; hoped for channels so people know where to look · a known route was a wish (no 'In other words') · ARG: the intermediary is the least examined part, yet the first part a practitioner who asks meets  
Sources: `@birkstedt2023themesgaps`, `@rakova2021practitionerperspectives`
- Original: “there is little discussion of their roles in AIG” [@birkstedt2023themesgaps, p. 156] – KEEP  
  Paraphrase (model): their roles in AI governance are hardly discussed
- Original: “the entire ecology or network of AIG stakeholders should be studied” [@birkstedt2023themesgaps, p. 156]  
  Paraphrase (model): the whole network of AI governance stakeholders should be studied
- Original: “escalation of responsible AI issues to management” [@rakova2021practitionerperspectives, p. 7:14]  
  Paraphrase (model): raising responsible AI issues with management
- Original: “so that people know where to look and how to share information” [@rakova2021practitionerperspectives, p. 7:16]  
  Paraphrase (model): so that people know where to find and share information

**¶3 – Where to look: peers and plausibility** · Pattern: CON · old draft ≈ 246 words  
Points: a ruling from above = sensegiving (2.5, 2.6) · However: change-recipient research: not the only or strongest influence · utility case: senior actions symbolic; peers' actions, language, shared experience more direct · lateral, informal interaction → intended and unintended outcomes · a ruling means different things: sensemaking is not about truth (KEEP) · people settle on a plausible reading; plausible to managers, often not to employees · so: read differently by giver, receiver, and colleagues at second hand · limit: middle managers in a utility; lenses, not evidence about AI rules  
Sources: `@balogun2004restructuring`, `@balogun2005changerecipient`, `@weick2005organizing`
- Original: “have a more direct impact on change outcomes” [@balogun2004restructuring, p. 545]  
  Paraphrase (model): peers' actions, language and shared experiences affect the outcome of change more directly
- Original: “is not about truth and getting it right” [@weick2005organizing, p. 415] – KEEP  
  Paraphrase (model): sensemaking is not about finding the truth
- Original: “what is plausible for one group, such as managers, often proves implausible for another group, such as employees” [@weick2005organizing, p. 415]  
  Paraphrase (model): what seems plausible to managers often does not seem plausible to employees

**¶4 – Does a ruling outlive its case? Working rule; hand over to 2.5** · Pattern: LST · old draft ≈ 215 words  
Points: governance described as continuously changing (1.2, 2.5) · but no account of how one decision becomes an expectation for the next · THIS STUDY: working rule = the rule a practitioner actually acts on; from a document, an earlier ruling, a colleague or own judgement · three questions: who answers – intermediary or rule-maker? does a ruling stay with the case or become a working rule, and for whom? when document and ruling both exist, which is acted on? · reason first: since a working rule may never be written down, documents cannot answer; need practitioners' own case accounts · → 2.5 (no 'To sum up', no 'In my view')  
Sources: none

### 2.5 Is anything escalated?

Section job: show that upward flow is prescribed, observed loops stay local, and change depends on individuals; theory explains why voice may or may not travel. Heading changed from 'Does anything go up?' (feedback point 1). ~1,500 words.

**¶1 – Upward flow prescribed; 'feedback' in three senses** · Pattern: LST · old draft ≈ 244 words  
Points: upward flow prescribed almost everywhere · However: 'feedback' (word under discussion) has three senses: (1) the system learns from use; governance should evolve with it · (2) regulation revises itself (addressed to regulators) · (3) people raise matters with rule-setters: escalation process to higher authority; stakeholders give feedback on policy changes; employees empowered to raise concerns · GenAI frameworks go further: top-down + bottom-up; individuals report concerns or start changes; feedback loops in every phase – all three preprints · peer-reviewed: one data governance review + one call · all prescribed (no 'In short')  
Sources: `@janssen2025responsiblegenai`, `@taeihagh2025govgenai`, `@abraham2019datagovframework`, `@responsibleaigovreview`, `@joshi2025resai`, `@weinberg2025faigmoe`
- Original: “feedback” [@None, ]  
  Paraphrase (model): (a word under discussion, not a quotation: keep the quotation marks, no page)
- Original: “Once humans use GenAI, the system will learn from usage, resulting in feedback loops” [@janssen2025responsiblegenai, p. 44]  
  Paraphrase (model): as people use GenAI, the system learns from that use, which creates feedback loops
- Original: “as the system evolves, governance should also evolve and consider the new situation” [@janssen2025responsiblegenai, p. 44]  
  Paraphrase (model): governance should change as the system changes
- Original: “an adaptive approach that facilitates iteratively responding to new risks and challenges swiftly” [@taeihagh2025govgenai, p. 7]  
  Paraphrase (model): regulators should respond to new risks quickly and repeatedly
- Original: “an escalation process helps to address issues to higher levels of authority” [@abraham2019datagovframework, p. 430]  
  Paraphrase (model): an escalation process sends issues to higher levels of authority
- Original: “enables stakeholders to give feedback, e.g. concerning policy changes to meet new business requirements” [@abraham2019datagovframework, p. 430]  
  Paraphrase (model): this lets stakeholders give feedback, for example on policy changes for new business needs
- Original: “empower their employees to raise questions or concerns about AI systems” [@responsibleaigovreview, p. 14]  
  Paraphrase (model): employees should be able to raise questions or concerns about AI systems
- Original: “top-down policies and bottom-up feedback” [@joshi2025resai, sec. IV.C]  
  Paraphrase (model): policies from the top combined with feedback from below
- Original: “report concerns or initiate changes themselves” [@joshi2025resai, sec. IV.D]  
  Paraphrase (model): individuals should be able to report concerns or start changes themselves
- Original: “feedback loops and iteration mechanisms” [@weinberg2025faigmoe, p. 9]  
  Paraphrase (model): feedback loops and repeated revision built into each phase

**¶2 – Observed loops adjust a system, not the rules** · Pattern: CEX · old draft ≈ 242 words  
Points: For example: public agency ML lab: periodic reviews gather feedback, applications adjusted · caseworkers could change thresholds; muting a model a cultural factor · even there, dialogue with caseworkers was hard · preprint: complaint that questions were excessive → instrument revised · both real, both local; nothing reached rule-setters · public case predates GenAI; agency built its own systems → loop between builders and users of one application · In contrast: a usage rule for a bought GenAI tool has no such pair · so: these loops say nothing about how people bound by a usage rule are heard (plain)  
Sources: `@asatiani2020blackbox`, `@lee2024questionbank`
- Original: “collecting feedback from application users and from data scientists on the algorithms’ operation, with the functionality being adjusted accordingly” [@asatiani2020blackbox, p. 275]  
  Paraphrase (model): periodic reviews gathered feedback from users and data scientists, and the applications were adjusted
- Original: “the ability to mute a model or change the threshold” [@asatiani2020blackbox, p. 273]  
  Paraphrase (model): being able to switch a model off or change its threshold
- Original: “the difficult part has been to get the dialogue with the case workers” [@asatiani2020blackbox, p. 274]  
  Paraphrase (model): getting a dialogue going with the caseworkers was hard
- Original: “seemed excessive” [@lee2024questionbank, p. 14]  
  Paraphrase (model): the questions felt like too many

**¶3 – No channel found, or a low priority** · Pattern: LST · old draft ≈ 195 words  
Points: (a) 2025 review: research lacking on rights and responsibilities for vertical decisions (KEEP) · (b) non-champion preprint: champions designed structures, data scientists disengaged; no route from their views to the designers · (c) small preprint survey of 44 professionals (networks, LinkedIn): stakeholder engagement chosen least often · (d) Silic recommend committees that adapt policies on frontline feedback, but measure no channel · close: absence partly of research, partly in the organisations; cannot be separated (plain)  
Sources: `@responsibleaigovreview`, `@stickystories2025`, `@agenticaiperceptions2025`, `@silic2025shadowai`
- Original: “lack of research identifying how rights and responsibilities should be assigned for vertical decision-making” [@responsibleaigovreview, p. 11] – KEEP  
  Paraphrase (model): research has not shown how rights and responsibilities should be divided for decisions up and down the hierarchy
- Original: “the least selected option” [@agenticaiperceptions2025, pp. 4, 14]  
  Paraphrase (model): respondents chose it least often
- Original: “adapt policies dynamically based on frontline tool adoption and feedback loops” [@silic2025shadowai, p. 12]  
  Paraphrase (model): committees should change policies in response to how frontline staff adopt tools, using feedback loops

**¶4 – Upward change rests on committed individuals with standing** · Pattern: CEX · old draft ≈ 196 words  
Points: Rakova: full-time responsible AI team in several cases set up only after volunteer bias investigations; champions' grassroots advocacy made it a company priority · conclusion: individuals, not processes or structures, drive proactive practice (KEEP) · being heard depended on rank: seniority vs volunteer who met people unwilling to be examined · fragile: accountability rests on one person's resources and power · so: individuals with standing, not a channel (no 'In short') · However: initiatives they took on, not rules imposed on them  
Sources: `@rakova2021practitionerperspectives`
- Original: “only catalyzed by the results from volunteer-led investigations of potential bias issues” [@rakova2021practitionerperspectives, p. 7:11]  
  Paraphrase (model): a full-time team was in several cases set up only after volunteers found bias problems
- Original: “grassroots actions and internal advocacy with leadership” [@rakova2021practitionerperspectives, p. 7:11]  
  Paraphrase (model): champions' grassroots work and lobbying of leaders
- Original: “individuals rather than organizational processes or structures remain the engine of proactive practices” [@rakova2021practitionerperspectives, p. 7:11] – KEEP  
  Paraphrase (model): individuals, not processes or structures, drive proactive practice
- Original: “were heard on account of their seniority” [@rakova2021practitionerperspectives, p. 7:14]  
  Paraphrase (model): senior staff were listened to because of their rank
- Original: “People weren’t open for scrutinization” [@rakova2021practitionerperspectives, p. 7:14]  
  Paraphrase (model): people did not want their work examined
- Original: “relies on the individual’s own resources, interests, and situational power rather than scalable and systemic organizational structures” [@rakova2021practitionerperspectives, p. 7:14]  
  Paraphrase (model): accountability depends on what one person can bring, not on organisational structures that scale

**¶5 – Why voice travels or not (1): employee voice** · Pattern: DEF → CEX · old draft ≈ 170 words  
Points: three bodies of theory, none about AI rules · voice = internal and upward (Morrison) · people speak up when it seems safe and effective · on what comes back: no explanation for not acting → voice seen as less safe, less voice; a sensitive explanation → more voice · formal mechanisms may make people selective: share helpful ideas, hold back disruptive ones · call: how informal voice depends on formal channels (drop 'First/Second' here; join)  
Sources: `@morrison2023voicesilence`
- Original: “internal and upward voice behavior” [@morrison2023voicesilence, p. 80]  
  Paraphrase (model): voice that goes upward inside the organisation
- Original: “when they perceive that doing so will be safe and effective” [@morrison2023voicesilence, p. 85]  
  Paraphrase (model): when they think it is safe and will have an effect
- Original: “might cause employees to be selective in what they express” [@morrison2023voicesilence, p. 94]  
  Paraphrase (model): formal channels may make employees choose carefully what they say
- Original: “by the presence or absence of formal voice channels” [@morrison2023voicesilence, p. 99]  
  Paraphrase (model): by whether formal voice channels exist

**¶6 – Why voice travels or not (2): issue selling** · Pattern: DEF → CON · old draft ≈ 127 words  
Points: issue selling definition (KEEP) · propositions about middle managers: more selling when top management seems supportive and open, and when the seller has a solution · framing an issue as top management's responsibility → seller loses credibility · However: the model ends at attention; attention as a precursor; the step to action left unexamined  
Sources: `@dutton1993issueselling`
- Original: “individuals’ behaviors that are directed toward affecting others’ attention to and understanding of issues” [@dutton1993issueselling, p. 398] – KEEP  
  Paraphrase (model): efforts by individuals to shape what others notice and how they understand issues
- Original: “when top management is perceived as more supportive and open” [@dutton1993issueselling, p. 409]  
  Paraphrase (model): when top management seems supportive and open
- Original: “can identify a solution to attach to the issue” [@dutton1993issueselling, p. 410]  
  Paraphrase (model): when the seller can offer a solution with the issue
- Original: “will lose credibility for future selling attempts” [@dutton1993issueselling, p. 414]  
  Paraphrase (model): the seller may lose credibility for later attempts
- Original: “a necessary precursor” [@dutton1993issueselling, pp. 404, 421]  
  Paraphrase (model): attention comes first, before any action

**¶7 – Why voice travels or not (3): sensegiving from below** · Pattern: CON · old draft ≈ 145 words  
Points: sensegiving = trying to shape how others make sense of change (Gioia) → second lens in 2.6 · original study: stakeholders' sensegiving changed the vision a little · However: change led from the top, framed around the CEO · Rouleau: middle managers' sensegiving practices related to issue selling · However: aimed at clients, not senior managers · so: sensegiving from below answers a change others started ≠ raising a concern about a rule  
Sources: `@gioia1991sensemaking`, `@rouleau2005micropractices`
- Original: “the sensegiving activities of the various stakeholders also leads to some modifications to the espoused vision” [@gioia1991sensemaking, p. 443]  
  Paraphrase (model): stakeholders' sensegiving also changed the vision a little
- Original: “the CEO’s primary role in instigating the strategic change process” [@gioia1991sensemaking, p. 433]  
  Paraphrase (model): the CEO's leading role in starting the change

**¶8 – Questions for SQ2; why 'nothing is escalated' is an answer** · Pattern: LST → ARG · old draft ≈ 169 words  
Points: questions, not expectations · does anything leave the practitioner's level, and how far? · what comes back: yes/no, explanation, new rule, nothing · if nothing was escalated: no route, or a route not used? reasons like Morrison's safety and efficacy judgements? · linked: an unexplained refusal makes the next concern less likely; one answer may decide whether a second request is made · does issue selling apply to analysts without managerial standing? · ARG: finding that nothing travels answers as fully, because the route is prescribed but almost never looked for  
Sources: none

### 2.6 What lens does the literature offer, and what does it leave unstudied?

Section job: set out the two lenses, then the four gaps that this study fills. ~1,050 words.

**¶1 – First lens: structural, procedural and relational practices** · Pattern: DEF · old draft ≈ 195 words  
Points: typology recurs from IT to AI governance · Tallon: 37 executives, 30 organisations: structural, procedural, relational practices · Abraham uses it for data governance · Papagiannidis 2023: three firms, main dimensions, model built around it · Papagiannidis 2025 defines: structural = decision roles; procedural = how governance is carried out; relational = links among employees · used as a lens, not fixed codes · three readings of a rule: who decided, how it was meant to be carried out, through whom it travelled (no 'In my view') · the review asks for the third reading through informal channels  
Sources: `@tallon2013informationartifact`, `@abraham2019datagovframework`, `@papagiannidis2023towardaigov`, `@responsibleaigovreview`
- Original: “a range of structural, procedural, and relational practices used to govern information” [@tallon2013informationartifact, p. 142]  
  Paraphrase (model): executives used structural, procedural and relational practices to govern information
- Original: “the main dimensions” [@papagiannidis2023towardaigov, p. 135]  
  Paraphrase (model): the main dimensions
- Original: “roles and responsibilities for decision-making” [@responsibleaigovreview, p. 10]  
  Paraphrase (model): who has which decision-making role
- Original: “the different links among employees within and outside the organization” [@responsibleaigovreview, p. 10]  
  Paraphrase (model): the links between employees inside and outside the organisation
- Original: “should also be examined through the informal channels through which they are diffused and executed” [@responsibleaigovreview, p. 14]  
  Paraphrase (model): relational practices should also be studied through the informal channels that spread them

**¶2 – Second lens: sensemaking and sensegiving** · Pattern: DEF · old draft ≈ 163 words  
Points: typology shows what reaches the practitioner, not how it is read · second lens: sensemaking (Weick definition, KEEP) · triggered by ambiguous cues (Maitlis); an unclear rule = such a cue · sensegiving = steering others' sensemaking towards a preferred view (Gioia) · Gioia: stakeholders also sent their understanding back to the top · so: typology classifies what reaches; sensemaking describes how it is read and acted on; sensegiving names what is sent back up  
Sources: `@weick2005organizing`, `@maitlis2014sensemaking`, `@gioia1991sensemaking`
- Original: “comprehended explicitly in words and that serves as a springboard into action” [@weick2005organizing, p. 409] – KEEP  
  Paraphrase (model): people turn what happens into a situation they can put into words and act on
- Original: “for which the meaning is ambiguous and/or outcomes uncertain” [@maitlis2014sensemaking, p. 70]  
  Paraphrase (model): cues whose meaning or outcome is unclear
- Original: “the process of attempting to influence the sensemaking and meaning construction of others toward a preferred redefinition of organizational reality” [@gioia1991sensemaking, p. 442]  
  Paraphrase (model): trying to steer how others make sense of things towards a preferred view

**¶3 – Gap 1: the governed are absent** · Pattern: CEX (numbers) · old draft ≈ 245 words  
Points: 36 governance sources screened; 28 or 29 (78–81%) have no account of how staff receive AI governance · the range: one information-governance study reports users through executives (3.7) · authors name the gap: how individuals enact governance; individual's role overlooked; interviews and ethnography can help · However: fieldwork reaches staff second-hand: Tallon's executives (KEEP 'our interviews involved IT executives rather than users'); Papagiannidis 2023 respondents in key positions → resistance reported by developers · outside the 36: Balasooriya (sensemaking + AI): CEO, top and middle managers of two manufacturers; may have missed tensions and resistance · keep the count the same as 1.3 and 3.7  
Sources: `@birkstedt2023themesgaps`, `@responsibleaigovreview`, `@mantymaki2022definingaigov`, `@tallon2013informationartifact`, `@papagiannidis2023towardaigov`, `@balasooriya2026sensemaking`
- Original: “how individuals enact AIG practices” [@birkstedt2023themesgaps, p. 158]  
  Paraphrase (model): how individuals carry out AI governance
- Original: “the role of the individual within an organization has been largely overlooked” [@responsibleaigovreview, p. 14]  
  Paraphrase (model): the individual's role in the organisation has been mostly overlooked
- Original: “in-depth interviews and ethnographic studies can provide such understanding” [@mantymaki2022definingaigov, p. 607]  
  Paraphrase (model): in-depth interviews and ethnography can give this understanding
- Original: “our interviews involved IT executives rather than users” [@tallon2013informationartifact, p. 168] – KEEP  
  Paraphrase (model): the interviews were with IT executives, not users
- Original: “a key position in the firm, for example, managers and leading developers” [@papagiannidis2023towardaigov, p. 127]  
  Paraphrase (model): respondents in key positions, such as managers and lead developers
- Original: “refused to use the new technologies” [@papagiannidis2023towardaigov, p. 131]  
  Paraphrase (model): employees who would not use the new technologies
- Original: “the tensions, failures, or resistance that often accompany digital transformation efforts” [@balasooriya2026sensemaking, p. 7926]  
  Paraphrase (model): the tensions, failures or resistance that often come with digital change

**¶4 – Gap 2: carriers studied, not recipients** · Pattern: CON → ARG · old draft ≈ 177 words  
Points: closest analogue Rakova: people in responsible AI work; 26 = 15 official roles + 11 volunteers → carriers · In contrast: non-champion preprint, one organisation: templates seen as extra paperwork · ARG: ordinary analysts who receive a rule restricting a wanted tool sit between these; not studied as recipients · However: change-recipient research questions passivity: members are not passive receivers (Maitlis) · Balogun & Johnson: recipients create change (KEEP); the term may mislead  
Sources: `@rakova2021practitionerperspectives`, `@stickystories2025`, `@maitlis2014sensemaking`, `@balogun2004restructuring`
- Original: “related to the field of responsible AI” [@rakova2021practitionerperspectives, p. 7:7]  
  Paraphrase (model): people whose work related to responsible AI
- Original: “extra paperwork” [@stickystories2025, secs. 3.1–3.2]  
  Paraphrase (model): extra paperwork
- Original: “are not simply passive recipients of meaning” [@maitlis2014sensemaking, p. 78]  
  Paraphrase (model): members are not just passive receivers of meaning
- Original: “change recipients create change” [@balogun2004restructuring, p. 546] – KEEP  
  Paraphrase (model): recipients also create change
- Original: “with its implication of passive acceptance, may be inappropriate” [@balogun2004restructuring, p. 546]  
  Paraphrase (model): the term suggests passive acceptance and may be wrong

**¶5 – Gap 3: bypass surveyed, not traced** · Pattern: CEX · old draft ≈ 133 words  
Points: Silic: survey of 140 IT professionals and executives (analysts to senior managers) + eight executive interviews [footnote: abstract and introduction say ten; follow the body] · 'governance drift zone' (KEEP term): policies exist but do not fit informal, emerging AI use · However: evidence of bypass comes from executives, who accept Shadow AI cannot be fully controlled · authors concede they may understate mid-level managers' and employees' problems · a cross-sectional survey cannot show before-rule vs around-rule (2.3)  
Sources: `@silic2025shadowai`
- Original: “140 IT professionals and executives” [@silic2025shadowai, p. 6]  
  Paraphrase (model): 140 IT professionals and executives
- Original: “roles ranging from analysts to senior managers” [@silic2025shadowai, p. 6]  
  Paraphrase (model): from analysts to senior managers
- Original: “governance drift zone” [@silic2025shadowai, pp. 11–12] – KEEP  
  Paraphrase (model): (key term – keep in quotation marks)
- Original: “a condition in which policies exist, but fail to align with the informal, emergent nature of AI tool use” [@silic2025shadowai, pp. 11–12]  
  Paraphrase (model): policies exist but do not fit the informal, emerging way AI tools are used
- Original: “recognized that Shadow AI cannot be fully controlled” [@silic2025shadowai, p. 10]  
  Paraphrase (model): executives accepted that Shadow AI cannot be fully controlled
- Original: “may underrepresent challenges faced by mid-level managers or employees” [@silic2025shadowai, p. 13]  
  Paraphrase (model): the findings may understate the problems of mid-level managers and employees

**¶6 – Gap 4: the setting; what this study does; close the chapter** · Pattern: CAU / plain · old draft ≈ 89 words  
Points: no field study takes BI work as its setting · BI appears only as dashboard tooling in energy firms (Papagiannidis 2023) · therefore: BI practitioners as recipients of GenAI rules; their own accounts, anchored in incidents · close: the questions from 2.1–2.5 stay open for the data (the one chapter closer you may keep)  
Sources: `@papagiannidis2023towardaigov`

## Source cards

- `@abraham2019datagovframework` – Abraham, Schneider & vom Brocke (2019) – review of 145 publications. Argues: data governance needs a whole framework; structural, procedural and relational mechanisms; open question when governance starts to constrain users.
- `@agarwal2025fivelayer` – Agarwal & Nene (2025) – preprint; five-layer framework. Argues: regulation lacks detailed procedural guidance; layers give more detail as one moves down.
- `@agenticaiperceptions2025` – Ackerman (2025) – preprint; survey of 44 AI professionals. Argues: perceptions of agentic AI shape responsible AI practice; stakeholder engagement chosen least often.
- `@asatiani2020blackbox` – Asatiani et al. (2020) – case study of a public agency's ML lab (Danish Business Authority). Argues: explainability needs organisational work; feedback adjusted applications locally.
- `@balasooriya2026sensemaking` – Balasooriya & Sedera (2026) – two Australian manufacturers, sensemaking lens. Argues: firms make sense of and embed AI for sustainability; heard top and middle managers only.
- `@balogun2004restructuring` – Balogun & Johnson (2004) – same utility case. Argues: middle managers make sense of restructuring mainly through peers, not senior managers; 'change recipients create change'.
- `@balogun2005changerecipient` – Balogun & Johnson (2005) – longitudinal case, UK utility; 26 middle-manager diarists. Argues: recipients' lateral sensemaking turns intended strategies into unintended outcomes.
- `@batool2024aigov` – Batool, Zowghi & Bano (2024a) – systematic review of AI governance. Used for: practitioners appear as the governed ('who is being governed').
- `@batool2024rai` – Batool, Zowghi & Bano (2024b) – systematic review of responsible AI governance. Argues: literature stresses 'how' (mechanisms) over 'who' holds accountability.
- `@birkstedt2023themesgaps` – Birkstedt et al. (2023) – review of 68 articles (61 conceptual, 3 empirical). Argues: AI governance research is conceptual and leaves a gap between principles and practice; calls for study of how individuals enact governance.
- `@dutton1993issueselling` – Dutton & Ashford (1993) – conceptual paper. Argues: middle managers 'sell' issues to win top management's attention; selling depends on openness and on having a solution.
- `@gioia1991sensemaking` – Gioia & Chittipeddi (1991) – ethnography of change at a university. Argues: a CEO starts change through sensemaking and sensegiving; stakeholders' sensegiving modifies the vision a little.
- `@haag2017shadowit` – Haag & Eckhardt (2017) – conceptual overview. Argues: shadow IT = IT built, introduced or used without approval; workarounds of perceived obstacles; restriction may push use into secrecy.
- `@ismail2025frameworks` – Ismail & Ahmad (2025) – review of 21 policy and academic documents. Argues: AI ethics governance is fragmented across jurisdictions (binding EU AI Act vs voluntary ASEAN guide); commends anticipatory governance.
- `@janssen2025responsiblegenai` – Janssen (2025) – conceptual paper. Argues: GenAI is a complex adaptive system; rigid IT controls fail; governance should evolve with use.
- `@joshi2025resai` – Joshi et al. (2025) – preprint white paper; compares 10 frameworks. Argues: older AI governance does not fit GenAI; proposes layered governance with literacy, sandboxes, usage policies and feedback; names Shadow AI.
- `@lee2024questionbank` – Lee et al. (2024) – preprint; responsible AI question bank, two case studies. Argues: risk frameworks stay abstract; a question bank links levels from C-level to practitioners; revised after users' feedback.
- `@lu2024raipatterns` – Lu et al. (2024) – multivocal review; pattern catalogue for responsible AI. Argues: principles need concrete practices; proposes governance patterns (e.g. ethics committee, code of ethics) at industry, organisation and team level.
- `@luna2024paradigms` – Luna et al. (2024) – preprint; 15 government documents from six regions. Argues: GenAI governance is inconsistent across regions; risk-based regimes cover more processes.
- `@maitlis2014sensemaking` – Maitlis & Christianson (2014) – review of sensemaking research. Argues: sensemaking is triggered by ambiguous cues; members are not passive receivers of meaning.
- `@mantymaki2022definingaigov` – Mäntymäki et al. (2022) – conceptual paper. Argues: AI governance research is fragmented; defines AI governance as rules, practices, processes and tools that align AI use with strategy, law and ethics; places it inside corporate and IT governance.
- `@morrison2023voicesilence` – Morrison (2023) – review of voice and silence research 2014–2021. Argues: people speak up when it feels safe and effective; explanations of outcomes affect later voice.
- `@papagiannidis2023towardaigov` – Papagiannidis et al. (2023) – three Norwegian energy firms, 15 respondents. Argues: AI governance has structural, procedural and relational dimensions linked to performance; reports access rules and resistance via key staff.
- `@rakova2021practitionerperspectives` – Rakova et al. (2021) – 26 interviews with responsible AI practitioners. Argues: organisational culture and structure decide whether responsible AI work happens; it rests on individuals with standing.
- `@responsibleaigovreview` – Papagiannidis, Mikalef & Conboy (2025) – review of 48 articles. Argues: firms struggle to put responsible AI principles into practice; structural/procedural/relational typology; the individual's role is overlooked.
- `@rouleau2005micropractices` – Rouleau (2005) – ethnographic case, clothing firm. Argues: middle managers do sensemaking and sensegiving in daily routines, aimed at clients.
- `@silic2025shadowai` – Silic, Silic & Kind-Trüller (2025) – survey of 140 + eight executive interviews. Argues: Shadow AI inherits shadow IT risks; policies lag practice ('governance drift zone'); recommends controlled enablement.
- `@stickystories2025` – Nahar et al. (2026, CHI preprint) – non-champions in one organisation. Argues: responsible AI tools reach only champions; non-champions treat them as paperwork and need buy-in.
- `@taeihagh2025govgenai` – Taeihagh (2025) – conceptual review for a special issue. Argues: governance lags GenAI; calls for adaptive, participatory governance (addressed mainly to regulators).
- `@tallon2013informationartifact` – Tallon, Ramirez & Short (2013) – interviews with 37 executives in 30 organisations. Argues: information needs governance; structural, procedural and relational practices; admits it heard executives, not users.
- `@weick2005organizing` – Weick, Sutcliffe & Obstfeld (2005) – conceptual essay. Argues: sensemaking is how people notice, label and act on unclear cues; plausibility over accuracy; action and talk in cycles.
- `@weinberg2025faigmoe` – Weinberg (2025) – preprint; conceptual adoption framework for midsize firms. Argues: GenAI adoption depends on firm size; governance before wide deployment, with feedback loops.

## Checklist

- Keep only the 14 KEEP quotes; page numbers only after quotes.
- Heading 2.5 'Is anything escalated?'; never 'go up'.
- 'In my view' / 'I argue': at most one per section. 'To sum up' only at the end of 2.6.
- First/Second/Third only where a sentence announces a list.
- 'rather than' / ', not' only for real contrasts; reason first in about one sentence in four.
- Definitions (rule, ruling, intermediary, working rule) must match Ch3 and Ch4; keep '28 or 29 of 36' the same as 1.3 and 3.7.
