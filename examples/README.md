# 範例報告

[← 回到說明](../README.md) | [English README](../README.en.md) | [English example](en/)

| 檔案 | 說明 |
|---|---|
| [半導體_決策報告_政策.md](半導體_決策報告_政策.md)（[Word 版](半導體_決策報告_政策.docx)） | 先做「半導體」偵察報告，再挑子題「NSF 開放晶片設計平台」寫給政策讀者的決策報告 |
| [半導體_決策報告_政策.pptx](半導體_決策報告_政策.pptx)（[來源試算表](半導體_決策報告_政策-sources.xlsx)） | 用 [hire-your-mck](https://github.com/brianlee0113/hire-your-mck) 把上面的決策報告做成 13 頁顧問式簡報；試算表逐頁列出每個數字的來源 |

## 縮圖

**決策報告第一頁**

[![決策報告第一頁](images/report_page1.png)](半導體_決策報告_政策.docx)

**簡報全部 13 頁**（點圖可開啟簡報檔）

| | | |
|---|---|---|
| [![第 1 頁](images/slide_01.png)](半導體_決策報告_政策.pptx) | [![第 2 頁](images/slide_02.png)](半導體_決策報告_政策.pptx) | [![第 3 頁](images/slide_03.png)](半導體_決策報告_政策.pptx) |
| [![第 4 頁](images/slide_04.png)](半導體_決策報告_政策.pptx) | [![第 5 頁](images/slide_05.png)](半導體_決策報告_政策.pptx) | [![第 6 頁](images/slide_06.png)](半導體_決策報告_政策.pptx) |
| [![第 7 頁](images/slide_07.png)](半導體_決策報告_政策.pptx) | [![第 8 頁](images/slide_08.png)](半導體_決策報告_政策.pptx) | [![第 9 頁](images/slide_09.png)](半導體_決策報告_政策.pptx) |
| [![第 10 頁](images/slide_10.png)](半導體_決策報告_政策.pptx) | [![第 11 頁](images/slide_11.png)](半導體_決策報告_政策.pptx) | [![第 12 頁](images/slide_12.png)](半導體_決策報告_政策.pptx) |
| [![第 13 頁](images/slide_13.png)](半導體_決策報告_政策.pptx) |  |  |

## 怎麼產生的

1. 在 Claude Code 說：「幫我做『半導體』的偵察報告」，另外匯入一份台灣技轉清單（CSV）。
2. 偵察報告完成後，挑選其中一個建議子題，說明讀者是政策。
3. 存檔時程式對全文做數字驗算（通過才會存檔），並自動附上逐筆參考資料與連結。
4. 說「把決策報告做成 hire-your-mck 的簡報」。簡報只用報告裡的數字，完成後由 Deep Tech Scout 再驗算一次簡報與來源試算表。

**本範例未經人工修改**，只在開頭加上範例說明（簡報封面亦有標示）。簡報中「Executive summary」「Next steps」等標題為 hire-your-mck 內建的英文字樣。報告中的數字已驗算，但文字敘述與推論未經人工查證，請以原始資料為準。

## 資料來源與授權

- 美國 NSF 研究計畫：[NSF Award Search](https://www.nsf.gov/awardsearch/)（美國聯邦政府公開資料）
- 新聞：經 Google News 彙整的各媒體報導，著作權屬原媒體；報告僅引用標題中的事實並附原文連結
- 台灣技轉資料：經濟部產業技術司（原技術處）開放資料，依[政府資料開放授權條款－第1版](https://data.gov.tw/license)使用
