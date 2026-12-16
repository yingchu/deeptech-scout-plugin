# Security Policy / 安全政策

[English](#english) | [繁體中文](#繁體中文)

## English

### Supported versions

Only the latest version on the `main` branch receives security fixes. Please update the plug-in before reporting.

### Reporting a vulnerability

**Please do not open a public Issue for security problems.**

Report privately through GitHub instead:

1. Go to the **Security** tab of this repository.
2. Click **Report a vulnerability**.
3. Describe the problem, the steps to reproduce it, the version (commit) you used and what an attacker could do with it.

This is a personal, non-commercial project maintained on a best-effort basis. I will acknowledge your report as soon as I can, keep you updated while I work on a fix and credit you in the fix unless you prefer to stay anonymous.

### Scope

In scope:
- The MCP server and skills in this repository (`server/`, `skills/`)
- Reading files outside what the user asked for, or bypassing the file-type and secret-file checks
- Prompt-injection in collected or imported data that makes the plug-in read, write or send data it should not
- Problems in the locked dependencies that affect this plug-in

Out of scope:
- Third-party tools the plug-in can call, such as hire-your-mck or SciSpace (report to their authors)
- Claude, Claude Code or Claude Desktop themselves (report to Anthropic)
- Misleading narrative in reports caused by misleading source content. This known limitation is described under "Security and limitations" in the README.

## 繁體中文

### 支援的版本

只有 `main` 分支上的最新版本會修正安全問題。回報前請先更新 Plug-in。

### 回報漏洞

**請不要用公開的 Issue 回報安全問題。**

請改用 GitHub 的私下回報功能：

1. 進入本 repo 的 **Security** 分頁。
2. 點 **Report a vulnerability**。
3. 說明問題、重現步驟、你使用的版本（commit），以及攻擊者可以利用它做什麼。

這是個人維護的非商業專案，會盡力處理：收到後會儘快回覆，修正過程中會告訴你進度；除非你希望匿名，修正時會註明感謝。

### 範圍

在範圍內：
- 本 repo 的 MCP server 與 skills（`server/`、`skills/`）
- 讀取使用者沒有指定的檔案，或繞過檔案類型與金鑰檔案的檢查
- 蒐集或匯入的資料中夾帶指令注入，導致 Plug-in 讀取、寫入或傳送不該處理的資料
- 鎖定的相依套件中影響本 Plug-in 的問題

不在範圍內：
- Plug-in 可以呼叫的第三方工具，例如 hire-your-mck、SciSpace（請回報給其作者）
- Claude、Claude Code、Claude Desktop 本身（請回報給 Anthropic）
- 原始資料內容誤導而造成報告敘述錯誤：這是已知限制，見 README 的「安全與限制」
