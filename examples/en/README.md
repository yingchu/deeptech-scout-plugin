# Example output (English)

[← Back to README](../../README.en.md) | [Traditional Chinese example](../README.md)

| File | What it is |
|---|---|
| [BCI_scout_report.md](BCI_scout_report.md) ([Word version](BCI_scout_report.docx)) | Scout report on "brain-computer interfaces (direct neural interfaces)", written for a Taiwan reader |
| [BCI_scout_deck.pptx](BCI_scout_deck.pptx) ([sources workbook](BCI_scout_deck-sources.xlsx)) | The same report as a 16-slide consulting-style deck made with [hire-your-mck](https://github.com/brianlee0113/hire-your-mck); the workbook lists the source of every number on every slide |
| [taiwan_doit_bci.csv](taiwan_doit_bci.csv) | The user's own data imported into the run: 8 Taiwan government tech-transfer records on EEG, neural stimulation and related technologies |

## Thumbnails

**Scout report, first page**

[![Scout report first page](images/report_page1.png)](BCI_scout_report.docx)

**All 16 slides** (click to open the deck)

| | | | |
|---|---|---|---|
| [![Slide 1](images/slide_01.png)](BCI_scout_deck.pptx) | [![Slide 2](images/slide_02.png)](BCI_scout_deck.pptx) | [![Slide 3](images/slide_03.png)](BCI_scout_deck.pptx) | [![Slide 4](images/slide_04.png)](BCI_scout_deck.pptx) |
| [![Slide 5](images/slide_05.png)](BCI_scout_deck.pptx) | [![Slide 6](images/slide_06.png)](BCI_scout_deck.pptx) | [![Slide 7](images/slide_07.png)](BCI_scout_deck.pptx) | [![Slide 8](images/slide_08.png)](BCI_scout_deck.pptx) |
| [![Slide 9](images/slide_09.png)](BCI_scout_deck.pptx) | [![Slide 10](images/slide_10.png)](BCI_scout_deck.pptx) | [![Slide 11](images/slide_11.png)](BCI_scout_deck.pptx) | [![Slide 12](images/slide_12.png)](BCI_scout_deck.pptx) |
| [![Slide 13](images/slide_13.png)](BCI_scout_deck.pptx) | [![Slide 14](images/slide_14.png)](BCI_scout_deck.pptx) | [![Slide 15](images/slide_15.png)](BCI_scout_deck.pptx) | [![Slide 16](images/slide_16.png)](BCI_scout_deck.pptx) |

## How it was made

1. In Claude Code (plug-in version 0.3.0), the request was: "Make a scout report on brain-computer interfaces (direct neural interfaces), and also use this file: taiwan_doit_bci.csv". Because the request was in English, the report was written in English. No region was named, so the "links to your region" chapter defaulted to Taiwan.
2. Besides the built-in sources (US NSF, NIH, Google News, arXiv) and the CSV, Claude added 6 papers from the SciSpace connector.
3. Numbers in the full text were checked by code before saving, and a reference list with links was added automatically. Chinese organization names keep their original form, with an English translation the first time they appear.
4. "Turn that scout report into a hire-your-mck slide deck." The deck uses only numbers from the report, and Deep Tech Scout checked the deck and its sources workbook again.

**This example was not edited by hand**, apart from the note at the top of the report and the label on the deck cover. The numbers were checked, but the text and inferences were not reviewed by a human; check the original sources before citing.

Known issues in this example: 3 of the 8 CSV rows were merged as near-duplicates during analysis, but the report still says 8 records were imported. Some chart category labels in the deck are cut off on the left, and on slide 12 the tier labels overlap the text; both are layout issues in the deck tool.

## Data sources and licenses

- US NSF and NIH research projects: [NSF Award Search](https://www.nsf.gov/awardsearch/), [NIH RePORTER](https://reporter.nih.gov/) (US federal government public data)
- arXiv: paper titles and abstracts, with links to the originals
- News: headlines aggregated by Google News; copyright belongs to the original outlets, and the report quotes facts from headlines only, with links
- SciSpace: paper metadata found through the SciSpace connector
- Taiwan tech-transfer records: open data from the Department of Industrial Technology, Ministry of Economic Affairs, used under the [Open Government Data License, version 1.0](https://data.gov.tw/license)
