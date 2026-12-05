# Harmony Docs

Scrapes the Harmony documentation center (developer.huawei.com) into Markdown, one directory per language.

```
docs/
├── cn/              # Chinese docs + .meta/
├── en/              # English docs + .meta/
├── tools/           # scraper
├── pyproject.toml
└── README.md
```

## Environment (uv)

Requires [uv](https://docs.astral.sh/uv/). Create the environment and install dependencies once:

```bash
uv sync              # creates .venv and installs from pyproject.toml / uv.lock
```

To rebuild the environment:

```bash
uv venv --clear && uv sync
```

Then run the scraper:

```bash
uv run tools/harmony_docs_scraper.py -o cn                    # full Chinese scrape into ./cn
uv run tools/harmony_docs_scraper.py -o cn --list             # list sections and document counts
uv run tools/harmony_docs_scraper.py -o cn -s capabilities -s references
uv run tools/harmony_docs_scraper.py -o en --lang en -s release-notes
uv run tools/harmony_docs_scraper.py -o cn --limit 100 --workers 8
```

Or activate the environment first:

```bash
source .venv/bin/activate
python tools/harmony_docs_scraper.py
```

Only the standard library is required; `tqdm` is optional and only drives the progress bar.

## Output

`-o <dir>` sets the output root (defaults to the current directory). With `-o cn`:

```
cn/
├── <level-1>/<level-2>/.../<title>--<fileName>.md
└── .meta/
    ├── manifest.cn.jsonl     # manifest
    ├── catalog.cn.json       # catalog tree cache
    ├── failed.cn.txt         # failed downloads
    └── crawl.log
```

Manifests and catalog caches are kept per language: `.meta/manifest.<lang>.jsonl` and
`.meta/catalog.<lang>.json`, so `--lang cn` uses `manifest.cn.jsonl` / `catalog.cn.json`.

Each document starts with YAML frontmatter carrying `title`, `source`, `fileName`, `lang`,
`section` (the full heading path) and `updated`.

## Notes

- The doc API is `https://svc-drcn.developer.huawei.com/community/servlet/consumer/cn/documentPortal`.
  The servlet path is always `cn` (the site itself calls `/cn/documentPortal/...`); the language is
  selected by the `language` field in the request body (`--lang cn|en|ru`).
- Documents are written as `./<lang>/<level-1>/<level-2>/.../<title>--<fileName>.md`, with filenames
  sanitized for the filesystem.
