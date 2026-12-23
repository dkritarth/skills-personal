---
name: markitdown-converter
version: 1.0.0
description: When you need to read a PDF, Word, Excel, PowerPoint or HTML file, or the user asks to convert one to markdown.
license: MIT
compatibility: claude-code codex morphmind opencode
allowed-tools: [Read, Write, Edit, Bash]
auto-invoke: ['\.pdf$', '\.docx?$', '\.xlsx?$', '\.pptx?$', '\.html?$']
---

# Markitdown

Convert the document to markdown, then read the markdown. Do not read raw bytes.

```bash
markitdown path/to/document.pdf -o /tmp/document.md
```

If the command is missing, run `pipx install 'markitdown[all]'`.

- Write the output to a temporary folder. Do not commit it unless asked.
- Search long output with grep instead of reading all of it.
- If a scanned PDF gives little or no text, or a chart matters, render the page to an image and look at it.
- For a spreadsheet where formulas or exact cells matter, read it with a spreadsheet library.
