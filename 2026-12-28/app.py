import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

ICON = (
    '<svg xmlns="http://www.w3.org/2000/svg" width="40" height="40" viewBox="0 0 24 24" '
    'fill="none" stroke="#ff4b4b" stroke-width="2" stroke-linejoin="round">'
    '<path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>'
)

st.set_page_config(page_title="LLM Chatbot", page_icon=ICON, layout="wide")

background = "#0e1117"
CSS = (
    "<style>[data-testid='stElementContainer']:has(.app-header)"
    f"{{position:sticky;top:3.75rem;z-index:99;padding-bottom:1rem;background:{background}}}</style>"
)
HEADER = (
    f"<div class='app-header'><h1>{ICON} LLM Chatbot</h1>"
    "<p>Ask away. Big ideas start with small questions.</p></div>"
)
st.markdown(CSS + HEADER, unsafe_allow_html=True)

api_key = os.getenv("GROQ_API_KEY")
if not api_key:
    st.error("GROQ_API_KEY is missing. Add it to your .env file and restart the app.")
    st.stop()

client = Groq(api_key=api_key)
MODEL = "openai/gpt-oss-20b"

with st.sidebar:
    st.header("Settings")
    system_prompt = st.text_area("System prompt", "You are a helpful assistant. Answer in simple words.")
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.5, value=0.7, step=0.1)
    max_tokens = st.slider("Max output tokens", min_value=256, max_value=4096, value=1024, step=128)
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                completion = client.chat.completions.create(
                    model=MODEL,
                    messages=[{"role": "system", "content": system_prompt}] + st.session_state.messages,
                    temperature=temperature,
                    max_completion_tokens=max_tokens,
                    reasoning_effort="low",
                )
                answer = completion.choices[0].message.content or "I couldn't generate a response."
                st.markdown(answer)
                st.session_state.messages.append({"role": "assistant", "content": answer})
            except Exception as exc:
                st.error(f"API request failed: {exc}")
                