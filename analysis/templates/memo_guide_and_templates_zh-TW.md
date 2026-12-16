# Memo 指引與範本（繁體中文版）— 編碼完成後（2026 年 12 月 8 日）

**建立：** 2026 年 12 月 8 日（orchestration session）· **對應英文版：** `memo_guide_and_templates.md`（以英文版為準）· **相關檔案：** `case_summary_template.md`、`familiarisation_memo_template.md`、`coding_guide_v1.md`、`planning/analysis_plan_2026-11-30.md`、`planning/ch4_outline_draft_2026-11-30.md`
**填好的 memo 放在哪裡：** ATLAS.ti 專案裡（備份到 Aalto OneDrive），或 OneDrive 上的檔案。**絕對不要放進 repo。** 這份檔案只有範本；範例都是虛構的。
**Memo 名稱與類型維持英文**，與 ATLAS.ti 專案一致；memo 內容建議用英文改寫（方便直接用在論文），也可以先用中文寫，之後再整理。

## 1. 要寫哪些 memo、順序

| # | Memo（ATLAS.ti 裡的名稱） | 類型 | 每個…一份 | 用在 | 時間 |
|---|---|---|---|---|---|
| 1 | `Case n – familiarisation` | familiarisation | 個案 | 2、3 | 已完成（若缺 §7 稽核就補上） |
| 2 | `Case n – sensemaking` | sensemaking | 個案 | 3、Ch4 4.2、Ch5 | 10 分鐘 |
| 3 | `Case n – case summary` | case | 個案 | Ch4 4.2；跨個案 memo | 20–30 分鐘（從 S2 草稿改寫） |
| 4 | `Cross-case – encounter (MQ)` | analytic | 整個研究 | Ch4 4.3 | 30 分鐘 |
| 5 | `Cross-case – downward (SQ1)` | analytic | 整個研究 | Ch4 4.4 | 30 分鐘 |
| 6 | `Cross-case – upward (SQ2)` | analytic | 整個研究 | Ch4 4.5 | 30 分鐘 |
| 7 | `Cross-case – what could be seen of change` | analytic | 整個研究 | Ch4 4.6 | 15 分鐘 |
| 8 | `Theme – <名稱>` | theme | 每個主題（總共 2–4 個） | Ch4 4.3–4.5、Ch5 | 每個 15 分鐘 |
| 9 | `Claims × cases` | analytic | 整個研究 | Ch5 | 20 分鐘 |
| 10 | `Quote list – Ch4` | quotes | 整個研究 | Ch4 | 30 分鐘 |
| 11 | `Method – decisions and checks` | method | 整個研究 | Ch3 收尾（3.3–3.6） | 15 分鐘 |

先在 Memo Manager 新增 memo 類型 **analytic**、**theme**、**quotes**、**method**（Type > 新類型），做法跟 familiarisation、case、sensemaking 一樣。

## 2. 每份 memo 都要遵守的規則

1. **用英文改寫，附上時間戳記或 quotation ID。** 原文逐字內容只放在 memo 10（引文清單）。
2. **不放任何可識別資訊：** 不寫人名、公司、團隊、內部產品、國家以下的地點、確切日期、受訪者編號。一律寫「Case n」。
3. **分開「受訪者說了什麼」和「我的解讀」。** 用 **Data:** 和 **Reading:** 標示。
4. **主題是分析的產出。** 不要寫主題是「浮現出來的」（emerged）。主題不是訪談段落，也不是事先設定的代碼（見 3.4）。
5. **每個個案只有一位受訪者：** 寫「在 Case 3」，不要寫「在這間公司」。數量寫成「七個個案中的 n 個」，不要用百分比。
6. **規範的變化：** 只記錄受訪者看得到、看不到的部分。
7. **AI 草稿：** `AI – …` memo 只是草稿。你自己寫的 memo 才算數；註明「first draft AI-proposed（memo 名稱）；checked and rewritten <日期>」。
8. **連結證據：** 在 ATLAS.ti 裡，把每份 analytic 或 theme memo 連結到 2–5 個關鍵 quotation（memo > 連結到 quotation），讓 Ch4 的每個論點都能追溯回去。

## 3. 範本

（範本的欄位維持英文，方便直接貼進 ATLAS.ti 並用在論文；括號內是中文說明。）

### 3.1 `Case n – sensemaking`（類型：sensemaking）
```
Case n – sensemaking memo · written <date> · sensitising notes, not codes
1. Cue: what made the participant stop and interpret? [timestamp]
   （觸發點：什麼讓受訪者停下來思考？）
2. Readings considered: which readings of the rule did they mention?
   （考慮過哪些對規定的解讀？）
3. Reading acted on, and why it seemed plausible to them:
   （最後依照哪個解讀行動？為什麼他們覺得合理？）
4. Talked over with: nobody / peer / manager / specialist function / rule owner; prompted or unprompted?
   （跟誰討論過？是被問到才說，還是主動提到？）
5. Sensegiving: did they try to change how anyone else read the rule? With what result?
   （他們有沒有試著改變別人對規定的理解？結果如何？）
6. Reading (mine): one or two lines on what this shows about reading rules from below.
   （我的解讀：這說明了基層如何理解規定？一到兩行。）
```

### 3.2 `Case n – case summary`（類型：case）
使用 `analysis/templates/case_summary_template.md`（10 個標題）。如果有用 S2 產生草稿，就從草稿開始改寫，並把每一句都對照它的 quotation 檢查過。

### 3.3 跨個案 memo 4–7（類型：analytic）— 每個研究問題用同一個架構
```
Cross-case – <encounter (MQ) / downward (SQ1) / upward (SQ2) / change> · written <date>
Question: <the RQ or sub-question, word for word from 1.4>
（研究問題：照 1.4 逐字寫）
Display used: <coverage matrix / source-of-working-rule table / SQ2 table> (counts only)
（使用的表：只放數量）

1. Pattern across cases（跨個案的共同模式）
   Data: what most cases show (n of 7), with case numbers and quotation IDs.
   Reading:
2. Variation（差異）
   Data: how the other cases differ, and along which attribute (sector, size, location, language, incident type).
   Reading:
3. Counter-case(s)（反例）
   Data: the case that does not fit, and why.
4. Nulls that answer the question（「沒有發生」本身就是答案）
   Data: e.g. "nothing went up in n cases"; the participants' own reasons.
5. Against the literature（對照文獻；每項一行，細節留給 Ch5）: which Ch2 claims this supports or contradicts.
6. Candidate theme(s) → memo 8（候選主題）
7. For Ch4: the 2–3 points this section must make, and which quotes (memo 10) carry them.
   （Ch4 這一節要講的 2–3 個重點，以及用哪些引文支撐）
```

### 3.4 `Theme – <名稱>`（類型：theme）— 總共 2 到 4 個主題
```
Theme – <short name> · written <date>
Central idea (one sentence):（核心概念，一句話）
Which research question it answers:（回答哪個研究問題）
Cases (n of 7): Case _, Case _ ...      Counter-cases: Case _ (why)（反例與原因）
Codes that feed it: (a priori and inductive)（支撐這個主題的代碼）
Boundary: what this theme is NOT (how it differs from the next theme)（邊界：這個主題「不是」什麼）
Key quotations (IDs):（關鍵 quotation ID）
Link to the lenses: typology (STR / PRO / REL) · sensemaking（與兩個理論視角的連結）
Why it is a finding, not an interview section or an a priori code:（為什麼這是研究發現，而不是訪談段落或事先設定的代碼）
```
虛構的核心概念範例：「規則是從個案的決定中學到的，而不是從政策文字中學到的。」（英文：Rules were learned from decisions on cases, not from the policy text.）

### 3.5 `Claims × cases`（類型：analytic）
```
Claims × cases · written <date>
| Claim | Case 1 | 2 | 3 | 4 | 5 | 6 | 7 | Overall (confirmed / mixed / contradicted / not addressed) |
| K1 tier cascade | | | | | | | | |
| K2 formal channels | | | | | | | | |
| ... K3–K11, P2 (as in the case summary template §10) | | | | | | | | |
Cell values: + confirmed · − contradicted · ~ mixed · 0 not addressed
（格子填：+ 符合 · − 相反 · ~ 混合 · 0 沒提到）
Notes: one line per claim on what decides the overall verdict.
（每個 claim 寫一行：整體判斷的依據）
```

### 3.6 `Quote list – Ch4`（類型：quotes）— 每個個案 1–2 句，總共 10–15 句
```
Quote list – Ch4 · written <date>
| # | Case | Ch4 section | Quotation ID / timestamp | Original (Mandarin or English as spoken) | My final English | Checked against original (date) | Why this quote |
| 1 | Case 3 | 4.4 | Q 3:12 | <exact text> | <your translation> | <date> | shows the fork: asked a peer first |
```
規則：只放你自己翻譯、並對照原文檢查過的引文（3.5）；每句保持簡短；確認英文裡沒有任何可識別資訊；單獨讀這句引文時，不能看出個案的產業或公司。
這是唯一放原文逐字內容的 memo。它會交給 Ch4 撰寫 session，不會交給 orchestration session。

### 3.7 `Method – decisions and checks`（類型：method）
```
Method – decisions and checks · written <date>  (facts for the Ch3 closing pass)
（給 Ch3 收尾用的事實）
1. Interviews analysed: n; any not analysed and why.（分析了幾份訪談；沒分析的原因）
2. Protocol items not asked in every interview (e.g. C1a, E3a): which, in how many cases.
   （哪些題目不是每場都有問，在幾個個案）
3. Codebook changes during coding (from codebook §H): list with dates.（編碼期間的 codebook 修改）
4. Inductive codes added (name + one-line definition), number in total.（新增的歸納代碼與數量）
5. Re-coding: which transcript(s) (case number), interval, what changed, how resolved.
   （重新編碼：哪一份、隔多久、有什麼不同、怎麼處理）
6. Supervisor review: number of excerpts, date, outcome.（指導教授檢查：幾段、日期、結果）
7. Member checking: offered n, accepted n, corrections n.（成員檢核：提供、接受、更正的數量）
8. AI use: number of sessions by purpose (from the AI use log); any de-identification problem.
   （AI 使用次數，依用途；有無去識別化問題）
9. Claude client and model used with ATLAS.ti.（搭配 ATLAS.ti 使用的 Claude 版本與模型）
```

## 4. 接下來幾天的順序

1. **今天：** 每個個案的 memo 2 和 3（用 S2 產生草稿，再自己改寫）。每完成一個個案就備份。
2. **接著：** memo 4–7，然後 8（主題），再來 9。
3. **然後：** memo 10（引文清單）和 memo 11（方法相關事實）。
4. **交給 orchestration session 的：** 改寫後的個案摘要（memo 3）、跨個案 memo（4–7）和主題 memo（8）—**不含 quotation 原文**—、表格（只有數量），以及 memo 11 的事實。我會對照 Ch4 大綱檢查；之後 Ch4 prompt 會使用 memo 3–10。

## 5. 選用：Claude Code 協助（在 MCP 計畫 v2 的 Level 2 範圍內）

只在你自己的個案摘要都寫好之後使用。貼進 Claude Code（MCP 開啟；只核准 `create_memo`）：
```
Read my memos named "Case 1 – case summary" … "Case 7 – case summary" and the code
counts per case. Draft ONE memo "AI – <date> – cross-case draft <MQ / SQ1 / SQ2 /
change>" with the headings: Pattern across cases · Variation · Counter-case(s) · Nulls
that answer the question · Candidate themes. Give case numbers and quotation IDs for
every statement; English paraphrase only; no direct quotes; no identifiers; mark
statements that rest on one case with [CHECK]. Do not create, apply or remove codes.
Then stop.
```
接著根據它寫你自己的跨個案 memo（3.3），並記錄這次使用（用途：proposals in memos (MCP)）。
