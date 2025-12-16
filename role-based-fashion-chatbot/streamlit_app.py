import os
import streamlit as st
from openai import OpenAI

from app.prompts import ROLE_CATALOG, build_system_prompt

APP_TITLE = "🧥 Role-based Creative Chatbot"
APP_SUBTITLE = "Select a creative role and ask your question!"

st.set_page_config(page_title="Role-based Creative Chatbot", page_icon="🧥", layout="wide")

def get_api_key() -> str:
    # Priority:
    # 1) User input in sidebar
    # 2) Streamlit secrets (Streamlit Cloud)
    # 3) Environment variable
    if "user_api_key" in st.session_state and st.session_state.user_api_key:
        return st.session_state.user_api_key.strip()
    if "OPENAI_API_KEY" in st.secrets:
        return str(st.secrets["OPENAI_API_KEY"]).strip()
    return str(os.getenv("OPENAI_API_KEY", "")).strip()

def init_state():
    st.session_state.setdefault("messages", [])
    st.session_state.setdefault("role_id", "fashion_stylist")
    st.session_state.setdefault("model", "gpt-4o-mini")
    st.session_state.setdefault("temperature", 0.7)

init_state()

with st.sidebar:
    st.title("🔑 API & Role Settings")
    st.text_input("Enter your OpenAI API Key:", type="password", key="user_api_key",
                  placeholder="sk-xxxxxxxxxxxxxxxx")
    st.caption("Tip: On Streamlit Cloud, set `OPENAI_API_KEY` in **Secrets** instead.")

    st.divider()
    role_names = {k: v["label"] for k, v in ROLE_CATALOG.items()}
    st.selectbox("Choose a role:", options=list(role_names.keys()),
                 format_func=lambda k: role_names[k], key="role_id")

    role = ROLE_CATALOG[st.session_state.role_id]
    st.info(role["sidebar_blurb"])

    st.divider()
    st.selectbox("Model:", options=["gpt-4o-mini", "gpt-5 mini", "gpt-5.2"],
                 index=0, key="model")
    st.slider("Temperature:", min_value=0.0, max_value=1.0, value=st.session_state.temperature,
              step=0.05, key="temperature")

col_left, col_right = st.columns([1, 2], gap="large")

with col_right:
    st.markdown(f"# {APP_TITLE}")
    st.markdown(f"### {APP_SUBTITLE}")

    # Chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    # Input
    user_text = st.chat_input("Enter your question or idea…")

    if user_text:
        api_key = get_api_key()
        if not api_key:
            st.error("No OpenAI API key found. Add it in the sidebar, Streamlit secrets, or as an environment variable.")
            st.stop()

        client = OpenAI(api_key=api_key)

        # Append user message
        st.session_state.messages.append({"role": "user", "content": user_text})
        with st.chat_message("user"):
            st.markdown(user_text)

        system_prompt = build_system_prompt(role_id=st.session_state.role_id)

        # Build conversation payload (system + history)
        input_messages = [{"role": "system", "content": system_prompt}]
        input_messages.extend(st.session_state.messages)

        # Generate assistant response (non-streaming for simplicity + reliability on Streamlit Cloud)
        with st.chat_message("assistant"):
            with st.spinner("Thinking…"):
                try:
                    resp = client.responses.create(
                        model=st.session_state.model,
                        input=input_messages,
                        temperature=st.session_state.temperature,
                    )
                    assistant_text = resp.output_text
                except Exception as e:
                    st.error(f"API call failed: {e}")
                    st.stop()

            st.markdown(assistant_text)

        st.session_state.messages.append({"role": "assistant", "content": assistant_text})

with col_left:
    st.markdown("## Role")
    role = ROLE_CATALOG[st.session_state.role_id]
    st.markdown(f"**{role['label']}**")
    st.write(role["description"])

    st.markdown("## Example prompts")
    for ex in role["examples"]:
        st.code(ex)

    st.divider()
    if st.button("🧹 Clear chat"):
        st.session_state.messages = []
        st.rerun()
