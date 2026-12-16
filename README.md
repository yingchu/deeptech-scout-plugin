# Deep Tech Scout（Claude Plug-in）

深科技投資最難的不是評估，而是**看見**。Deep Tech Scout 幫你從政府研發計畫、論文、新聞，以及你自己的資料裡，找出一個技術領域正在變化的子方向、值得追蹤的機構與下一步該查什麼。

- **偵察報告**：子方向地圖、最值得注意的訊號、反訊號、台灣連結、追蹤名單、建議深入的子題
- **子題決策報告**：挑一個子題，給投資、企業研發或政策讀者的建議（選項比較、三級建議、風險）
- **簡報**：搭配 [hire-your-mck](https://github.com/brianlee0113/hire-your-mck)（需另外安裝） 做成顧問式 PowerPoint

報告由你自己的 Claude 撰寫；訊號評分與**數字驗算由程式完成**——報告裡的數字必須在蒐集到的原始資料中找得到，否則不會存檔。

## 安裝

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

不需要任何 API 金鑰。

### 建議一起安裝

- **hire-your-mck**（做顧問式簡報）：
  ```
  /plugin marketplace add brianlee0113/hire-your-mck
  /plugin install hire-your-mck@hire-your-mck
  ```
- **SciSpace**（論文搜尋，補內建資料不足的部分）：在 Claude 的「設定 → 連接器」加入 SciSpace。連上之後，Deep Tech Scout 會自動用它查論文並匯入報告。

這兩個都是其他作者的工具，各自有自己的授權與使用條款；Deep Tech Scout 只是叫用它們，不包含它們的程式碼。

## 使用

直接用說的：

> 幫我做「半導體」的偵察報告

有自己的資料就一起說：

> 幫我做「固態電池」的偵察報告，另外加上這份檔案：~/Downloads/技轉清單.xlsx

報告寫完後：

> 第一個子題，給投資人看
> 把偵察報告做成 hire-your-mck 的簡報

## 資料來源

| 來源 | 內容 | 需要 |
|---|---|---|
| 內建 | 美國 NIH、NSF、NASA 研究計畫；Google News；arXiv 論文 | 不用設定 |
| 你連在 Claude 上的工具 | 論文庫、專利庫、公司內部資料庫等 | Claude 會自己查詢並匯入 |
| 你的檔案 | CSV、Excel（例如從專利庫、補助資料庫匯出的清單） | 在訊息裡給檔案路徑 |

內建來源以美國政府資料為主，很多題目（例如半導體製程、台灣產業）會不夠；加上你自己的資料，報告會好很多。所有資料都要先匯入 Deep Tech Scout，才能寫進報告。

## 檔案位置

- 報告：`~/DeepTechScout/reports/`，每份都有 Word（.docx）與 Markdown 兩種格式（可用環境變數 `DTS_OUTPUT` 改位置）
- 資料快取：`~/DeepTechScout/cache/`（可以隨時刪除）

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

## 授權

PolyForm Noncommercial 1.0.0（見 [LICENSE](LICENSE)）：個人、學術研究、非營利組織與政府機關可免費使用、修改與散布；不得用於商業用途。商業授權請在 GitHub 開 Issue 洽詢。
