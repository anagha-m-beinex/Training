import json
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from pydantic import ValidationError

from documents import CHAT_DOC_PROMPT, fit_to_limit, read_document
from schema import PROMPT, RESPONSE_FORMAT, Resume
from tools import chat_with_tools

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


def show_resume(data):
    st.markdown(f"**Name:** {data['name'] or 'Not found'}")
    for title, key in [("Education", "education"), ("Skills", "skills")]:
        st.markdown(f"**{title}:** {', '.join(data[key]) or 'Not found'}")
    st.markdown("**Work experience:**")
    if data["work_experience"]:
        st.table([{k: v or "Not found" for k, v in job.items()} for job in data["work_experience"]])
    else:
        st.markdown("Not found")


def show_tools(used):
    for call in used:
        with st.expander(f"Tool used: {call['tool']}", expanded=True):
            st.markdown(f"**Arguments:** `{call['arguments']}`")
            st.markdown("**Output:**")
            st.json(call["output"])


def extract_resume(text, max_tokens):
    completion = client.chat.completions.create(
        model=MODEL,
        messages=[{"role": "system", "content": PROMPT}, {"role": "user", "content": text}],
        temperature=0,
        max_completion_tokens=max_tokens,
        reasoning_effort="low",
        response_format=RESPONSE_FORMAT,
    )
    return Resume.model_validate_json(completion.choices[0].message.content or "")


with st.sidebar:
    st.header("Settings")
    mode = st.radio("Response mode", ["Normal chat", "Structured JSON"])
    system_prompt = st.text_area("System prompt", "You are a helpful assistant. Answer in simple words.")
    temperature = st.slider("Temperature", min_value=0.0, max_value=1.5, value=0.7, step=0.1)
    max_tokens = st.slider("Max output tokens", min_value=256, max_value=4096, value=1024, step=128)
    uploaded = st.file_uploader("Upload a PDF or TXT", type=["pdf", "txt"], max_upload_size=5)
    summarize = st.button("Summarize document", disabled=uploaded is None)
    if st.button("Clear conversation"):
        st.session_state.messages = []
        st.rerun()

if "messages" not in st.session_state:
    st.session_state.messages = []

document = ""
file_id = uploaded.file_id if uploaded else None
if st.session_state.get("file_id") != file_id:
    st.session_state.file_id = file_id
    st.session_state.messages = []

if uploaded:
    try:
        text = read_document(uploaded.name, uploaded.getvalue())
        document, shortened = fit_to_limit(text)
        st.success(f"{uploaded.name}: {len(text)} characters extracted")
        if shortened:
            st.warning(f"Long document. Only the first {len(document)} characters are sent to the model.")
        with st.expander("Extracted content"):
            st.text(text)
    except ValueError as error:
        st.error(str(error))

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        if "data" in message:
            show_resume(message["data"])
        else:
            show_tools(message.get("tools", []))
            st.markdown(message["content"])

prompt = st.chat_input("Ask me anything...")
if summarize and document:
    prompt = "Summarize the uploaded document in 5 short points."
if uploaded and not document:
    prompt = None

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    if mode == "Normal chat" or summarize:
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    history = [{"role": m["role"], "content": m["content"]} for m in st.session_state.messages]
                    system = system_prompt
                    if document:
                        system = f"{system_prompt}\n\n{CHAT_DOC_PROMPT}{document}"
                    answer, used = chat_with_tools(
                        client,
                        MODEL,
                        [{"role": "system", "content": system}] + history,
                        temperature,
                        max_tokens,
                    )
                    show_tools(used)
                    st.markdown(answer)
                    st.session_state.messages.append({"role": "assistant", "content": answer, "tools": used})
                except Exception as exc:
                    st.error(f"API request failed, please try again: {exc}")
    else:
        with st.chat_message("assistant"):
            try:
                with st.spinner("Extracting..."):
                    data = extract_resume(prompt, max_tokens).model_dump()
                if not any(data.values()):
                    st.warning("No resume details found in this text.")
                show_resume(data)
                st.session_state.messages.append(
                    {"role": "assistant", "content": json.dumps(data), "data": data}
                )
            except ValidationError as exc:
                st.error(f"The response did not match the expected structure: {exc}")
            except Exception as exc:
                st.error(f"API request failed (try more output tokens): {exc}")