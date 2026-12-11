<div align="center">

# Deep Learning PDF Corpus

### Crawling 100 research papers with Scrapy and converting them to JSON

**Information Retrieval (IR 2026) · CADT · Final Project · Stage 1: Data Collection**

![Python](https://img.shields.io/badge/Python-3.15-3776AB?logo=python&logoColor=white)
![Scrapy](https://img.shields.io/badge/Scrapy-2.20-60A839?logo=scrapy&logoColor=white)
![pypdf](https://img.shields.io/badge/pypdf-7.3-E44D26)
![Source](https://img.shields.io/badge/Source-arXiv.org-B31B1B)
![Documents](https://img.shields.io/badge/Documents-100%20PDFs-blue)
![Output](https://img.shields.io/badge/Output-JSON-orange)

</div>

---

## Table of Contents
1. [Overview](#overview)
2. [Quick Start](#quick-start)
3. [Project Structure](#project-structure)
4. [The Documents](#the-documents)
5. [The JSON Data](#the-json-data)
6. [Method: Crawler, Scrapy, Spider, BeautifulSoup](#method-crawler-scrapy-spider-beautifulsoup)
7. [How It Works](#how-it-works)
8. [Limitations](#limitations)
9. [Next Steps](#next-steps)

---

## Overview

An IR system can only search documents it has collected. This stage builds our **corpus**:

> **100 research papers about Deep Learning → downloaded as PDF → text extracted → saved as JSON**

The JSON file is the input for the next project stages: preprocessing, indexing, TF-IDF/BM25 ranking and evaluation.

| | |
|---|---|
| **Topic** | Deep Learning |
| **Documents** | 100 research papers (PDF) |
| **Source** | [arXiv.org](https://arxiv.org) (API + PDF downloads) |
| **Tools** | Scrapy (crawling) · pypdf (PDF → text) |
| **Output** | `data/deep_learning_papers.json` |

---

## Quick Start

**1. Create the environment** (first time only)
```bash
python3 -m venv .venv
.venv/bin/pip install scrapy pypdf pandas matplotlib ipykernel
```

**2. Run it.** Choose one way:

| Way | How |
|---|---|
| **Notebook** (recommended) | Open `deep_learning_pdf_scraper.ipynb`, select the `.venv` Python as the kernel, then **Run All** |
| **Terminal** | `.venv/bin/scrapy runspider dl_spider.py -a limit=100 -O data/deep_learning_papers.json` |

> The full crawl takes about **10 to 15 minutes**: the spider waits 3 seconds between downloads, which is arXiv's rule.

### Getting the 100 PDFs

The PDF files are not in the code itself. The 3 JSON files in `data/` already contain the full text of all 100 papers, so you can use them directly. To get the PDFs, choose one way:

| Way | How | Result |
|---|---|---|
| **Download the ZIP** (recommended) | [**pdfs.zip**](https://github.com/NHA789/ir-deep-learning-pdf-corpus/releases/download/v1.0/pdfs.zip) (273 MB) from the [v1.0 release](https://github.com/NHA789/ir-deep-learning-pdf-corpus/releases/tag/v1.0), then unzip it in the project folder | Exactly the same 100 PDFs as in the JSON |
| **Run the crawl** | Run the notebook or the terminal command above | Downloads fresh from arXiv; results may differ slightly as arXiv adds new papers |

```bash
curl -L -o pdfs.zip https://github.com/NHA789/ir-deep-learning-pdf-corpus/releases/download/v1.0/pdfs.zip
unzip pdfs.zip        # creates the pdfs/ folder
```

**3. Change the topic** (optional)
```bash
.venv/bin/scrapy runspider dl_spider.py -a query="transformer" -a limit=50 -O data/transformer.json
```

---

## Project Structure

```
ir-deep-learning-pdf-corpus/
├── README.md                          ← you are here
├── deep_learning_pdf_scraper.ipynb    ← main notebook (Parts 0–7, lab style)
├── dl_spider.py                       ← the Scrapy spider (crawler code)
├── pdfs/                              ← 100 PDF files (download pdfs.zip from the Release, or run the crawl)
└── data/
    ├── deep_learning_papers.json        ← MAIN CORPUS (metadata + full text)
    ├── deep_learning_papers.jsonl       ← same data, one document per line
    └── deep_learning_papers_light.json  ← metadata + abstract only
```

### Notebook outline

| Part | Title | What happens |
|:---:|---|---|
| 0 | Setup | Install and import libraries |
| 1 | Method & source | Crawler vs Scrapy vs spider vs BeautifulSoup; first look at the arXiv API |
| 2 | The spider | Write `dl_spider.py` |
| 3 | Test run | Crawl 3 PDFs to check that everything works |
| 4 | Full crawl | Crawl 100 PDFs |
| 5 | Check the JSON | Load the data, run quality checks, plot charts |
| 6 | Export | Write the JSONL and light JSON versions |
| 7 | Reflection | Answers, output files, checklist |

---

## The Documents

| Question | Answer |
|---|---|
| **What are they?** | Scientific research papers about Deep Learning |
| **How many?** | 100 |
| **File type** | PDF, converted to text and stored in JSON |
| **Language** | English |
| **Source** | [arXiv.org](https://arxiv.org): a free open-access paper library run by Cornell University |
| **How selected?** | arXiv search for the phrase `"deep learning"`, sorted by **relevance** |
| **Subjects** | `cs.LG` Machine Learning · `cs.CV` Computer Vision · `cs.AI` AI · `eess.IV` Image Processing · `stat.ML` · `cs.CR` Security |
| **Size** | From 3-page short papers to a 209-page book-length survey |

### Corpus statistics (crawl of 11 Dec 2026)

| Measure | Value |
|---|---|
| Documents in JSON | **100** |
| PDF files saved | **100** |
| Empty documents (< 500 words) | 0 |
| Duplicate documents | 0 |
| Total words | **1,073,243** |
| Average per paper | 21.4 pages · 10,732 words |
| Shortest / longest | 3 pages / 209 pages |
| Publication years | 2014 – 2026 (most in 2020: 19 papers) |
| Crawl time | 12.7 minutes |

| Top categories | Papers |
|---|---|
| `cs.LG` Machine Learning | 67 |
| `cs.CV` Computer Vision | 37 |
| `cs.AI` Artificial Intelligence | 28 |
| `eess.IV` Image and Video Processing | 17 |
| `stat.ML` Statistics: Machine Learning | 12 |
| `cs.CR` Cryptography and Security | 9 |

A paper can have more than one category, so the counts add up to more than 100.

| File | Size |
|---|---|
| `deep_learning_papers.json` | 7.4 MB |
| `deep_learning_papers.jsonl` | 7.4 MB |
| `deep_learning_papers_light.json` | 0.2 MB |

### Why arXiv?

| arXiv | Google search `filetype:pdf` |
|---|---|
| Official API, made for programs | Blocks bots quickly (CAPTCHA) |
| Every paper has a PDF link | Random links, many broken |
| Clean metadata (title, authors, abstract) | No metadata |
| Text-based PDFs, so text extraction works | Many scanned or low-quality PDFs |
| All papers are on-topic research | Mixed quality: slides, ads, homework |

---

## The JSON Data

### Example record (a real one from our corpus)

```json
{
  "doc_id": 1,
  "id": "1810.07132v1",
  "title": "Improving Data Quality through Deep Learning and Statistical Models",
  "authors": ["Wei Dai", "Kenji Yoshigoe", "William Parsley"],
  "published": "2018-10-16T16:57:07Z",
  "updated": "2018-10-16T16:57:07Z",
  "categories": ["cs.AI", "cs.LG"],
  "abstract": "Traditional data quality control methods are based on users experience ...",
  "abs_url": "http://arxiv.org/abs/1810.07132v1",
  "pdf_url": "https://arxiv.org/pdf/1810.07132v1",
  "pdf_path": "pdfs/1810.07132v1.pdf",
  "num_pages": 8,
  "num_words": 3142,
  "text": "Improving Data Quality Through Deep Learning and Statistical Models Wei Dai ..."
}
```

### Fields

| Field | Type | From | Meaning |
|---|---|:---:|---|
| `doc_id` | `int` | spider | Our document number (1–100). Used as the ID in the index |
| `id` | `str` | API | arXiv ID + version |
| `title` | `str` | API | Paper title |
| `authors` | `list[str]` | API | Author names |
| `published` | `str` (ISO date) | API | First submitted |
| `updated` | `str` (ISO date) | API | Latest version |
| `categories` | `list[str]` | API | arXiv subject tags |
| `abstract` | `str` | API | Paper summary |
| `abs_url` | `str` | API | Paper's web page |
| `pdf_url` | `str` | API | PDF download link |
| `pdf_path` | `str` | spider | Local path of the saved PDF |
| `num_pages` | `int` | PDF | Number of pages |
| `num_words` | `int` | PDF | Number of words in `text` |
| `text` | `str` | PDF | **Full text of all pages** |

### Does the JSON hold all the content of each PDF?

| Part of the PDF | In JSON? |
|---|:---:|
| Title, authors, abstract | Yes |
| All body text, from every page | Yes |
| Section headings | Yes (as plain text) |
| References | Yes |
| Tables | Partly: words and numbers kept, row/column layout lost |
| Math formulas | Partly: symbols may be messy |
| Figures, images, charts | No, captions only |
| Layout (bold, fonts, columns) | No |

> For a search engine this is fine: we search **words**, not pictures. The original PDFs are in `pdfs/` (from the Release ZIP or the crawl).

---

## Method: Crawler, Scrapy, Spider, BeautifulSoup

| Term | What it is | Used? |
|---|---|:---:|
| **Crawler** | The general idea: a program that visits pages and follows links automatically | Yes, what we built |
| **Scrapy** | A Python **framework** for building crawlers | Yes, our tool |
| **Spider** | The **class inside Scrapy** with the rules: where to start, what to do with each response | Yes, `DeepLearningSpider` |
| **BeautifulSoup** | Only an HTML **parser**. It can't download or follow links | No, Scrapy has its own XPath/CSS selectors |
| **pypdf** | A library that reads text from PDF files | Yes, PDF → text |

> **In one sentence:** we built a **crawler** using **Scrapy**; its logic lives in a **spider**; **pypdf** turns each PDF into text; Scrapy's **feed exporter** writes the JSON.

### Why Scrapy instead of `requests` + BeautifulSoup?

| Feature | Scrapy | requests + BeautifulSoup |
|---|:---:|:---:|
| Download pages | Yes | Yes |
| Parse HTML/XML | Yes | Yes |
| Follow links with callbacks | built in | write it yourself |
| Polite delay between requests | one setting | `time.sleep` by hand |
| Automatic retry on failure | Yes | by hand |
| Export to JSON / CSV / JSONL | one flag `-O` | by hand |
| Logs and statistics | Yes | by hand |

---

## How It Works

### Two sources: API for the list, website for the files

```
 API  (export.arxiv.org)  →  "Which papers?"    →  list + PDF links    (1 request)
 Web  (arxiv.org/pdf)     →  "Give me the file" →  the PDF itself      (100 requests)
```

### Step by step

```
 1. start()         GET export.arxiv.org/api/query?search_query=all:"deep learning"&max_results=125
       │
       ▼           response = XML with 125 <entry> elements
 2. parse_search()  for each entry: read title, authors, abstract, dates, categories, PDF link
       │           → follow the PDF link
       ▼
 3. parse_pdf()     check: file starts with %PDF?   → pypdf extracts text page by page
       │           check: at least 500 characters? → save PDF to pdfs/
       │           → yield { metadata + text }
       ▼
 4. Feed exporter   writes every record into data/deep_learning_papers.json
       │
       ▼
 5. CloseSpider     stops once 100 good documents are saved
```

> **Why ask for 125 papers when we want 100?** Some PDFs fail: a broken download, a scanned file with no text, or a timeout. The extra 25 keep us at 100.

### Inside Scrapy

```
            ┌──────────── Spider (our code) ──────────────┐
            │  start() · parse_search() · parse_pdf()     │
            └───────▲───────────────────────┬─────────────┘
         responses  │                       │  requests + items
                    │                       ▼
 ┌─────────────┐  ┌─┴───────────────────────────┐  ┌────────────────┐
 │ Downloader  │◄─┤        Scrapy ENGINE        ├─►│ Feed exporter  │──► JSON
 │   (HTTP)    │─►│  (moves everything around)  │  │ (items → file) │
 └─────────────┘  └─┬───────────────────────────┘  └────────────────┘
                    ▼
             ┌──────────────┐
             │  Scheduler   │  queue of waiting requests
             └──────────────┘
```

### Settings

| Setting | Value | Why |
|---|---|---|
| `DOWNLOAD_DELAY` | `3` s | arXiv asks bots to wait 3 s between requests |
| `CONCURRENT_REQUESTS` | `1` | One download at a time, so the server isn't overloaded |
| `RETRY_TIMES` | `3` | Retry downloads that fail |
| `DOWNLOAD_TIMEOUT` | `120` s | Large PDFs can be slow |
| `USER_AGENT` | `IR-course-student-project (scrapy)` | Identifies our bot honestly |
| `FEED_EXPORT_ENCODING` | `utf-8` | Keeps é, ü, Greek letters readable |
| `FEED_EXPORT_INDENT` | `2` | Pretty-printed JSON |

### Spider arguments (`-a`)

| Argument | Default | Example |
|---|---|---|
| `query` | `deep learning` | `-a query="transformer"` |
| `limit` | `100` | `-a limit=50` |
| `pdf_dir` | `pdfs` | `-a pdf_dir=my_pdfs` |

### Text cleaning
`clean()` in `dl_spider.py` does two light steps:
- joins words split across lines by a hyphen: `learn-` + newline + `ing` → `learning`
- collapses all spaces and newlines into single spaces

> Full preprocessing (lowercase, tokenize, stopwords, stemming) belongs to the **next stage**.

---

## Limitations

| Limitation | Effect |
|---|---|
| One source | Research papers only: no blogs, books or lecture notes |
| PDF text extraction | Formulas, tables, two-column layouts and headers come out noisy |
| arXiv's relevance ranking | A few papers may only *mention* deep learning |
| English only | No multilingual search |
| Snapshot | Running the crawl again later may return a different set of papers |

---

## Copyright of the Papers

The papers belong to their original authors, under each paper's own arXiv license. The PDF files are shared in the v1.0 Release ZIP, and can also be downloaded from arXiv by running the crawl. The text in the JSON files is included only for academic, non-commercial use in a university course project. Each record links back to the original paper on arXiv (`abs_url`).

---

## Next Steps

- [x] **Stage 1:** collect 100 PDFs and convert them to JSON (this folder)
- [ ] **Stage 2:** preprocessing (lowercase, tokenize, remove stopwords, stemming)
- [ ] **Stage 3:** build an inverted index over `title + abstract + text`
- [ ] **Stage 4:** ranking with TF-IDF and BM25
- [ ] **Stage 5:** queries + relevance judgments, then evaluation (Precision@k, MAP, nDCG)

---

<div align="center">

**IR 2026 · CADT** · Built with Scrapy and pypdf · Data from [arXiv.org](https://arxiv.org)

*Thank you to arXiv for use of its open access interoperability.*

</div>
