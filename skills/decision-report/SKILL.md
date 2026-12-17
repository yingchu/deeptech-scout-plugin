---
name: decision-report
description: 子題決策報告（顧問式）。使用者在偵察報告之後挑一個子題（或直接給一個很窄的題目），並說明讀者是投資、企業研發或政策時使用。產生「針對這個子題該做什麼、為什麼、怎麼確認做對了」的決策簡報。報告可用使用者的語言撰寫。Also use for English (or any language) requests such as "dig into sub-topic 2 for an investor".
---

# 子題決策報告

偵察報告告訴讀者「哪裡值得看」；這份告訴讀者「針對這個子題該做什麼」。

## 語言與讀者地區

照 scout-report 的「語言與讀者地區」：語言用使用者指定的，沒指定就用對話語言；同一主題已有偵察報告時，沿用那份報告的語言與讀者地區（使用者另外指定除外）。機構與計畫名稱照原始資料寫；報告不是中文而原文是中文、日文等讀者看不懂的文字時，照 scout-report 的「外文名稱只寫譯名」規則：正文只寫譯名（優先用官方英文名稱），報告最後加 `<!-- dts-names -->` 對照表。以下的「{地區}」指讀者地區。

## 流程

0. 開始撰寫前（用報告語言）告訴使用者「決策報告大約需要 3–5 分鐘」。
1. 確認三件事：子題、讀者（投資／企業研發／政策；沒說就問）、所屬的偵察主題。如果這個主題還沒蒐集過資料，先照 scout-report 的第 1–2 步呼叫 `scout_collect` 與 `scout_analyze`。
2. 用 `scout_records(topic, direction=..., keyword=...)` 取出與子題相關的紀錄，至少查兩次不同的關鍵字。
3. **證據契約**（照實判斷，不可放寬）：這套資料只有研究計畫、新聞與論文，沒有財報與市場規模資料。因此：
   - 不可寫 TAM、CAGR、市占率、估值、營收、獲利、M&A 倍數；這些放進「七、目前不可判定的事項」，寫明缺什麼、去哪裡取得（例如哪份財報、哪個產業資料庫、哪類訪談）。
   - {地區}對應：紀錄裡有{地區}的機構才寫具體對象；沒有就直說，並寫應該去哪裡查。
4. 依下方結構撰寫 → `audit_numbers` 用完整全文驗算到通過 → 照 scout-report 第 6.5 步做**引用支持度自查**（誇大的收回、來源未提及的刪掉或改成推論、矛盾的照原文改）→ `save_report(topic, "決策報告_{讀者}", 全文)`（kind 用報告語言寫，例如英文用 "DecisionReport_Investor"）（存檔時會再驗一次）（存檔時程式會自動在最後附上「參考資料」，逐筆列出報告用到的原始資料與連結，不需要自己列。為了讓比對找得到：機構名稱照原始資料的寫法（例如 Arizona State University，不要只寫 ASU）；中文計畫或技術名稱用「」完整引用。參考資料的標題語言會依報告語言自動切換。），告訴使用者 Word 檔（.docx）的位置。

## 寫作規則

1. **答案先講**（金字塔原理）：每章第一句就是該章結論。
2. **事實、推論、建議分開**：事實標來源 [1] 研究計畫、[2] 新聞、[3] arXiv；推論標「（推論）」，一段最多一次；建議寫明對象、動作、時機。
3. 每條建議都要連回：依據的證據、最可能的反證、下一個可以確認或推翻它的事件。
4. 數字必須在工具回傳的資料中找得到原文（金額照原幣別，不換算、不加總）。
5. 句子規則照 scout-report 寫作規則第 9 條（一句一主張、不重述、刪空洞形容詞與開場白、主動語態、缺口寫成機會）。沒有對象的句子不寫。寫繁體中文時用台灣用語；其他語言用該語言的專業寫法。時程只寫近期／中期／長期並說明依據。

## 結構（標題照抄）

繁體中文用下面這份；英文用後面的 English template；其他語言把 English template 的標題忠實翻成該語言。

```
# {子題}：給{讀者}的決策簡報

## 📝 執行摘要
一句話建議 → 三個理由（各一句事實＋一句意涵）→ 一句最大風險。

## 一、 情況與關鍵問題
SCQA 兩到三段。

## 二、 證據盤點
| 事實（來源） | 推論 | 對讀者的意涵 |
至少 5 列，只用資料中有的事實。

## 三、 選項比較
2–3 個做法，用同一組準則比較（技術風險、所需資源、可驗證時程、與{地區}能力的契合度）：
| 準則 | 選項甲 | 選項乙 | 選項丙 |
表格後一段：建議哪個、在什麼條件下改選另一個。

## 四、 建議
### 立即行動
### 小規模驗證
### 持續監測
每級一到三條，每條一段：對象＋動作＋依據＋反證＋下一個可驗證事件＋時間尺度。

## 五、 風險與反訊號
兩到三段：哪些證據會推翻本簡報的建議，出現時怎麼調整。

## 六、 {讀者專屬章節}
- 投資 →「投資人解讀」：可投資或可合作的對象（具名）、價值拐點與驗證事件、技術／製造／法規／採用風險、下一輪應補的市場與財務證據。
- 企業研發 →「研發路線建議」：技術路線比較（哪些機構走哪條路、差在哪裡）、自建／合作／授權的選擇與對象、需要的能力與里程碑。
- 政策 →「政策工具建議」：{地區}在此子題的位置、國外資助方式的對照、可用的政策工具（補助、試驗場域、法規沙盒、人才）與檢核指標。

## 七、 目前不可判定的事項
依證據契約列出：缺什麼、為什麼重要、去哪裡取得。

---
**資料來源**
（只列實際引用過的）
```

### English template

```
# {Sub-topic}: decision brief for {reader}

## 📝 Executive summary
## 1. Situation and key question
## 2. Evidence
| Fact (source) | Inference | What it means for the reader |
## 3. Options compared
| Criterion | Option A | Option B | Option C |
(criteria: technical risk, resources needed, verifiable timeline, fit with {region}'s capabilities)
## 4. Recommendations
### Act now
### Validate small
### Keep monitoring
## 5. Risks and counter-signals
## 6. {Reader-specific section}
- Investor → "Investor reading"; corporate R&D → "R&D roadmap"; policy → "Policy tools"
## 7. What cannot be judged yet

---
**Data sources**
(only those actually cited)
```

Content rules for each section are the same as the Chinese template above. Mark inferences with "(inference)", at most once per paragraph.
