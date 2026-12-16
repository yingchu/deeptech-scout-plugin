# Deep Tech Scout（Claude Plug-in）

繁體中文 | [English](README.en.md) | [繁體中文產出範例](examples/)

深科技投資最難的不是評估，而是**看見**。Deep Tech Scout 幫你從政府研發計畫、論文、新聞，以及你自己的資料裡，找出一個技術領域正在變化的子方向、值得追蹤的機構與下一步該查什麼。

- **偵察報告**：子方向地圖、最值得注意的訊號、反訊號、台灣連結、追蹤名單、建議深入的子題
- **子題決策報告**：挑一個子題，給投資、企業研發或政策讀者的建議（選項比較、三級建議、風險）
- **簡報**：搭配 [hire-your-mck](https://github.com/brianlee0113/hire-your-mck)（需另外安裝） 做成顧問式 PowerPoint

報告由你自己的 Claude 撰寫；訊號評分與**數字驗算由程式完成**——報告裡的數字必須在蒐集到的原始資料中找得到，否則不會存檔。

## 為什麼做這個工具

等一項技術出現在市場報告裡，最關鍵的變化往往已經發生了。早期訊號散落在政府研發補助、論文、技轉紀錄和零星的新聞裡，但沒有人有時間讀完成千上萬筆資料。Deep Tech Scout 想做的，就是幫你先看見這些訊號，並且讓每一個數字都找得到出處。

## 安裝

不需要任何 API 金鑰。安裝完成後，請在 Claude Desktop 的 **Code 分頁**、Cowork 或 Claude Code 裡使用；一般聊天視窗無法執行本 Plug-in 的資料蒐集與驗算程式。

### 方法 1：交給 Claude 安裝（不用終端機，推薦）

1. 打開 [Claude Desktop](https://claude.ai/download)，切換到 **Code** 分頁，選任一個資料夾開始。
2. 輸入：
   > 幫我安裝這個外掛：https://github.com/yingchu/deeptech-scout-plugin ，如果沒有 uv 也一起裝好
3. Claude 會自己執行安裝步驟，每一步都會先詢問你，按「允許」即可。
4. 依 Claude 的提示重新開啟 Claude Desktop，然後說「幫我做『半導體』的偵察報告」試試看。

如果使用時出現工具連不上的訊息，對 Claude 說「deeptech-scout 的工具連不上，幫我檢查 uv 有沒有裝好」。

### 方法 2：終端機

需要：Claude Code，以及 [uv](https://docs.astral.sh/uv/)（用來自動安裝 Python 套件，不必自己裝 Python）。

1. 安裝 uv（已經有就跳過）：
   - macOS／Linux：`curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows：`powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`
2. 在 Claude Code 裡加入並安裝：
   ```
   /plugin marketplace add yingchu/deeptech-scout-plugin
   /plugin install deeptech-scout@deeptech-scout
   ```
3. 重新開啟 Claude Code。第一次使用時會自動下載需要的套件（約 1 分鐘）。

### 建議一起安裝

- **hire-your-mck**（做顧問式簡報）：
  ```
  /plugin marketplace add brianlee0113/hire-your-mck
  /plugin install hire-your-mck@hire-your-mck
  ```
- **SciSpace**（論文搜尋，補內建資料不足的部分）：在 Claude 的「設定 → 連接器」加入 SciSpace。連上之後，Deep Tech Scout 會自動用它查論文並匯入報告。

這兩個都是其他作者的工具，各自有自己的授權與使用條款；Deep Tech Scout 只是叫用它們，不包含它們的程式碼。

## 使用

> ⏱️ **報告需要一點時間，不是馬上產出。** Claude 會依序蒐集資料、分群、評分、撰寫、驗算數字再存檔。以我們的測試為例：
> - 偵察報告：約 5–10 分鐘（第一次使用另需約 1 分鐘安裝套件）
> - 子題決策報告：約 3–5 分鐘
> - 簡報（hire-your-mck）：約 10–15 分鐘
>
> 實際時間依題目大小、匯入資料量與網路狀況而定。過程中請不要關閉 Claude Code；Claude 需要讀檔或執行工具時會先詢問你，記得回來看一下。

直接用說的：

> 幫我做「半導體」的偵察報告

有自己的資料就一起說：

> 幫我做「固態電池」的偵察報告，另外加上這份檔案：~/Downloads/技轉清單.xlsx

報告寫完後：

> 第一個子題，給投資人看
> 把偵察報告做成 hire-your-mck 的簡報

## 範例

[examples/](examples/) 有一組實際產出：「半導體」偵察報告 → 子題「NSF 開放晶片設計平台」→ 給政策讀者的決策報告（Word 版附逐筆參考資料連結），以及用 hire-your-mck 做成的 13 頁簡報與來源試算表。

| 決策報告（Word） | 簡報（PowerPoint） |
|---|---|
| [![決策報告第一頁](examples/images/report_page1.png)](examples/半導體_決策報告_政策.docx) | [![簡報縮圖](examples/images/deck_overview.png)](examples/半導體_決策報告_政策.pptx) |

## 資料來源

| 來源 | 內容 | 需要 |
|---|---|---|
| 內建 | 美國 NIH、NSF、NASA 研究計畫；Google News；arXiv 論文 | 不用設定 |
| 你連在 Claude 上的工具 | 論文庫、專利庫、公司內部資料庫等 | Claude 會自己查詢並匯入 |
| 你的檔案 | CSV、Excel（例如從專利庫、補助資料庫匯出的清單） | 在訊息裡給檔案路徑 |

內建來源以美國政府資料為主，很多題目（例如半導體製程、台灣產業）會不夠；加上你自己的資料，報告會好很多。所有資料都要先匯入 Deep Tech Scout，才能寫進報告。

## 鼓勵你接上自己的資料、建立自己的資料庫

內建資料只是起點。Deep Tech Scout 的分析能力不受資料來源限制，**你接上的資料越貼近你的領域，報告就越有價值**。我們鼓勵每位使用者：

- **接上你在用的資料庫**：在 Claude 的「設定 → 連接器」加入論文、專利、新聞或公司資料的連接器，Deep Tech Scout 會在報告流程中自動查詢並匯入。
- **整理成自己的資料表**：把常用的清單整理成 CSV 或 Excel，例如：
  - 政府研發計畫、技轉成果、補助名單（台灣可從政府資料開放平臺或各部會網站下載）
  - 專利檢索系統匯出的專利清單
  - 產業協會名錄、展會參展商、新創募資紀錄
  - 你或團隊平常累積的追蹤名單、訪談紀錄
- **持續累積**：建議開一個固定資料夾存放這些檔案，按主題或來源命名、定期更新。下次做報告時說「另外加上 ○○ 資料夾裡的技轉清單」即可，你的資料庫會越用越完整。
- **自己寫連接器**：會寫程式的話，可以把內部資料庫包成 MCP 連接器，讓 Claude 直接查詢，Deep Tech Scout 一樣能匯入。

匯入時只會讀取你指定的檔案；資料留在你的電腦，不會上傳給本專案作者。請只匯入你有權使用的資料。

## 檔案位置

所有產出都存在 Claude Code 為本 Plug-in 準備的資料夾，不會散落在你的電腦各處：

- 報告：`~/.claude/plugins/data/deeptech-scout-deeptech-scout/reports/`，每份都有 Word（.docx）與 Markdown 兩種格式
- 資料快取：`~/.claude/plugins/data/deeptech-scout-deeptech-scout/cache/`（可以隨時刪除）

`.claude` 是隱藏資料夾。最簡單的找法：報告存好後 Claude 會告訴你完整路徑；或直接說「打開報告資料夾」。Mac 的 Finder 也可以按 `Cmd + Shift + G` 貼上路徑前往。

更新 Plug-in 時這個資料夾會保留；**解除安裝時會一起刪除**（見下方）。

想改存到其他地方（例如雲端硬碟），可設定環境變數 `DTS_OUTPUT`（報告）或 `DTS_CACHE`（快取）。

## 解除安裝

1. **先備份報告**：解除安裝會刪除 `~/.claude/plugins/data/deeptech-scout-deeptech-scout/`，裡面的報告也會一起刪掉。要保留的話，先把 `reports/` 資料夾複製到別處。
2. 在 Claude Code 裡移除 Plug-in 與它的來源：
   ```
   /plugin uninstall deeptech-scout@deeptech-scout
   /plugin marketplace remove deeptech-scout
   ```
   想在終端機操作、並**保留報告資料夾**的話：
   ```
   claude plugin uninstall deeptech-scout@deeptech-scout --keep-data
   claude plugin marketplace remove deeptech-scout
   ```
   （注意：移除 marketplace 也會刪除它安裝的 Plug-in 與資料，若要保留資料請先備份。）
3. 重新開啟 Claude Code。
4. （選擇性）Python 套件是 uv 下載的共用快取，不需要的話可執行 `uv cache clean` 清掉；uv 本身若不再使用，依 [uv 官方說明](https://docs.astral.sh/uv/getting-started/installation/#uninstallation) 移除。

## 安全與限制

Deep Tech Scout 已做的防護：
- 讀檔工具只接受 CSV、Excel、PowerPoint、Markdown 與純文字檔，不讀隱藏資料夾（例如 `~/.ssh`）或檔名像金鑰、密碼的檔案。
- 外部資料（新聞、論文、研發計畫、你匯入的檔案）送給 Claude 前，會先清掉常見的指令注入寫法。
- Python 套件版本與雜湊值已鎖定，不會自動裝到被竄改的新版本。
- 不需要、也不讀取任何 API 金鑰。

**仍無法完全排除的風險**：新聞、論文等外部內容可能夾帶誤導文字（例如假消息，或刻意寫給 AI 看的指示），讓 Claude 在撰寫時被帶偏，把錯誤資訊寫進報告。目前的防線是：
- 報告裡的數字必須在蒐集到的原始資料中找得到，否則不會存檔；
- 只能使用已匯入 Deep Tech Scout 的資料，並標註來源編號。

但這些防線**只驗證數字與出處，不驗證原始資料本身是否正確**，文字敘述也可能被誤導。因此：
- 重要決策前，請點開報告引用的原始來源親自確認；
- Claude Code 要讀取檔案或執行工具時會先詢問你，看到與報告無關的要求（例如讀取其他資料夾、上傳檔案）請拒絕。

## 致謝

感謝 Brian Lee 開發的 [hire-your-mck](https://github.com/brianlee0113/hire-your-mck)。它能把報告做成顧問式簡報，而且每個數字都能追溯到來源，和 Deep Tech Scout 的理念很契合。

## 授權

PolyForm Noncommercial 1.0.0（見 [LICENSE](LICENSE)）：個人、學術研究、非營利組織與政府機關可免費使用、修改與散布；不得用於商業用途。商業授權請在 GitHub 開 Issue 洽詢。
