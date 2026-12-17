# Deep Tech Scout (Claude Plug-in)

[繁體中文](README.md) | English | [Example output (English)](examples/en/) | [Example output (Traditional Chinese)](examples/)

> **New in 0.3: reports in English and other languages.** Already installed? [Update the plug-in](#update) to get it.

**Give it a technology topic. Claude reads US government R&D projects, papers and news, then tells you where something new is emerging in that field, who is working on it and what to look into next.** Every number in the report has a source and is checked by code.

For people who want to notice technology shifts early: investors, corporate R&D and policy researchers.

### What you can ask

| You say | You get |
|---|---|
| "Make a scout report on solid-state batteries" | The sub-directions in the field, which ones are heating up, organizations and projects to watch, links to your country or region, and suggested sub-topics to dig into |
| "Dig into sub-topic 2 for an investor" | A decision report: options, a recommendation, risks, and what cannot be judged yet |
| "Turn this report into slides" | A consulting-style PowerPoint plus a workbook listing the source of every number on every slide |

You can also import your own data (CSV/Excel), such as an internal technology list.

**Reports are written in your language**: by default the language you ask in, or name one, such as "write it in Japanese".

### What the output looks like

From the [English example](examples/en/), a scout report on "brain-computer interfaces" with a CSV of Taiwan tech-transfer records imported, unedited:

> The most important shift in this data is that the bottleneck is no longer decoding accuracy in one patient; it is durability, power and scale. The scout tool places every implant-biocompatibility and closed-loop record in the last two years, and the arXiv papers converge on the same constraints: decoders that fit an implant's power budget, that transfer to new users from a few trials, and that survive electrode failure [1][3].
>
> [...] IN VIRTUALIS LLC moved from an NSF SBIR Phase I award ($295,000.00, 2024) to a Phase II award ($1,250,000.00, 2026) for an AI middleware layer that turns minimal biosignals into multi-step actions, the clearest commercialization step in the data [1].

[![Overview of the 15-slide example deck](examples/en/images/deck_overview.png)](examples/en/)

### How is this different from just asking Claude?

- **Real data**: it pulls in dozens to a hundred or so R&D projects, papers and news items (plus anything you import) before writing, instead of relying on model memory.
- **No made-up numbers**: every amount and percentage must appear in the collected data, or the report is not saved.
- **Sources**: a full reference list with original links is added automatically.
- **No API key**: your own Claude does the writing.

## Why I built this

By the time a technology shows up in market reports, the interesting moves have already happened. The early signals sit in government R&D grants, papers, tech-transfer records and scattered news, and nobody has time to read thousands of them. Deep Tech Scout helps you see those signals first, and makes sure every number can be traced back to its source.

## Install

No API keys are needed. After installing, use it in the **Code** tab of Claude Desktop, in Cowork or in Claude Code. A regular chat window cannot run the plug-in's data-collection and audit program.

### Option 1: let Claude install it (no terminal, recommended)

1. Open [Claude Desktop](https://claude.ai/download), switch to the **Code** tab and start a session in any folder.
2. Type:
   > Install this plug-in for me: https://github.com/yingchu/deeptech-scout-plugin , and install uv too if it is missing
3. Claude runs the install steps itself and asks before each one. Click **Allow**.
4. Restart Claude Desktop when Claude tells you to, then try "Make a scout report on 'semiconductors'".

If you later see a message that the tools cannot connect, tell Claude: "The deeptech-scout tools cannot connect; check whether uv is installed."

### Option 2: terminal

You need Claude Code and [uv](https://docs.astral.sh/uv/). uv installs the Python packages automatically, so you do not have to install Python yourself.

1. Install uv (skip if you already have it):
   - macOS / Linux: `curl -LsSf https://astral.sh/uv/install.sh | sh`
   - Windows: `powershell -c "irm https://astral.sh/uv/install.ps1 | iex"`
2. In Claude Code, add the marketplace and install the plug-in:
   ```
   /plugin marketplace add yingchu/deeptech-scout-plugin
   /plugin install deeptech-scout@deeptech-scout
   ```
3. Restart Claude Code. The first time you use it, the packages it needs download automatically (about 1 minute).

### Recommended companions

- **hire-your-mck** (consulting-style decks):
  ```
  /plugin marketplace add brianlee0113/hire-your-mck
  /plugin install hire-your-mck@hire-your-mck
  ```
- **SciSpace** (paper search; fills gaps in the built-in data): add SciSpace under Claude's **Settings → Connectors**. Once it is connected, Deep Tech Scout uses it to find papers and imports them into the report.

Both are tools by other authors, each with its own license and terms. Deep Tech Scout only calls them; it does not include their code.

## Update

Installed an earlier version? Update to get reports in English and other languages. Your saved reports are kept.

- **No terminal**: in the **Code** tab of Claude Desktop, tell Claude: "Update the deeptech-scout plug-in to the latest version." Restart Claude Desktop when it is done.
- **Terminal**:
  ```
  claude plugin marketplace update deeptech-scout
  claude plugin update deeptech-scout@deeptech-scout
  ```
  Then restart Claude Code.

To check your version, look for `deeptech-scout` in `/plugin`; 0.3.1 is the latest.

## Usage

> ⏱️ **Reports take a while. They are not instant.** Claude collects data, clusters it, scores signals, writes, checks the numbers and then saves. In our tests:
> - Scout report: about 5–10 minutes (plus about 1 minute to install packages the first time)
> - Sub-topic decision report: about 3–5 minutes
> - Slide deck (hire-your-mck): about 10–15 minutes
>
> Actual time depends on the topic, how much data you import and your network. Keep Claude Code open while it runs. Claude asks before it reads files or runs tools, so check back now and then.

Just ask in plain words:

> Make a scout report on "semiconductors"

If you have your own data, mention it in the same message:

> Make a scout report on "solid-state batteries", and also use this file: ~/Downloads/tech_transfers.xlsx

After the report is done:

> The first sub-topic, for investors
> Turn the scout report into a hire-your-mck deck

Name a region for the "links to your region" chapter, or it will ask:

> Make a scout report on "solid-state batteries" from Germany's point of view

## Example

**English**: [examples/en/](examples/en/) holds a scout report on "brain-computer interfaces" with a CSV of Taiwan tech-transfer records imported, plus a 15-slide deck made with hire-your-mck and its sources workbook.

| Scout report (Word) | Deck (PowerPoint) |
|---|---|
| [![First page of the scout report](examples/en/images/report_page1.png)](examples/en/BCI_scout_report.docx) | [![Deck thumbnails](examples/en/images/deck_overview.png)](examples/en/BCI_scout_deck.pptx) |

**Traditional Chinese**: [examples/](examples/) holds a scout report on "semiconductors" → sub-topic "NSF open chip-design platforms" → a decision report for policy readers (the Word version links each source record), plus a 13-slide deck made with hire-your-mck and its source workbook.

| Decision report (Word) | Deck (PowerPoint) |
|---|---|
| [![First page of the decision report](examples/images/report_page1.png)](examples/半導體_決策報告_政策.docx) | [![Deck thumbnails](examples/images/deck_overview.png)](examples/半導體_決策報告_政策.pptx) |

## Data sources

| Source | Content | What you need |
|---|---|---|
| Built-in | US NIH, NSF and NASA research projects; Google News; arXiv papers | Nothing to set up |
| Tools connected to your Claude | Paper databases, patent databases, internal company data and so on | Claude queries them and imports the results |
| Your files | CSV or Excel (for example lists exported from a patent or grant database) | Give the file path in your message |

The built-in sources are mostly US government data, so many topics (for example semiconductor manufacturing or Taiwanese industry) will be thin. Adding your own data makes the reports much better. All data must be imported into Deep Tech Scout before it can be used in a report.

## Bring your own data and build your own database

The built-in data is only a starting point. Deep Tech Scout's analysis does not depend on any one source: **the closer your data is to your field, the more useful the report**. We encourage every user to:

- **Connect the databases you already use**: add paper, patent, news or company-data connectors under Claude's **Settings → Connectors**. Deep Tech Scout queries them and imports the results during the report flow.
- **Keep your own tables**: turn the lists you use often into CSV or Excel files, for example:
  - government R&D projects, technology-transfer results and grant lists (download them from open-data portals or agency websites)
  - patent lists exported from a patent search system
  - industry association directories, trade-show exhibitors, start-up funding records
  - watch lists and interview notes you or your team keep
- **Keep adding to it**: keep these files in one folder, name them by topic or source and update them regularly. Next time, just say "also use the tech-transfer list in the ○○ folder", and your database grows with every report.
- **Write your own connector**: if you code, wrap an internal database as an MCP connector so Claude can query it directly; Deep Tech Scout can import from it too.

Only the files you name are read. Your data stays on your computer and is never sent to the author of this project. Only import data you have the right to use.

## Where files are stored

Everything is saved in the folder Claude Code sets aside for this plug-in, not scattered around your computer:

- Reports: `~/.claude/plugins/data/deeptech-scout-deeptech-scout/reports/`, each in Word (.docx) and Markdown
- Data cache: `~/.claude/plugins/data/deeptech-scout-deeptech-scout/cache/` (safe to delete at any time)

`.claude` is a hidden folder. The easiest ways to find it: Claude tells you the full path when a report is saved, or just say "open the reports folder". On a Mac you can also press `Cmd + Shift + G` in Finder and paste the path.

This folder is kept when the plug-in is updated, and **deleted when you uninstall it** (see below).

To save somewhere else (for example a cloud drive), set the environment variable `DTS_OUTPUT` (reports) or `DTS_CACHE` (cache).

## Uninstall

1. **Back up your reports first.** Uninstalling deletes `~/.claude/plugins/data/deeptech-scout-deeptech-scout/`, including the reports in it. To keep them, copy the `reports/` folder somewhere else first.
2. Remove the plug-in and its marketplace in Claude Code:
   ```
   /plugin uninstall deeptech-scout@deeptech-scout
   /plugin marketplace remove deeptech-scout
   ```
   To do it in a terminal and **keep the reports folder**:
   ```
   claude plugin uninstall deeptech-scout@deeptech-scout --keep-data
   claude plugin marketplace remove deeptech-scout
   ```
   (Note: removing the marketplace also removes the plug-ins installed from it and their data. Back up first if you want to keep it.)
3. Restart Claude Code.
4. (Optional) uv keeps the Python packages in a shared cache; run `uv cache clean` to clear it. If you no longer use uv, remove it as described in the [uv documentation](https://docs.astral.sh/uv/getting-started/installation/#uninstallation).

## Security and limitations

What Deep Tech Scout does to protect you:
- The file tools only read CSV, Excel, PowerPoint, Markdown and plain-text files. They refuse hidden folders (such as `~/.ssh`) and files whose names look like keys or passwords.
- External data (news, papers, R&D projects and the files you import) is cleaned of common prompt-injection patterns before it reaches Claude.
- Python package versions and hashes are locked, so a tampered new release is never installed automatically.
- No API keys are needed or read.

**Risks that cannot be fully ruled out:** news, papers and other external content may carry misleading text, such as false reports or instructions written to an AI. That text could steer Claude while it writes, so wrong information ends up in a report. The current safeguards are:
- every number in a report must appear in the collected source data, or the report is not saved;
- only data imported into Deep Tech Scout may be used, and each fact carries a source number.

These safeguards **check numbers and sources, not whether the source data is true**, and the narrative can still be misled. So:
- before an important decision, open the sources the report cites and check them yourself;
- Claude Code asks before it reads files or runs tools. Decline any request unrelated to the report, such as reading other folders or uploading files.

## Acknowledgements

Special thanks to Brian Lee for [hire-your-mck](https://github.com/brianlee0113/hire-your-mck), which turns the reports into consulting-style decks where every number traces back to its source. The two tools fit together naturally.

The sentence-level writing rules and the citation-support self-check draw on ideas from the paper-writing and reference-checking skills in the Stanford SNAP group's [snap-skills](https://github.com/snap-stanford/snap-skills), rewritten for this tool.

## License

PolyForm Noncommercial 1.0.0 (see [LICENSE](LICENSE)). Individuals, academic researchers, non-profit organizations and government bodies may use, modify and share it for free. Commercial use is not allowed. For a commercial license, open an Issue on GitHub.
