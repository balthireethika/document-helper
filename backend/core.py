import os
import time
from functools import lru_cache

from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings

import consts
from logger import get_logger

load_dotenv()
log = get_logger()

MIN_CHUNK_CHARS = 80  # ignore scraps like a lone code fence


# ---------------------------------------------------------------- prompts
REWRITE_PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "Rewrite the user's latest question as a standalone question that can be "
     "understood without the chat history (replace words like 'it' or 'that' with "
     "what they refer to). Do NOT answer the question. If it is already "
     "standalone, return it unchanged. Output only the question."),
    MessagesPlaceholder("history"),
    ("human", "{question}"),
])

ANSWER_PROMPT = ChatPromptTemplate.from_messages([
    ("system",
     "You are an assistant that answers questions about the LangChain Python "
     "documentation. Answer using ONLY the documentation excerpts below. "
     "If the excerpts do not contain the answer, reply with exactly NOT_FOUND "
     "and nothing else. Do not make things up. Be clear and concise, and include short code examples when they help.\n\n"
     "Documentation excerpts:\n{context}"),
    ("human", "{question}"),
])


# ---------------------------------------------------------------- helpers
def _make_llm(model):
    return ChatGoogleGenerativeAI(
        model=model,
        temperature=0,
        google_api_key=os.environ["GOOGLE_API_KEY"],
        timeout=60,       # give up on a stuck call instead of hanging forever
        max_retries=1,
    )


@lru_cache(maxsize=1)
def _get_llm():
    # If the main model fails (for example with a 503), try the backup
    return _make_llm(consts.CHAT_MODEL).with_fallbacks(
        [_make_llm(consts.BACKUP_CHAT_MODEL)]
    )


@lru_cache(maxsize=1)
def _get_store():
    if not (consts.INDEX_DIR / "index.faiss").exists():
        raise FileNotFoundError("No index found. Run: python ingestion.py index")
    embeddings = GoogleGenerativeAIEmbeddings(
        model=consts.EMBEDDING_MODEL, google_api_key=os.environ["GOOGLE_API_KEY"]
    )
    return FAISS.load_local(
        str(consts.INDEX_DIR), embeddings, allow_dangerous_deserialization=True
    )


def _text(message) -> str:
    """Get plain text out of a model reply (it can be a string or a list of parts)."""
    content = message.content
    if isinstance(content, str):
        return content.strip()
    parts = []
    for block in content:
        if isinstance(block, str):
            parts.append(block)
        elif isinstance(block, dict) and block.get("type") == "text":
            parts.append(block.get("text", ""))
    return "".join(parts).strip()


def _retry(fn, *args, tries: int = 3, **kwargs):
    """Retry when the free tier says 'too many requests'."""
    for attempt in range(1, tries + 1):
        try:
            return fn(*args, **kwargs)
        except Exception as e:
            is_quota = "RESOURCE_EXHAUSTED" in str(e) or "429" in str(e)
            if not is_quota or attempt == tries:
                raise
            wait = 20 * attempt
            log.warning("Rate limit hit (attempt %d). Waiting %ds...", attempt, wait)
            time.sleep(wait)


def _to_messages(chat_history: list[dict]):
    messages = []
    for m in chat_history:
        if m["role"] == "user":
            messages.append(HumanMessage(content=m["content"]))
        else:
            messages.append(AIMessage(content=m["content"]))
    return messages


def _nice_title(url: str) -> str:
    """https://.../langchain/short-term-memory -> 'Short term memory'"""
    slug = url.rstrip("/").rsplit("/", 1)[-1]
    return slug.replace("-", " ").replace("_", " ").capitalize() or url


# ---------------------------------------------------------------- main function
def run_llm(question: str, chat_history: list[dict] | None = None) -> dict:
    """
    question: what the user just typed.
    chat_history: earlier messages as [{"role": "user"/"assistant", "content": "..."}].
    Returns: {"answer": str, "sources": [{"title": str, "url": str}], "standalone_question": str}
    """
    chat_history = chat_history or []
    history = _to_messages(chat_history[-consts.HISTORY_MESSAGES:])
    llm = _get_llm()

    # 1) Turn a follow-up like "how do I install it?" into a standalone question.
    standalone = question
    if history:
        log.info("Rewriting follow-up question...")
        t = time.time()
        reply = _retry((REWRITE_PROMPT | llm).invoke,
                       {"history": history, "question": question})
        standalone = _text(reply) or question
        log.info("Rewrote question in %.1fs: %r -> %r", time.time() - t, question, standalone)

    # 2) Find the closest chunks in the FAISS index (skip tiny scraps).
    candidates = _retry(_get_store().similarity_search, standalone, k=consts.TOP_K * 2)
    docs = [d for d in candidates if len(d.page_content.strip()) >= MIN_CHUNK_CHARS
            and "_jsx(" not in d.page_content]
    docs = docs[: consts.TOP_K]
    for i, d in enumerate(docs, 1):
        preview = d.page_content[:100].replace("\n", " ")
        log.info("Chunk %d | %s | %r", i, d.metadata.get("source"), preview)

    # 3) Ask Gemini to answer from those chunks only.
    context = "\n\n---\n\n".join(
        f"[Page: {_nice_title(d.metadata.get('source', ''))}]\n{d.page_content}"
        for d in docs
    )
    log.info("Asking Gemini to answer...")
    t = time.time()
    reply = _retry((ANSWER_PROMPT | llm).invoke,
                   {"context": context, "question": standalone})
    log.info("Answer received in %.1fs", time.time() - t)

    # 4) Unique source pages, in order of relevance.
    sources, seen = [], set()
    for d in docs:
        url = d.metadata.get("source")
        if url and url not in seen:
            seen.add(url)
            sources.append({"title": _nice_title(url), "url": url})

    answer = _text(reply)
    if "NOT_FOUND" in answer:
        answer = ("I couldn't find that in the LangChain docs I have. "
                  "Try rephrasing your question. 🌱")
        sources = []

    return {"answer": answer, "sources": sources, "standalone_question": standalone}


# ---------------------------------------------------------------- quick terminal test
if __name__ == "__main__":
    history = []
    print("Ask a question about LangChain (press Enter on an empty line to quit).")
    while True:
        q = input("\nYou: ").strip()
        if not q:
            break
        result = run_llm(q, history)
        print("\nBot:", result["answer"])
        print("\nSources:")
        for s in result["sources"]:
            print(" -", s["title"], "|", s["url"])
        history += [{"role": "user", "content": q},
                    {"role": "assistant", "content": result["answer"]}]