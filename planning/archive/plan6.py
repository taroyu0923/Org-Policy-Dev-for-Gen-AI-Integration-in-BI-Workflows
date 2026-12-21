# Ch6 rewrite plan (same method as Ch4/Ch5). Facts from chapters/ch6 (v3 text, 21 Dec 2026).
import html, re
INTRO = [
 "How to use: each paragraph below has a plan in grey (job, pattern, points, sources with the original wording and a model paraphrase). Write your paragraph under the bold ✎ line, then delete the grey lines. Originals are for reference: in this chapter, paraphrase them (no quote marks, no page number). Paraphrase models are models only: put them in your own words.",
 "Chapter job: close the thesis. Bring the three answers together (6.1), state what the study adds against the three intended contributions of 1.6 and the gap of 2.6 (6.2), draw modest implications for organisations and for BI practitioners (6.3), and point to further research from the limits of 5.6 (6.4). No new findings, counts or claims: every count comes from Chapter 4 or 5. Target about 1,600 words of prose (now about 1,600).",
 "Patterns: THM theme statement · CLM intended contribution → what the findings show → verdict (supported / partly supported) · CAU reason or condition first · CON contrast + evidence · CEX point → case examples · LST announced list · ARG own argument (‘In my view’ / ‘I argue’). Do not use the same pattern in more than two paragraphs in a row.",
 "Checklist: open each paragraph with a topic sentence or critical point, as in Ch4 · ‘First/Second/Third’ only where a sentence announces the list (6.2: ‘The first … The second … The third’) · no ‘To sum up’ · ‘In my view’ / ‘I argue’ at most once per section (6.2 now has both, in ¶3 and ¶4: keep one) · ‘not addressed’ = untested, never ‘refuted’ · advice only in 6.3, kept modest (‘may’, ‘could’) · cite a source each time you paraphrase it, also when Chapter 2 or 5 already cited it · reason or condition first in about one sentence in four · British spelling, ‘I’ for the researcher, ‘the participant’.",
 "Decision D1 (open): 6.1 ¶2 restates the answers a third time (after 4.6 and 5.1). Option A: keep it as one paragraph that follows one rule’s path (as now). Option B: shorten it to the path and the open question, and point to 4.6 and 5.1 for the counts. Your choice; the plan below follows Option A.",
]
CARD = {
 'abraham_esc': ("abraham2019datagovframework", "an escalation process helps to address issues to higher levels of authority", "p. 430", "an escalation process sends issues to higher levels of authority"),
 'review_emp': ("responsibleaigovreview", "empower their employees to raise questions or concerns about AI systems", "p. 14", "employees should be able to raise questions or concerns about AI systems"),
 'tallon_typ': ("tallon2013informationartifact", "a range of structural, procedural, and relational practices used to govern information", "p. 142", "executives used structural, procedural and relational practices to govern information"),
 'weick_cyc': ("weick2005organizing", "action and talk are treated as cycles rather than as a linear sequence", "p. 412", "action and talk alternate in cycles instead of following one fixed order"),
 'birk_enact': ("birkstedt2023themesgaps", "how individuals enact AIG practices", "p. 158", "how individuals carry out AI governance in practice has not been studied"),
 'morr_expl': ("morrison2023voicesilence", "when supervisors offer a sensitive explanation for not endorsing a suggestion, future voice behavior is more likely", "p. 90 (reporting King et al., 2019)", "an explanation for not acting on a suggestion makes later voice more likely"),
 'dutton_sol': ("dutton1993issueselling", "can identify a solution to attach to the issue", "p. 410", "when the seller can offer a solution with the issue"),
}
S = [
("6.1 The answers to the research questions",
 "Section job: open the chapter with the aim of 1.4 and the chapter map, then bring the three answers together as one path that a rule takes, and name the open question. About 380 words.",
 [
  dict(t="What this chapter does", p="LST", old="6.1 ¶1 (79 words)", w="70–80",
       pts="the chapter concludes the thesis · the aim (1.4): how organisations’ rules for generative AI use shape analytical work, as practitioners report it in specific incidents, and whether anything they raise travels back to the rule-setters · map: 6.1 answers · 6.2 contribution · 6.3 implications for organisations and BI practitioners · 6.4 limits and further research", src=[]),
  dict(t="One path that a rule takes (D1)", p="THM", old="6.1 ¶2 (304 words)", w="280–310",
       pts="open with the critical point: read together, the answers describe one path that a rule takes · main question: written rule narrow where it existed; in 6 of 6 cases the rule acted on was assembled at the point of use from talk, rulings, set-ups and own readings of gaps and signals (4.3); the written rule set the outer boundary but rarely decided the case (5.1) · SQ1 part 1: the fork (ask or act at once) decided which rule was met (4.3) · SQ1 part 2: in five of six cases rules narrowed, moved or bounded the use rather than stopping it (4.4); Case 6 the counter-case (set-up and token limit only, 5.3) · SQ2: all six knew a route upward; requests stopped at a specialist function or manager; no new rule came back (4.5); only Case 3 changed practice; results of change seen, decisions not · close: a loop that does not close at the top (5.1) · open question: whether use before the rules continued as a habit could not be traced (4.6)", src=[]),
 ]),
("6.2 Contribution",
 "Section job: set the findings against the three intended contributions of 1.6 (supported, supported, partly supported) and against the gap of 2.6. Here the announced list is right: ‘The first … The second … The third’. About 480 words.",
 [
  dict(t="Three intended contributions; the first: accounts from the receiving end", p="LST → CLM", old="6.2 ¶1–¶2 (18 + 91 words; merged on 21 Dec)", w="100–115",
       pts="announce: 1.6 set out three intended contributions; the findings support the first two and part of the third · the first: accounts of receiving GenAI rules from BI practitioners, traced through incidents, not surveyed or reported by executives → supported · 12 own incidents across six cases; each account follows a use or an attempted use to the rule met and the next action (3.1, 5.1) · so the rule appears as met in the work, not as written or described from above", src=[]),
  dict(t="The second: does anything travel upward?", p="CLM", old="6.2 ¶3 (100 words)", w="90–110",
       pts="the second: establish whether anything practitioners raise travels upward, with ‘nothing’ as a possible answer → supported; the answer lies between the extremes · some requests are escalated but stop below the rule owner; no new rule comes back (5.4) · all six knew a route; no request reached a rule owner; only Case 3 changed practice (5.1) · the route the literature prescribes existed but was rarely travelled to its end – cite the sources for the prescribed route",
       src=['abraham_esc','review_emp']),
  dict(t="The third: what the two lenses show", p="CLM → ARG", old="6.2 ¶4 (107 words)", w="100–115",
       pts="the third: read governance from the receiving end through two lenses, expecting relational practices to be the most visible → partly supported (5.5) · procedural and relational practices visible · structural: who decides visible, how decisions are made not · what the typology mainly adds: from below, how structural decisions are made stays hidden · sensemaking adds the order of events (acting before a reading was settled) · both lenses used from one side only · ‘In my view’ here or ‘I argue’ in ¶4 – keep one",
       src=['tallon_typ','weick_cyc']),
  dict(t="The gap of 2.6: governance seen from the receiving end", p="THM / ARG", old="6.2 ¶5 (166 words)", w="150–170",
       pts="the contributions bear on the gap of 2.6: governance seen from the receiving end · 2.6: most governance sources have no account of how staff below the rule-setting level receive AI governance; the closest practitioner study sampled carriers, not recipients · this study takes the recipients (operational tier, no responsible AI role, 3.2) · traces use and bypass through incidents, not surveys – but does not settle the over-control claim (5.3) · BI work as the setting, which no field study in 2.6 has · adds an account from the receiving end, which the literature names as missing · does not add the view from above: no rule-setter interviewed (5.6)",
       src=['birk_enact']),
 ]),
("6.3 Implications for organisations and for BI practitioners",
 "Section job: draw modest implications from six case-level accounts, first for organisations, then for BI practitioners. Advice stays tentative (‘may’, ‘could’). About 380 words.",
 [
  dict(t="What kind of implications these are", p="CAU", old="6.3 ¶1 (53 words)", w="50–60",
       pts="reason first: the implications follow from six case-level accounts · not recommendations tested across organisations · counts show spread across these cases, not frequency in BI work (5.6) · so: points that organisations and practitioners may want to consider", src=[]),
  dict(t="For organisations: the people who give rulings are the channel", p="CAU / CON", old="6.3 ¶2 (165 words)", w="150–170",
       pts="topic sentence: for organisations, the people who give rulings act as the channel in practice · in every case IT, a specialist function, management or a colleague stood between participant and rules and gave the rulings and answers from which working rules were made (5.2) · so an organisation may learn more about how its rules are read from them than from its documents · what comes back may shape later requests: explanation 3×, yes or no 2×, nothing 2×, new rule 0× (5.4) · voice research: an explanation makes later voice more likely, none less likely · so an answer that explains itself, and a route that reaches someone who can change the rule, may matter also for requests never made",
       src=['morr_expl']),
  dict(t="For BI practitioners: the fork matters", p="CAU → ARG", old="6.3 ¶3 (157 words)", w="140–160",
       pts="topic sentence: for BI practitioners, the fork matters · act at once: working rule = own judgement in four of five act-now incidents; two act-now incidents not escalated · ask: the answer was a ruling on one request; only Case 7 had a channel that reported results of other requests (5.2) · in my view: a practitioner who wants a case to count beyond the task may ask rather than act · but asking alone did not carry a case further: a ruling stayed with the one who asked · passing a ruling on to colleagues, or a channel that reports results (Case 7), may do more · close without ‘To sum up’: how a practitioner meets an unclear case decides which rule applies and whether anyone else learns of the case", src=[]),
 ]),
("6.4 Limits and further research",
 "Section job: point to the limits of 5.6 without repeating them, give the five directions for further research, and close the thesis. About 370 words.",
 [
  dict(t="Limits, five directions, and the first: the view from above", p="LST → CAU", old="6.4 ¶1–¶2 (23 + 87 words; merged on 21 Dec)", w="100–115",
       pts="limits in 5.6, not repeated · announce five directions · first direction, most needed (‘In my view’ – once in 6.4): include the rule-makers and several participants per organisation · reason: each case is one person’s view; no rule-setter interviewed (5.6) · with both sides, the cascade of tiers and the role of champions could be examined (5.4) · because what stayed hidden is how structural decisions are made (5.5)", src=[]),
  dict(t="The order of rules and use", p="CON", old="6.4 ¶3 (64 words)", w="60–70",
       pts="topic sentence: the order of rules and use remains open · Cases 2 and 3: rules before use; Cases 5 and 6: use first (5.3) · whether use before a rule continued as a habit could not be traced: probe not asked in three cases, the other three reported no such use (4.6)", src=[]),
  dict(t="Studies over time, and selling issues upward", p="CEX", old="6.4 ¶4–¶5 (47 + 45 words; merged on 21 Dec)", w="85–100",
       pts="studies over time: how a ruling on one request becomes a standing rule, or does not · here change was reported only as what participants could see (3.4); the standing-rule probe not asked in two cases (5.6) · issue selling: can analysts without managerial standing sell issues upward (open in 2.5) · the one request that changed practice came from a team with a precedent – consistent with issue selling, cannot show it (5.4)",
       src=['dutton_sol']),
  dict(t="The claims not addressed", p="THM", old="6.4 ¶6 (52 words)", w="45–55",
       pts="topic sentence: the claims marked ‘not addressed’ in Table 5.1 remain untested by these data, not refuted · e.g. over-control drives use around the rules; governance evolves continuously · they need designs that can reach them: the view from above, observation over time", src=[]),
  dict(t="Closing", p="THM", old="6.4 ¶7 (50 words)", w="45–55",
       pts="last paragraph of the thesis · in these six cases, seen from below, the governance of generative AI in BI work was mostly a matter of rules completed at the point of use · this study shows how practitioners completed them and where their requests stopped · next step: the same rules from above", src=[]),
 ]),
]
e = html.escape; G = '<p style="color:#666666;font-size:9pt;margin:0">%s</p>'
def card(k):
    key, o, pg, para = CARD[k]
    return [f"Source @{key} – Original: “{o}” ({pg})", f"Paraphrase (model): {para}"]
md = ["# Chapter 6 – Structure summary for the author's rewrite", "",
      "Same method as Ch1, Ch2, Ch4 and Ch5 (21 December 2026). Google Doc: DOC_LINK . Facts come from the current Ch6 text (`chapters/ch6`, final draft v3), which already has the 21 December structure changes (topic-sentence openers; 6.2 and 6.4 introductions merged). The editing rules are in `.claude/skills/thesis-editing/SKILL.md`.", "",
      "## How to use and rules", ""] + ["- " + x for x in INTRO] + ["",
      "## Logic flow", "", "| Section | Question | Hand-over |", "|---|---|---|",
      "| 6.1 | What are the answers, read together? | one path of a rule; open question → what does the study add? |",
      "| 6.2 | What does the study add (1.6 contributions, 2.6 gap)? | accounts from the receiving end; no view from above → what follows for practice? |",
      "| 6.3 | What may organisations and practitioners consider? | rulings as the channel; the fork matters → what should research do next? |",
      "| 6.4 | Which directions follow from the limits? | the view from above; closing of the thesis |", "", "## Paragraph plans", ""]
H = ['<html><body><h1>Chapter 6 Conclusion (rewrite)</h1>'] + [G % e(x) for x in INTRO]
tot = [0, 0]
for sec, job, paras in S:
    md += ["### " + sec, "", job, ""]; H += ['<h2>%s</h2>' % e(sec), G % e(job)]
    for n, p in enumerate(paras, 1):
        lo, hi = [int(x) for x in re.findall(r'\d+', p['w'])[:2]]; tot[0] += lo; tot[1] += hi
        head = f"¶{n} – {p['t']} · Pattern: {p['p']} · old draft: {p['old']} · target: {p['w']} words"
        md += [f"**{head}**  ", "Points: " + p['pts'] + "  "]
        H += ['<p style="color:#666666;font-size:9pt;margin:8pt 0 0 0"><b>%s</b></p>' % e(head), G % e("Points: " + p['pts'])]
        for k in p['src']:
            for l in card(k): md.append("- " + l); H.append(G % e(l))
        md.append(""); H.append('<p><b>✎ Write ¶%d here:</b></p><p></p>' % n)
md.append(f"Planned prose: about {tot[0]:,}–{tot[1]:,} words (now about 1,600). Word targets are guidance for your rewrite only; they are never a reason to cut or change your words.")
H.append('</body></html>')
open('/home/user/Org-Policy-Dev-for-Gen-AI-Integration-in-BI-Workflows/planning/ch6_structure_summary_2026-12-21.md', 'w').write('\n'.join(md) + '\n')
open('rewrite6.html', 'w').write('\n'.join(H)); print(tot, sum(len(p) for _, _, p in S), 'paragraphs')
