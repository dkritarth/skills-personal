---
name: markitdown-converter
version: 1.0.0
description: When you need to read a PDF, Word, Excel, PowerPoint or HTML file, or the user asks to convert one to markdown.
license: MIT
compatibility: claude-code codex morphmind opencode
allowed-tools: [Read, Write, Edit, Bash]
auto-invoke: ['\.pdf$', '\.docx?$', '\.xlsx?$', '\.pptx?$', '\.html?$']
---

# Markitdown Converter

Convert binary documents to markdown before reading them. Do not read raw bytes.

## Setup

Requires Python 3.10+ and `pip install markitdown`. Optional packages:
- Audio transcription: `pip install "markitdown[audio]"` (requires ffmpeg).
- YouTube transcription: `pip install "markitdown[youtube]"`.
- Office formats (doc, ppt): LibreOffice (system package).

## Convert

Run `scripts/convert.py` to write markdown to stdout or a cached `.md` file alongside the source (`<name>.converted.md`). Read the result with the Read tool. Do not commit generated markdown files unless asked.

```bash
python3 scripts/convert.py path/to/document.pdf
python3 scripts/convert.py path/to/document.docx -o output.md
python3 scripts/convert.py path/to/slides.pptx --use-llm
```

`--use-llm` requires `OPENAI_API_KEY` and generates descriptions for embedded images instead of placeholder text.

## Supported formats

| Extension | Format | Engine |
|-----------|--------|--------|
| `.pdf` | PDF documents | pdfminer.six |
| `.docx`, `.doc` | Word documents | python-docx / LibreOffice |
| `.xlsx`, `.xls` | Excel spreadsheets | openpyxl / xlrd |
| `.pptx`, `.ppt` | PowerPoint slides | python-pptx / LibreOffice |
| `.html`, `.htm` | Web pages | BeautifulSoup4 |
| `.csv`, `.tsv` | Tabular data | pandas |
| `.json`, `.xml` | Structured data | built-in parsers |
| `.zip` | Archives | extracts and converts contents |
| `.mp3`, `.wav` | Audio (speech-to-text) | speech_recognition |

## Limits

- PDFs over 50 pages: convert specific page ranges if supported, or grep the converted markdown instead of reading the whole file.
- Wide spreadsheets: query specific columns or rows when markdown tables wrap awkwardly.
- Embedded images: pass `--use-llm` only when diagrams or charts are required.
