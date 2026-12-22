import streamlit as st

from backend.core import run_llm

st.set_page_config(page_title="LangChain Docs Helper", page_icon="📚")
st.title("📚 LangChain Docs Helper")
st.caption("Ask questions about the LangChain Python docs. Answers come only from the indexed pages.")

if "messages" not in st.session_state:
    st.session_state.messages = []


def show_sources(sources):
    if sources:
        st.markdown("**Sources**")
        for s in sources:
            st.markdown(f"- [{s['title']}]({s['url']})")


# Show earlier messages
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])
        show_sources(m.get("sources"))

prompt = st.chat_input("Ask about LangChain...")

if prompt:
    with st.chat_message("user"):
        st.markdown(prompt)

    history = [{"role": m["role"], "content": m["content"]}
               for m in st.session_state.messages]

    with st.chat_message("assistant"):
        with st.spinner("Searching the docs..."):
            try:
                result = run_llm(prompt, history)
            except Exception as e:
                st.error(f"Something went wrong: {e}")
                st.stop()
        st.markdown(result["answer"])
        show_sources(result["sources"])

    st.session_state.messages.append({"role": "user", "content": prompt})
    st.session_state.messages.append(
        {"role": "assistant", "content": result["answer"], "sources": result["sources"]}
    )
