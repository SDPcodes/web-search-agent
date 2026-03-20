import streamlit as st
from agent import WebSearchAgent

st.set_page_config(page_title="AI Web Agent")

st.title("🌐 AI Web Search Agent (Tavily Powered)")

agent = WebSearchAgent()

query = st.text_input("Ask a question")

if st.button("Search"):
    if query:
        with st.spinner("Searching and analyzing..."):
            result = agent.run(query)
            st.write(result)