# Documentation Helper

A chatbot that answers questions about the LangChain Python docs and shows its source pages.

## Features
- Retrieval-augmented generation (RAG) over saved LangChain documentation
- Follow-up questions are rewritten into standalone questions
- Source links for answers

## Tech stack
Python, Streamlit, LangChain, Google Gemini (chat and embeddings), FAISS, Tavily (page extraction)

## Run locally

    python3 -m venv venv
    source venv/bin/activate
    pip install -r requirements.txt
    echo "GOOGLE_API_KEY=your_key_here" > .env
    streamlit run main.py

The FAISS index is included, so there is no need to rebuild it.
