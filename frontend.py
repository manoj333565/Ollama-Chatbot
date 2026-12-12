import streamlit as st

from backened import ask_ollama

st.set_page_config(
    page_title="Ollam Chatbot",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 Ollama Chatbot")
st.caption("powered by Llama 3.2")

question = st.chat_input("Ask me anythong")

if question:
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("Ollama Chatbot"):
        with st.spinner("Thinking......"):
            answer = ask_ollama(question)
            
        st.write(answer)

