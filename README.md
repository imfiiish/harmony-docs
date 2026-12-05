# Huawei 文档抓取

把 developer.huawei.com 文档中心抓取为 Markdown，当前已抓取 17755 篇，按章节平铺在仓库根目录。

## 环境（uv）

需要 [uv](https://docs.astral.sh/uv/)。首次创建环境并安装依赖：

```bash
uv sync              # 自动创建 .venv，并按 pyproject.toml / uv.lock 安装依赖
```

需要重建环境时：

```bash
uv venv --clear && uv sync
```

之后直接运行：

```bash
uv run tools/huawei_docs_scraper.py            # 全量抓取（约 17.7k 篇）
uv run tools/huawei_docs_scraper.py --list     # 列出章节与数量
uv run tools/huawei_docs_scraper.py -s capabilities -s references
uv run tools/huawei_docs_scraper.py --lang en -s release-notes
uv run tools/huawei_docs_scraper.py --limit 100 --workers 8
```

或者激活环境后运行：

```bash
source .venv/bin/activate
python tools/huawei_docs_scraper.py
```

只依赖标准库，`tqdm` 仅用于进度条（已在依赖中）。

## 输出

结果按 `./<一级章节>/<二级章节>/.../标题--fileName.md` 平铺写入输出目录（默认当前目录），
生成物（清单、目录缓存、日志）统一放在 `./meta/`：清单 `./meta/manifest.jsonl`、目录缓存 `./meta/catalog.json`。
每篇文档的 `title` / `source` / `updated` / `section` 都写在文件头的 YAML frontmatter 里。
抓取日志见 `./meta/crawl.log`。
