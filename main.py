import random

import streamlit as st

from backend.core import run_llm

MAX_QUESTIONS = 5
THINKING = [
    "🦜 Flipping through the docs...",
    "🔍 Hunting for the right page...",
    "🧠 Connecting the dots...",
    "☕ Brewing your answer...",
    "📚 Asking the bookshelf nicely...",
]
EXAMPLES = [
    "How do I add memory to an agent?",
    "How do interrupts work in LangGraph?",
    "What is a checkpointer?",
]
GREETINGS = {"hi", "hii", "hello", "hey", "heyy", "good morning", "good evening"}

st.set_page_config(page_title="LangChain Docs Helper", page_icon="🦜")
st.session_state.setdefault("messages", [])
st.session_state.setdefault("asked", 0)


def show_sources(sources):
    if sources:
        st.markdown("**Sources**")
        for s in sources:
            st.markdown(f"- [{s['title']}]({s['url']})")


def pick(question):
    st.session_state.pending = question


def clear_chat():
    st.session_state.messages = []  # the question count stays


def chat_page():
    st.title("🦜 LangChain Docs Helper")
    pending = st.session_state.pop("pending", None)
    left = MAX_QUESTIONS - st.session_state.asked
    typed = st.chat_input("Ask about LangChain...", disabled=left <= 0)
    prompt = typed or pending

    if not st.session_state.messages and not prompt:
        with st.chat_message("assistant", avatar="🦜"):
            st.markdown(
                "**Hello! 👋 Ask me your questions.**\n\n"
                "I answer from the LangChain Python docs and show you the pages I used."
            )
        for q in EXAMPLES:
            st.button(q, on_click=pick, args=(q,), disabled=left <= 0)

    for m in st.session_state.messages:
        with st.chat_message(m["role"], avatar="🦜" if m["role"] == "assistant" else "🙂"):
            st.markdown(m["content"])
            show_sources(m.get("sources"))

    if prompt:
        history = [{"role": m["role"], "content": m["content"]}
                   for m in st.session_state.messages]
        with st.chat_message("user", avatar="🙂"):
            st.markdown(prompt)
        with st.chat_message("assistant", avatar="🦜"):
            if prompt.lower().strip(" !.?") in GREETINGS:
                # Answered here, so it uses no Gemini quota
                result = {"answer": "Hello! 😊 What would you like to know about LangChain?",
                          "sources": []}
            elif left <= 0:
                st.info("You've used all your questions for this visit. 🌷")
                st.stop()
            else:
                with st.spinner(random.choice(THINKING)):
                    try:
                        result = run_llm(prompt, history)
                    except Exception as e:
                        print(f"Error: {e}")  # shows in the logs
                        st.error("I couldn't get an answer. The free AI service may be "
                                 "busy or out of quota. Please try again in a minute.")
                        st.stop()
                st.session_state.asked += 1
        st.session_state.messages += [
            {"role": "user", "content": prompt},
            {"role": "assistant", "content": result["answer"], "sources": result["sources"]},
        ]
        st.rerun()

    if st.session_state.messages:
        st.button("🧹 Clear chat", on_click=clear_chat)
    st.caption(f"{max(left, 0)} of {MAX_QUESTIONS} questions left in this visit.")


def about_page():
    st.title("🌸 About")
    st.markdown(
        "Hi, I'm **Reethika**, a student at IIT Bhilai studying computer science and "
        "data science/AI.\n\n"
        "This chatbot uses **retrieval-augmented generation (RAG)**:\n\n"
        "1. It turns a follow-up question into a standalone one.\n"
        "2. It searches the LangChain docs for the closest passages.\n"
        "3. Gemini answers using only those passages and links the pages.\n\n"
        "**Built with** Python, Streamlit, LangChain, Gemini and FAISS.\n\n"
        "[Source code](https://github.com/balthireethika/document-helper)"
    )


st.navigation(
    [st.Page(chat_page, title="Chat", icon="💬", default=True),
     st.Page(about_page, title="About", icon="🌸")],
    position="top",
).run()
