# Skimline

**Skimline turns long PDFs into concise markdown summaries.**

Reading 40-page research papers and dense technical reports page-by-page wastes hours when you only need key findings and methodology. Skimline extracts text from PDFs and produces structured bullet-point summaries directly in your terminal, eliminating endless scrolling and manual highlighting.

## Example

```bash
$ skimline paper.pdf -o summary.md
- Deep learning models require massive datasets
- Training takes weeks on clusters
- Results show dramatic improvements
```

## Install

```bash
pip install -e ".[dev]"
```

## Usage

- `python3 -m skimline.summarizer` : Summarize text or input documents.

## How it works

- Extracts raw text and structure from PDF documents.
- Splits text into discrete sentences using regex parsing.
- Selects key sentences to form concise bullet points.
- Emits structured markdown ready for review or export.

## Limitations

- **PDF text extraction is naive.** The tool simply strips the PDF header and non‑printable bytes, working only on simple, uncompressed text‑based PDFs. Scanned or image‑based PDFs yield no useful output.
- Currently relies on simple sentence extraction rather than advanced LLM reasoning.
- **Current constraints** limit the tool to local file inputs without cloud document fetching.
- Does not parse complex multi‑column layouts or embedded vector graphics in PDFs.

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).