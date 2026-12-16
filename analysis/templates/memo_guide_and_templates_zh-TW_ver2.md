# Memo Guide for Coding and Analysis / Memo 撰寫指南（編碼與分析）— ver2

**Version / 版本：** ver2, Dec 8, 2026 (adapted from Albert's ver1 to this study / 依本研究調整自 Albert 的 ver1) · **Codebook：** `codebook_v0.md`, 35 codes (C1–C7 applied / 已套用 C1–C7) · **Related / 相關：** `coding_guide_v1.md` / `_zh-TW.md`, `case_summary_template.md`, `memo_guide_and_templates.md` (analytic memos / 分析 memo), `planning/ch4_outline_draft_2026-11-30.md`
**Where filled memos live / 填好的 memo 放哪裡：** ATLAS.ti project (backed up to Aalto OneDrive). **Never in the repo.** / ATLAS.ti 專案（備份到 Aalto OneDrive）。**不放進 repo。** Examples in this file are invented. / 本檔範例皆為虛構。

**Research question (v2.1, word for word) / 研究問題（v2.1，逐字）**
- **Main / 主問題：** How do BI practitioners encounter, interpret and act on their organisation's rules for generative AI use?
- **SQ1 (downward / 往下)：** What happens when they use, or try to use, GenAI in their analytical work, and how do the rules shape what they do next?
- **SQ2 (upward / 往上)：** Do their requests or concerns travel upward to whoever decides the rules, and what comes back?

---

## 1. Names and types / 命名與類型

| Memo name / 名稱 | Type / 類型 | Author / 撰寫者 | Purpose / 用途 | Feeds / 用在 |
|---|---|---|---|---|
| `Case n – familiarisation` | familiarisation | Researcher / 研究者 | First reading, before coding; what I knew beforehand / 編碼前第一次通讀；訪談前已知道的事 | Case summary; 3.5 (bracketing / 括號化) |
| `Case n – case summary` | case | Researcher (rewritten) / 研究者（改寫版） | Case account for cross-case comparison / 個案敘述，供跨個案比較 | Ch4 4.2; cross-case memos / 跨個案 memo |
| `Case n – sensemaking` | sensemaking | Researcher / 研究者 | How the participant read and acted on the rules / 受訪者如何理解並依規則行動 | Ch4 4.2–4.5; Ch5 (second lens / 第二視角) |
| `AI – <YYYY-MM-DD> – <task>` | keep default "Memo" / 保留預設 | Claude Code | Proposals, checks, session summaries (drafts only) / 提案、檢查、會議摘要（僅為草稿） | Your audit in Template A §7 / 你在模板 A §7 的稽核 |
| After all cases / 全部個案完成後：`Cross-case – …`, `Theme – …`, `Claims × cases`, `Quote list – Ch4`, `Method – decisions and checks` | analytic / theme / quotes / method | Researcher / 研究者 | See §8 / 見 §8 | Ch4, Ch5, Ch3 closing / Ch3 收尾 |

- Use the name pattern exactly. Claude Code identifies memo kinds by name; it cannot read the Type field. / 名稱請完全照格式寫。Claude Code 用名稱辨識 memo 種類，讀不到 Type 欄位。
- AI memos keep the default type, so they stay separate from your memos. / AI memo 保留預設類型，與研究者 memo 分開。

## 2. Steps in ATLAS.ti / ATLAS.ti 操作步驟

1. **New** → type the name → **OK**. / **New** → 輸入名稱 → **OK**。
2. Select the memo → **Type** → type a new type → **Set Type**. / 選取 memo → **Type** → 輸入新類型 → **Set Type**。
3. After you add a type once, choose it from the Type list. / 類型建立一次後，之後從 Type 清單選取。
4. Paste the blank template into the memo body and fill it in. / 把空白模板貼進 memo 內文並填寫。
5. Link the memo to the 2–5 quotations that carry its main points. / 把 memo 連結到支撐主要論點的 2–5 段引文。
6. Back up the project bundle to Aalto OneDrive after each session. / 每次工作結束後，把專案備份到 Aalto OneDrive。

## 3. Writing rules (all memos) / 寫作原則（所有 memo）

- **De-identify / 去識別化：** no names of persons, organisations, teams or internal products, no places below country level, no exact dates, no participant numbers. Use `Case 1` to `Case 7`. / 不寫人名、組織名、團隊名、內部產品名、國家以下的地名、確切日期、參與者編號。一律用 `Case 1` 到 `Case 7`。
- **Citing / 引用：** paraphrase in English and give the quotation ID and timestamp. Exact words go only into `Quote list – Ch4`. / 用英文轉述，註明引文 ID 與時間戳。原文逐字只放在 `Quote list – Ch4`。
- **Data vs reading / 資料與解讀分開：** label what the participant said **Data:** and your interpretation **Reading:**. / 受訪者說的標 **Data:**，你的詮釋標 **Reading:**。
- **Tool names / 工具名稱：** write public tool and vendor names as generic labels (for example "the AI agent", "the log search tool"). / 公開工具與廠商名稱寫成通用描述（例如「AI 代理」、「日誌搜尋工具」）。
- **One participant per case / 每個個案一位受訪者：** write "in Case 3", not "in the organisation"; counts are "n of 7", never percentages. / 寫「在 Case 3」，不寫「在這間公司」；數量寫「7 個中的 n 個」，不用百分比。
- **Own incidents only / 只算受訪者自己的事件 (C5)：** another person's incident (second-hand) gets no INC_ or SQ2_ code; note it as "second-hand". / 別人的事件（二手轉述）不標 INC_／SQ2_ 編碼，標註「second-hand」。
- **Themes / 主題：** themes are analytic outputs; never write that themes "emerged"; a theme is not an interview section. / 主題是分析產出，不寫「浮現」；主題不是訪談段落。
- **A priori codes / 預設編碼：** no a priori code is the answer to the research question. / 預設編碼不是研究問題的答案。
- **Change over time / 變化：** report only what the participant could and could not see; no evolution claim. / 只寫受訪者看得到與看不到的部分；不宣稱規則的演變。
- **[CHECK]：** mark claims that rest on one quotation only, and uncertain readings. / 只有一段引文支持的說法，以及不確定的解讀，都標 [CHECK]。
- **Sensemaking is a sensitising lens, not a code.** / **Sensemaking 是敏感化的視角，不是編碼。**
- **AI drafts / AI 草稿：** an `AI – …` memo is a draft. If you use it, write "first draft AI-proposed (memo name); checked against the quotations and rewritten on <date>". / `AI – …` memo 只是草稿。若有參考，註明「first draft AI-proposed（memo 名稱）；已對照引文檢查並於 <日期> 改寫」。
- **New codes / 新編碼：** none in pass 1; inductive codes only in pass 2, logged in codebook §F and §H. / Pass 1 不建新編碼；歸納編碼只在 Pass 2 建立，並記錄於 codebook §F、§H。

---

## 4. Template A / 模板 A：`Case n – familiarisation`

**When / 何時寫：** Before coding. Read the whole transcript once, without coding, then write for about 15 minutes. Write §0 honestly with the real date (written after fieldwork). / 編碼前。先完整讀一次逐字稿（不編碼），再花約 15 分鐘撰寫。§0 請誠實寫上實際日期（田野結束後撰寫）。

```
Case n – familiarisation
Date read / 閱讀日期：
Transcript condition / 逐字稿狀況：(gaps, breaks, turns without timestamp / 缺漏、中斷、無時間戳的段落)
Protocol items not asked (e.g. C1a, E3a) / 沒有問到的題目（例如 C1a、E3a）：

0. What I knew beforehand (reflexivity, 3.5) / 訪談前已知道的事（反思，3.5）
- What I knew about this person's GenAI use and their organisation's rules before the interview /
  訪談前我對受訪者的生成式 AI 使用與組織規則已知道什麼：
- This counts as data only if the participant raised it. / 只有受訪者自己提到，才算資料。

1. First impressions / 第一印象
- What stands out most / 最突出的地方：
- Participant's tone and position / 受訪者的語氣與立場：
- What surprised me compared with other cases / 與其他個案相比令我意外之處：

2. How the rules arrived (Main question) / 規則如何抵達（主問題）
- Channel / 管道：(announcement / training / document / colleague / tool block / other)
                 (公告／訓練／文件／同事／工具限制／其他)
- Order in time / 時間順序：(used before knew? knew before used? / 先用後知？先知後用？)
- Delivered → read → used: where did it stop? / 送達 → 讀過 → 用上：停在哪一步？
- What the participant understood the rules to require / 受訪者理解規則要求什麼：
- What the rules left undefined / 規則沒寫到的地方：

3. The incident (SQ1) / 事件（SQ1）
- Situation type / 情境類型：(i restricted use / ii output not usable as it was / iii use that got approved)
                            (i 受限使用／ii 產出無法直接使用／iii 獲准使用)
- What happened (3–5 sentences) / 經過（3–5 句）：
- The fork: ask / act now / lateral; deadline pressure? / 分岔點：先問／先做／同儕討論；時程壓力？
- Key passages / 關鍵段落：(quotation ID, timestamp / 引文 ID、時間戳)

4. What went up (SQ2) / 什麼往上走（SQ2）
- Did the participant ask anyone / 有沒有問人：
- Furthest point reached (actual route only) / 最遠到哪一層（只算實際走過的路徑）：
  (none / peer / manager / specialist function / rule owner)
  (無／同儕／主管／專責單位／規則制定者)
- What came back (only if manager or higher) / 回來的是什麼（只在主管或以上時）：
  (yes or no / explanation / new rule / nothing)
  (是或否／解釋／新規則／沒有回應)
- If nothing went up, the participant's own reason / 若沒有往上走，受訪者自己說的原因：

5. Against my expectations (confirm / contradict / not addressed + timestamp) /
   對照我的預期（符合／相反／沒提到＋時間戳）
- K2 rules reach people through formal channels / 規則透過正式管道傳遞：
- K5 some use continued around the rule / 有些使用繞過規則繼續：
- P2 that use was a continued pre-rule habit / 那種使用是規則出現前習慣的延續：
- Working rule learned from rulings, not the document / 實際規則來自裁決，而非文件：

6. First thoughts before coding / 編碼前的初步想法
- Codes that may apply / 可能用到的編碼：
- Content that may not fit (§G candidates) / 可能不符合現有編碼的內容（§G 候選）：
- [CHECK] items / [CHECK] 項目：

7. S1b audit (fill in after coding) / S1b 稽核（編碼後填寫）
- AI proposals rejected or changed, and why (one line each, timestamp) /
  否決或修改的 AI 提案與原因（每項一行，附時間戳）：
- Passages I coded that the AI did not propose / AI 沒有提出、我自己編碼的段落：
```

---

## 5. Template B / 模板 B：`Case n – case summary`

**When / 何時寫：** After the case is coded (passes 1 and 2). You may start from the S2 AI draft, but rewrite in your own words and check each statement against its quotations. / 該個案編碼完成後（Pass 1 和 2）。可從 S2 的 AI 草稿開始，但要用自己的話改寫，每一句都對照引文檢查。
**Note / 注意：** Sections 2–7 follow the Ch4 4.2 sub-headings (How the rules arrived · The incident and the fork · The working rule and its source · Anything up? · What the participant could see of change). Write "n/a" where there is no data; a null is a finding. / 第 2–7 節對應 Ch4 4.2 的小標題。沒有資料寫「不適用」；「沒有發生」也是發現。

```
Case n – case summary
Date written / 撰寫日期：
Codebook version / 編碼簿版本：codebook_v0, 35 codes (Dec 2)
Draft origin / 草稿來源：first draft AI-proposed: yes / no (memo name); checked and rewritten on <date>

1. Case background / 個案背景
- Role and work (general, no identifiers) / 角色與工作內容（概括，不可識別）：
- AI tools (generic labels) / AI 工具情況（通用描述）：
- Case attributes / 個案屬性：see document groups in ATLAS.ti / 參照 ATLAS.ti 的文件群組
  (Case, Sector, Location, Size (staff), Tier, Language variety, Interview language mix, Tenure relative to rules)
- Route upward known (case attribute) / 是否知道往上的管道（個案屬性）：yes / no / unsure

2. Incident summary (3–5 sentences) / 事件摘要（3–5 句）
- Type / 類型：(i / ii / iii)
-

3. How the rules arrived (PH_ENC) / 規則的抵達與理解
- Channel and form / 管道與形式：
- When, with dating confidence / 時間與確定程度：(high / approximate / cannot say / 高／大概／說不準)
- Understood to require / 理解為要求什麼：
- Left undefined / 沒有定義的部分：
- Before the rules (INC_PRERULE, first rules only) / 規則出現前的做法（只限第一份規則）：
  (stopped / changed / kept doing / n/a)
  (停止／改變／繼續／不適用)

4. The incident and the fork (INC_FORK, PH_IMP) / 事件與分岔點
- Branch at the fork / 分岔點：(ask / act now / lateral)
                             (先問／先做／同儕討論)
- What the participant did next / 受訪者接著做了什麼：
- Technical controls or trusted guidance / 技術控制，或信任員工遵守的指引：
- What happens to data before it goes into AI (D2a) / 資料進入 AI 前的處理：
- Gap between rules and practice / 規則與實際做法的落差：

5. The working rule and its source (INC_SOURCE, INC_STANDING) / 實際規則及其來源
- Source / 來源：(document / ruling / colleague / announcement / tool block (real block only) / own judgement)
                (文件／裁決／同事／公告／工具限制（只限真正的封鎖）／自己判斷)
- Answer shape (D2a) / 回答形態：(rule-shaped / case-shaped / mixed)
                                (條文式／案例式／混合)
- Next time / 下次：(already know / ask again)
                    (已經知道／要再問)

6. Anything up? (SQ2) / 有沒有往上？
- Furthest point, actual route only (SQ2_DIST) / 最遠到達（只算實際路徑）：
- What came back, only if manager or higher (SQ2_BACK) / 回來的是什麼（只在主管或以上）：
- Reason nothing went up, own words (SQ2_WHY) / 沒有往上走的原因（受訪者自己的話）：
- Lateral talk (peers only) / 同儕之間的討論：

7. What the participant could see of change (PH_ADA) / 受訪者看得到的變化
- Changes the participant could see / 看得到的變化：
- What the participant could not see / 看不到的部分：
- Trigger named by the participant / 受訪者提到的觸發原因：

8. Structural, procedural, relational (STR / PRO / REL) / 結構、程序、關係
- Who holds decision rights (STR) / 誰握有決策權：
- Written or built-in mechanisms (PRO) / 書面或內建的機制：
- How rules move between people (REL) / 規則如何在人之間傳遞：
- Reading: which of the three this participant could see most directly / 解讀：受訪者最直接看得到哪一種：

9. Sensemaking (see the sensemaking memo) / 意義建構（見 sensemaking memo）
- Cue · reading acted on · talked over with · sensegiving (one line) / 觸發點 · 採用的解讀 · 討論對象 · 意義給予（一行）：

10. Claims (confirmed / contradicted / not addressed + timestamp) / 對照文獻主張
- K1 tier cascade / 層級傳遞：
- K2 formal channels / 正式管道：
- K5 over-governance → bypass / 過度治理導致繞過：
- K7 feedback loops / 回饋迴路：
- K9 intermediaries / 中介者：
- K11 governance first / 先有治理：
- P2 bypass as continued habit / 繞過是舊習慣的延續：
- Others (K3, K4, K6, K8, K10) if addressed / 其他（若有提到）：

11. Coding review / 編碼回顧
- Codes used most / 用得最多的編碼：
- Codes not used / 沒有用到的編碼：
- Inductive codes added (pass 2) / 新增的歸納編碼（Pass 2）：
- §G candidates / §G 候選：
- Codebook issues (unclear, overlap, missing level) / 編碼簿問題（定義不清、重疊、缺少層級）：

12. [CHECK] items / [CHECK] 項目
- Claims resting on one quotation / 只有一段引文支持的說法：
- Uncertain readings / 不確定的解讀：
```

---

## 6. Template C / 模板 C：`Case n – sensemaking`

**When / 何時寫：** Add notes while coding; tidy them after coding. / 編碼時隨時補充，編碼後整理。
**Reminder / 提醒：** These notes never become codes (3.4; codebook §E). The terms come from the sensemaking literature (cue, plausible reading, sensegiving; Ch2 2.6), but never attribute this thesis's own terms (working rule, the fork, receiving end) to those authors. / 這裡的內容不會變成編碼（3.4；codebook §E）。用語來自 sensemaking 文獻（觸發點、合理的解讀、意義給予；Ch2 2.6），但不要把本論文自己的用語（working rule、分岔點、接收端）說成是那些作者的概念。

```
Case n – sensemaking
Date written / 撰寫日期：

1. Moments that made the participant stop and think (cues) / 讓受訪者停下來思考的時刻（觸發點）
- Moment 1 / 時刻 1：(quotation ID, timestamp / 引文 ID、時間戳)
  - Trigger / 觸發原因：(gap in the rules / no tool or connector found / an output that looked wrong /
                         a refusal / a remark by someone / other)
                        (規則沒寫到／找不到工具或連接器／產出看起來不對／被拒絕／某人的一句話／其他)
  - What was uncertain / 當時的不確定：

2. The reading the participant chose / 受訪者選擇的解讀
- Reading 1 / 解讀 1：
  - Based on what / 根據什麼：
  - Why it seemed plausible to them (plausibility, not accuracy) / 為什麼他們覺得合理（合理性，而非正確性）：
  - Other possible readings (not chosen) / 其他可能的解讀（受訪者沒有選的）：
- Did they act before the reading was settled? / 他們是否在解讀確定前就先行動？

3. Who they talked it over with / 和誰討論
- With whom / 對象：(peer / manager / specialist function / rule owner / other team / nobody)
                   (同儕／主管／專責單位／規則制定者／其他團隊／沒有人)
- Prompted by my question, or unprompted? / 是被問到才說，還是主動提到？
- Did the reading change after the talk / 討論後解讀是否改變：

4. Sensegiving / 意義給予
- Did the participant try to change how others read the rule (upward or sideways)? With what result? /
  受訪者是否試著改變別人對規則的理解（往上或橫向）？結果如何？
- Did anyone give them a reading (a manager, a function, an announcement)? /
  有沒有人（主管、單位、公告）給了他們一種解讀？

5. Cross-case notes / 跨個案觀察
- Similar to other cases / 與其他個案相似之處：
- Different from other cases / 不同之處：

6. [CHECK] items / [CHECK] 項目
-
```

---

## 7. Workflow per case (about 1.5–2 hours) / 每個個案的流程（約 1.5–2 小時）

1. **Familiarisation (15 min) / 通讀（15 分鐘）：** read without coding → fill in Template A §0–§6. / 通讀不編碼 → 填模板 A §0–§6。
2. **S1b proposals (optional) / S1b 提案（選用）：** run S1b in Claude Code (MCP on; approve only `create_memo`); open the memo only after Template A. / 在 Claude Code 執行 S1b（開啟 MCP；只核准 `create_memo`）；先寫完模板 A 再打開提案。
3. **Pass 1 coding / Pass 1 編碼：** a priori codes only (35). Mark a passage to make a quotation, then drag one or more codes onto it. / 只用預設編碼（35 個）。圈選段落建立引文，再拖曳一個或多個編碼。
   - Keep each quotation big enough to make sense alone: usually one answer, or one part of an answer. / 引文要大到能單獨理解，通常是一個回答或其中一部分。
   - A passage can carry several codes. / 同一段可有多個編碼。
   - For `SQ2_WHY_other`, write the reason in the quotation comment. / 用 `SQ2_WHY_other` 時，原因寫在引文註解。
   - Apply C1–C7 (coding guide §6). / 套用 C1–C7（coding guide §6）。
4. **Sensemaking / 意義建構：** fill in Template C while coding. / 編碼時填模板 C。
5. **S1b audit / S1b 稽核：** fill in Template A §7. / 填模板 A §7。
6. **Pass 2 (inductive) / Pass 2（歸納）：** everything BI-specific and every place where the data departs from the spine or the loop; new codes go into the INDUCTIVE group and codebook §F/§H. / 所有跟 BI 工作有關、以及資料偏離主軸或迴圈的地方；新編碼放進 INDUCTIVE 群組並記錄於 codebook §F/§H。
7. **Case summary / 個案摘要：** fill in Template B (from the S2 draft if used). / 填模板 B（可從 S2 草稿開始）。
8. **Codebook review (10 min) / 回顧編碼簿（10 分鐘）：**
   - Was any definition unclear? / 有沒有不清楚的定義？
   - Did any two codes overlap? / 有沒有兩個編碼重疊？
   - Did you miss a level (for example in `SQ2_DIST`)? / 有沒有缺少的層級（例如 `SQ2_DIST`）？
   - If so, change the definition and add one line to codebook §H before the next case. / 若有，先修改定義並在 codebook §H 加一行，再做下一個個案。
9. **Back up and log / 備份與記錄：** project bundle to OneDrive; one AI-use-log row per MCP session. / 專案備份到 OneDrive；每次 MCP 使用記一筆 AI 使用紀錄。

## 8. After all cases / 全部個案完成後

Use the templates in `memo_guide_and_templates.md` §3.3–3.7 (English) or `memo_guide_and_templates_zh-TW.md` (中文說明). / 使用 `memo_guide_and_templates.md` §3.3–3.7 的模板（英文），或 `memo_guide_and_templates_zh-TW.md`（中文說明）。

| Memo / 名稱 | Type / 類型 | Answers / 回答 | Feeds / 用在 |
|---|---|---|---|
| `Cross-case – encounter (MQ)` | analytic | Main question / 主問題 | Ch4 4.3 |
| `Cross-case – downward (SQ1)` | analytic | SQ1 | Ch4 4.4 |
| `Cross-case – upward (SQ2)` | analytic | SQ2 | Ch4 4.5 |
| `Cross-case – what could be seen of change` | analytic | (change, no evolution claim / 變化，不宣稱演變) | Ch4 4.6 |
| `Theme – <name>` (2–4) | theme | MQ / SQ1 / SQ2 | Ch4, Ch5 |
| `Claims × cases` | analytic | K1–K11, P2 | Ch5 |
| `Quote list – Ch4` (10–15 quotes, your final English) | quotes | — | Ch4 |
| `Method – decisions and checks` | method | facts for 3.3–3.6 / 3.3–3.6 所需事實 | Ch3 closing pass / Ch3 收尾 |

**Send to the orchestration session / 交給 orchestration session：** rewritten case summaries, cross-case and theme memos **without quotation text**, display counts, and the method facts. Never transcript text, quotation text or `AI – …` memos. / 改寫後的個案摘要、跨個案與主題 memo（**不含引文原文**）、表格數量、方法事實。不要給逐字稿、引文原文或 `AI – …` memo。
