"""A Streamlit chatbot for a Python assignment."""

import json
import os
from pathlib import Path

import streamlit as st
from openai import APIConnectionError, APIStatusError, OpenAI, RateLimitError


st.set_page_config(
    page_title="ChatLab | Python chatbot",
    layout="wide",
)

SYSTEM_PROMPTS = {
    "Learning assistant": (
        "You are a patient learning assistant. Explain concepts clearly, "
        "use examples, and help learners understand. Be honest about "
        "uncertainty. Never claim to have executed code you have not executed."
    ),
    "Python tutor": (
        "You are a friendly Python tutor. Explain code and dependencies "
        "with short, runnable examples. Help the learner reason through "
        "problems. Be honest about uncertainty."
    ),
    "Writing helper": (
        "Help the user improve clarity, spelling, and organization while "
        "preserving their ideas. Do not invent citations or personal experiences."
    ),
}


@st.cache_resource
def get_client():
    """Reuse network connections, not a user's conversation."""
    proxy_url = os.getenv("AI_INTEGRATIONS_OPENAI_BASE_URL")

    if proxy_url:
        key = os.getenv("AI_INTEGRATIONS_OPENAI_API_KEY")
        if not key:
            return None

        return OpenAI(
            base_url=proxy_url,
            api_key=key,
            timeout=60,
            max_retries=2,
        )

    key = os.getenv("OPENAI_API_KEY")

    if not key:
        return None

    return OpenAI(
        api_key=key,
        timeout=60,
        max_retries=2,
    )


@st.cache_data
def read_project_guide():
    """Cache public documentation, not private conversations."""
    return Path(__file__).with_name("ASSIGNMENT.md").read_text(
        encoding="utf-8"
    )


if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None

client = get_client()

with st.sidebar:
    st.title("ChatLab")
    st.caption("A PYTHON LEARNING PROJECT")
    st.divider()

    st.subheader("Make it your assistant")

    mode = st.selectbox(
        "Assistant role",
        list(SYSTEM_PROMPTS),
    )

    detail = st.select_slider(
        "Response detail",
        options=["Brief", "Balanced", "Detailed"],
        value="Balanced",
    )

    st.caption("Changes apply to your next message.")

    if st.button("Start a new chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_prompt = None
        st.rerun()

    st.download_button(
        "Download conversation",
        data=json.dumps(st.session_state.messages, indent=2),
        file_name="chatlab-conversation.json",
        mime="application/json",
        disabled=not st.session_state.messages,
        use_container_width=True,
    )

    st.divider()
    st.caption("BUILT WITH")
    st.markdown("**Python** · Streamlit · OpenAI")

    st.caption(
        "Chats stay in this browser session, not a database. "
        "Refreshing or disconnecting can clear them. "
        "Download anything you want to keep."
    )

st.caption("CHATLAB / STREAMLIT CHATBOT DEMO")
st.title("A little curiosity. A useful conversation.")
st.write(
    "Ask a question, explore Python, or work through an idea—"
    "one message at a time."
)

chat_tab, guide_tab, project_tab = st.tabs(
    ["Your conversation", "Assignment guide", "About the project"]
)

with guide_tab:
    st.markdown(read_project_guide())

with project_tab:
    st.subheader("Small project. Real building blocks.")

    st.write(
        "This chatbot shows how a Python application combines "
        "a user-interface library, an AI SDK, dependencies, "
        "session state, caching, and error handling."
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("#### Project files")

        st.code(
            "app.py             # Interface and chat flow\n"
            "requirements.txt   # Direct dependency versions\n"
            "README.md          # Setup instructions\n"
            "ASSIGNMENT.md      # Concepts explained\n"
            ".env.example       # Environment variable names",
            language="text",
        )

    with col2:
        st.markdown("#### Security boundaries")

        st.write(
            "API credentials are read on the server and never "
            "entered in chat. GitHub repository roles control "
            "who can edit code; they do not sign users into "
            "this chatbot. This demo does not implement "
            "application login or RBAC."
        )

    st.info(
        "This is an educational demo, not a private or "
        "production-hardened service. Do not enter confidential "
        "information. AI answers may be incorrect."
    )

with chat_tab:
    if client is None:
        st.warning(
            "AI is not configured. Set OPENAI_API_KEY in your "
            "hosting platform's secret manager or operating "
            "system environment. Never paste a key into chat."
        )
    else:
        st.caption(
            "OpenAI connected · Replit credit billing applies"
            if os.getenv("AI_INTEGRATIONS_OPENAI_BASE_URL")
            else "OpenAI connected · Provider usage charges apply"
        )

    if not st.session_state.messages:
        st.subheader("What would you like to explore?")

        suggestions = [
            (
                "Understand dependencies",
                "What is the difference between a Python "
                "library and a dependency?",
            ),
            (
                "Learn how this works",
                "How do Streamlit and OpenAI work together "
                "in a Python chatbot?",
            ),
            (
                "Plan better maintenance",
                "How should I troubleshoot a chatbot "
                "that stops responding?",
            ),
        ]

        columns = st.columns(3)

        for column, (label, question) in zip(columns, suggestions):
            with column:
                if st.button(
                    label,
                    use_container_width=True,
                    disabled=client is None,
                ):
                    st.session_state.pending_prompt = question

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    unanswered = bool(
        st.session_state.messages
        and st.session_state.messages[-1]["role"] == "user"
    )

    if unanswered:
        st.info(
            "Your last message has no saved response. "
            "Retry it or start a new chat."
        )

        if st.button("Retry last message", disabled=client is None):
            st.session_state.pending_prompt = "__retry__"

    typed_prompt = st.chat_input(
        "Ask your assistant a question…",
        disabled=client is None or unanswered,
        max_chars=6000,
    )

    prompt = typed_prompt or st.session_state.pending_prompt
    st.session_state.pending_prompt = None

    if prompt and client is not None:
        if prompt != "__retry__":
            st.session_state.messages.append(
                {"role": "user", "content": prompt}
            )

            with st.chat_message("user"):
                st.markdown(prompt)

        instructions = (
            SYSTEM_PROMPTS[mode]
            + f"\nUse a {detail.lower()} level of detail."
        )

        # Limit AI context while retaining the full session for export.
        recent = st.session_state.messages[-21:]

        if recent and recent[0]["role"] == "assistant":
            recent = recent[1:]

        with st.chat_message("assistant"):
            try:
                stream = client.chat.completions.create(
                    model=os.getenv("OPENAI_MODEL", "gpt-5-mini"),
                    messages=[
                        {"role": "system", "content": instructions},
                        *recent,
                    ],
                    stream=True,
                    max_completion_tokens=8192,
                )

                answer = st.write_stream(stream)

                if not isinstance(answer, str) or not answer.strip():
                    raise ValueError("No text returned")

                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )

                st.rerun()

            except RateLimitError:
                st.error(
                    "The AI usage limit was reached. "
                    "Check provider billing or try again later."
                )

            except APIConnectionError:
                st.error(
                    "Could not reach the AI provider. "
                    "Please retry in a moment."
                )

            except APIStatusError:
                st.error(
                    "The AI provider rejected this request. "
                    "Check your model, credentials, and provider "
                    "status, then retry."
                )

            except (ValueError, TypeError):
                st.error(
                    "The provider did not return a usable "
                    "text response. Please retry."
                )

        if st.session_state.messages[-1]["role"] == "user":
            if st.button("Try this message again"):
                st.session_state.pending_prompt = "__retry__"
                st.rerun()
