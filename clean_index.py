import os

from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings

import consts

load_dotenv()
MIN_CHARS = 80

emb = GoogleGenerativeAIEmbeddings(
    model=consts.EMBEDDING_MODEL, google_api_key=os.environ["GOOGLE_API_KEY"]
)
store = FAISS.load_local(str(consts.INDEX_DIR), emb, allow_dangerous_deserialization=True)
print("Chunks before:", store.index.ntotal)

tiny = [
    doc_id
    for doc_id in store.index_to_docstore_id.values()
    if len(store.docstore.search(doc_id).page_content.strip()) < MIN_CHARS
    or "_jsx(" in store.docstore.search(doc_id).page_content
    or "_components." in store.docstore.search(doc_id).page_content
]
print("Tiny chunks to remove:", len(tiny))
for doc_id in tiny[:5]:
    print("  example:", repr(store.docstore.search(doc_id).page_content[:60]))

if tiny:
    store.delete(tiny)
    store.save_local(str(consts.INDEX_DIR))
print("Chunks after:", store.index.ntotal)
