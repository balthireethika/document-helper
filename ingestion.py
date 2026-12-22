import argparse
import json
import os
import re
import time
from urllib.parse import urlparse

import requests
from dotenv import load_dotenv
from tavily import TavilyClient

import consts
from logger import get_logger

load_dotenv()
log = get_logger()

LINK_RE = re.compile(r"\]\((https?://[^)\s]+)\)")


# ---------------------------------------------------------------- helpers
def file_for(url: str):
    """Turn a page URL into a file path inside docs/."""
    path = urlparse(url).path.strip("/").replace("/", "_") or "index"
    return consts.DOCS_DIR / f"{path}.md"


def get_page_urls() -> list[str]:
    """Download the site's page list and keep only the pages we want."""
    log.info("Downloading page list: %s", consts.LLMS_INDEX_URL)
    text = requests.get(consts.LLMS_INDEX_URL, timeout=30).text

    urls, seen = [], set()
    for url in LINK_RE.findall(text):
        url = url.removesuffix(".md")
        if url.endswith("/index"):
            url = url[: -len("/index")]
        path = urlparse(url).path
        if not any(path.startswith(p) for p in consts.INCLUDE_PATHS):
            continue
        if any(bad in path for bad in consts.EXCLUDE_PATHS):
            continue
        if url in seen:
            continue
        seen.add(url)
        urls.append(url)
    log.info("Pages matching our filters: %d", len(urls))
    return urls


# ---------------------------------------------------------------- crawl
def crawl(limit: int | None):
    client = TavilyClient(api_key=os.environ["TAVILY_API_KEY"])
    cap = limit or consts.MAX_PAGES
    urls = get_page_urls()[:cap]
    consts.DOCS_DIR.mkdir(exist_ok=True)

    todo = [u for u in urls if not file_for(u).exists()]
    log.info("Already saved: %d | To fetch now: %d", len(urls) - len(todo), len(todo))

    saved = 0
    for i in range(0, len(todo), consts.EXTRACT_BATCH):
        batch = todo[i : i + consts.EXTRACT_BATCH]
        log.info("Extracting pages %d-%d ...", i + 1, i + len(batch))
        try:
            resp = client.extract(urls=batch, extract_depth="basic")
        except Exception as e:
            log.error("Tavily call failed: %s", e)
            continue

        for r in resp.get("results", []):
            content = (r.get("raw_content") or "").strip()
            url = r["url"].rstrip("/")
            if len(content) < 200:
                log.warning("Skipping (almost empty): %s", url)
                continue
            file_for(url).write_text(f"SOURCE_URL: {url}\n\n{content}", encoding="utf-8")
            saved += 1
        for f in resp.get("failed_results", []):
            log.warning("Tavily could not fetch: %s", f.get("url"))

    log.info("Done. Saved %d new pages into %s", saved, consts.DOCS_DIR)


# ---------------------------------------------------------------- index
class QuotaExhausted(Exception):
    pass


def with_retry(fn, *args, tries: int = 3):
    """Retry on rate limits. If it keeps failing, the daily quota is used up."""
    for attempt in range(1, tries + 1):
        try:
            return fn(*args)
        except Exception as e:
            msg = str(e)
            if "RESOURCE_EXHAUSTED" not in msg and "429" not in msg:
                raise  # a different problem: show it immediately
            if attempt == tries:
                raise QuotaExhausted(msg[:200])
            wait = 20 * attempt
            log.warning("Rate limit hit (attempt %d). Waiting %ds...", attempt, wait)
            time.sleep(wait)


def index():
    from langchain_community.vectorstores import FAISS
    from langchain_core.documents import Document
    from langchain_google_genai import GoogleGenerativeAIEmbeddings
    from langchain_text_splitters import RecursiveCharacterTextSplitter

    files = sorted(consts.DOCS_DIR.glob("*.md"))
    if not files:
        log.error("docs/ is empty. Run: python ingestion.py crawl")
        return

    docs = []
    for f in files:
        raw = f.read_text(encoding="utf-8")
        first_line, _, body = raw.partition("\n")
        source = first_line.replace("SOURCE_URL:", "").strip()
        title = next(
            (ln.lstrip("# ").strip() for ln in body.splitlines() if ln.startswith("# ")),
            f.stem,
        )
        docs.append(Document(page_content=body.strip(),
                             metadata={"source": source, "title": title}))
    log.info("Loaded %d pages", len(docs))

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=consts.CHUNK_SIZE, chunk_overlap=consts.CHUNK_OVERLAP
    )
    chunks = splitter.split_documents(docs)
    total = len(chunks)
    log.info("Created %d chunks", total)

    embeddings = GoogleGenerativeAIEmbeddings(
        model=consts.EMBEDDING_MODEL, google_api_key=os.environ["GOOGLE_API_KEY"]
    )

    # Remember the settings, so we only resume if nothing has changed.
    settings = {
        "chunk_size": consts.CHUNK_SIZE,
        "overlap": consts.CHUNK_OVERLAP,
        "model": consts.EMBEDDING_MODEL,
        "total_chunks": total,
    }
    settings_file = consts.INDEX_DIR / "settings.json"

    store, done = None, 0
    if settings_file.exists() and (consts.INDEX_DIR / "index.faiss").exists():
        if json.loads(settings_file.read_text()) == settings:
            store = FAISS.load_local(
                str(consts.INDEX_DIR), embeddings, allow_dangerous_deserialization=True
            )
            done = store.index.ntotal
            log.info("Resuming: %d / %d chunks already embedded", done, total)
        else:
            log.warning("Settings or docs changed since the last run: starting from scratch")

    if done >= total:
        log.info("Index is already complete.")
        return

    consts.INDEX_DIR.mkdir(exist_ok=True)
    size = consts.EMBED_BATCH_SIZE
    for i in range(done, total, size):
        batch = chunks[i : i + size]
        try:
            if store is None:
                store = with_retry(FAISS.from_documents, batch, embeddings)
            else:
                with_retry(store.add_documents, batch)
        except QuotaExhausted:
            log.error("Daily free quota is used up. Progress is saved (%d / %d). "
                      "Run this command again after midnight Pacific time.", i, total)
            return

        store.save_local(str(consts.INDEX_DIR))
        settings_file.write_text(json.dumps(settings))
        log.info("Embedded %d / %d chunks", min(i + size, total), total)
        time.sleep(consts.SLEEP_BETWEEN_BATCHES)

    log.info("Index complete: %d chunks saved in %s", total, consts.INDEX_DIR)


# ---------------------------------------------------------------- command line
if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Build the docs knowledge base")
    sub = parser.add_subparsers(dest="command", required=True)

    p_crawl = sub.add_parser("crawl", help="Fetch pages with Tavily into docs/")
    p_crawl.add_argument("--limit", type=int, help="Only fetch this many pages (for testing)")
    sub.add_parser("index", help="Chunk, embed and save the FAISS index")

    args = parser.parse_args()
    if args.command == "crawl":
        crawl(args.limit)
    else:
        index()