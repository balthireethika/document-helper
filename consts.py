from pathlib import Path

# ---------- Folders ----------
BASE_DIR = Path(__file__).parent
DOCS_DIR = BASE_DIR / "docs"
INDEX_DIR = BASE_DIR / "faiss_index"

# ---------- Which pages to collect ----------
# This file lists every page of the Python docs (free to download).
LLMS_INDEX_URL = "https://docs.langchain.com/_llms/agent-runtime/build/python.txt"

# Keep only pages whose path starts with one of these...
INCLUDE_PATHS = [
    "/oss/python/langchain/",
    "/oss/python/concepts/",
    "/oss/python/langgraph/",
]
# ...and drop pages whose path contains any of these.
EXCLUDE_PATHS = ["/frontend/", "/contributing/", "/migrate/", "/case-studies"]

MAX_PAGES = 150        # safety cap
EXTRACT_BATCH = 20     # URLs per Tavily call (its maximum)

# ---------- Chunking ----------
CHUNK_SIZE = 1500      # characters per chunk
CHUNK_OVERLAP = 200    # characters shared between neighbouring chunks

# ---------- Embeddings / free-tier safety ----------
EMBEDDING_MODEL = "models/gemini-embedding-001"
EMBED_BATCH_SIZE = 10          # chunks sent per embedding call
SLEEP_BETWEEN_BATCHES = 10    # seconds, to stay under rate limits

# ---------- Chat model ----------
CHAT_MODEL = "gemini-flash-lite-latest"

# ---------- Retrieval and memory ----------
TOP_K = 4              # chunks retrieved per question
HISTORY_MESSAGES = 6   # last messages used to rewrite follow-ups

BACKUP_CHAT_MODEL = "gemini-3.5-flash-lite"
