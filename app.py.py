import os
import unicodedata

import streamlit as st
from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage
from langchain_groq import ChatGroq

load_dotenv()

st.set_page_config(
    page_title="Chat With Me",
    page_icon="💬",
    layout="centered",
)

SYSTEM_MESSAGE = (
    "You are a helpful AI assistant. Answer clearly and concisely, "
    "usually in 1-2 sentences unless the user asks for more detail. "
    "If asked who you are, including in Bengali or transliterated Bengali, "
    "reply exactly: 'I am an LLM Developed by Sohel.'"
)
IDENTITY_ANSWER = "I am an LLM Developed by Sohel."
IDENTITY_QUESTIONS = (
    "who are you",
    "who r u",
    "ke tumi",
    "tumi ke",
    "তুমি কে",
    "কে তুমি",
    "আপনি কে",
    "কে আপনি",
)
SUGGESTIONS = [
    "Explain a complex topic simply",
    "Help me brainstorm an idea",
    "Write a quick Python example",
]


@st.cache_resource
def get_model():
    return ChatGroq(model="openai/gpt-oss-120b", streaming=True)


def start_new_chat():
    st.session_state.chat_history = [SystemMessage(content=SYSTEM_MESSAGE)]


def is_identity_question(prompt: str) -> bool:
    normalized_prompt = "".join(
        (
            character.casefold()
            if character.isspace()
            or unicodedata.category(character)[0] in {"L", "M", "N"}
            else " "
        )
        for character in prompt
    )
    normalized_prompt = " ".join(normalized_prompt.split())
    return any(question in normalized_prompt for question in IDENTITY_QUESTIONS)


if "chat_history" not in st.session_state:
    start_new_chat()

st.markdown(
    """
    <style>
    .stApp {
        background:
            radial-gradient(ellipse at 50% 0%, rgba(84, 105, 212, 0.10), transparent 42%),
            var(--background-color);
    }
    [data-testid="stChatMessage"] {
        border: 1px solid rgba(128, 128, 128, 0.14);
        border-radius: 18px;
        padding: 0.7rem 0.95rem;
        margin-bottom: 0.65rem;
        background: rgba(128, 128, 128, 0.035);
        max-width: 88%;
        width: fit-content;
    }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarUser"]) {
        margin-left: auto;
        background: rgba(84, 105, 212, 0.10);
        border-color: rgba(84, 105, 212, 0.22);
    }
    [data-testid="stChatMessage"]:has([data-testid="stChatMessageAvatarAssistant"]) {
        margin-right: auto;
    }
    [data-testid="stChatMessage"] [data-testid="stMarkdownContainer"] {
        font-size: 0.91rem;
        line-height: 1.55;
    }
    [data-testid="stChatMessage"] p,
    [data-testid="stChatMessage"] li {
        font-size: 0.91rem;
        line-height: 1.55;
    }
    [data-testid="stChatInput"] {
        border-radius: 16px;
    }
    [data-testid="stSidebar"] {
        border-right: 1px solid rgba(128, 128, 128, 0.15);
    }
    </style>
    """,
    unsafe_allow_html=True,
)

with st.sidebar:
    st.markdown("##Chat With Me")
    st.caption("A thoughtful assistant, ready when you are.")
    st.divider()

    if st.button("＋  New conversation", use_container_width=True, type="primary"):
        start_new_chat()
        st.rerun()

    messages = [
        message
        for message in st.session_state.chat_history
        if isinstance(message, (HumanMessage, AIMessage))
    ]
    st.markdown("#### This conversation")
    message_count = sum(isinstance(message, HumanMessage) for message in messages)
    st.caption(f"{message_count} message{'s' if message_count != 1 else ''}")

    with st.expander("Browse conversation", expanded=False):
        if messages:
            history_query = (
                st.text_input(
                    "Search this conversation",
                    placeholder="Filter messages...",
                    key="history_search",
                    label_visibility="collapsed",
                )
                .strip()
                .casefold()
            )
            filtered_messages = [
                message
                for message in messages
                if not history_query or history_query in str(message.content).casefold()
            ]
            st.caption(f"Showing {len(filtered_messages)} of {len(messages)} messages")

            for message in filtered_messages:
                is_user = isinstance(message, HumanMessage)
                label = "You" if is_user else "Assistant"
                excerpt = str(message.content).replace("\n", " ").strip()
                if len(excerpt) > 54:
                    excerpt = f"{excerpt[:51]}..."
                with st.expander(
                    f"{'👤' if is_user else '✨'} {label} · {excerpt}",
                    expanded=False,
                ):
                    st.markdown(message.content)

            transcript = "\n\n".join(
                f"{'You' if isinstance(message, HumanMessage) else 'Assistant'}:\n"
                f"{message.content}"
                for message in messages
            )
            st.download_button(
                "⬇️ Download conversation",
                data=transcript,
                file_name="chat-conversation.txt",
                mime="text/plain",
                use_container_width=True,
            )
        else:
            st.caption("Your messages will appear here.")

    st.divider()
    if os.getenv("GROQ_API_KEY"):
        st.caption("I'm ready")
    else:
        st.warning(
            "Add `GROQ_API_KEY` to your `.env` file to start chatting.",
            icon="🔑",
        )

if not messages:
    st.markdown(
        """
        <div style="text-align:center; padding: 2.2rem 0 1.4rem;">
          <div style="font-size:2.6rem; line-height:1.2;">✦</div>
          <h1 style="margin:.35rem 0 .4rem; font-size:2.2rem;">What can I help with?</h1>
          <p style="opacity:.68; margin:0;">Ask a question, explore an idea, or get something done.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    st.markdown("### Your conversation")

for message in st.session_state.chat_history:
    if isinstance(message, HumanMessage):
        role = "user"
    elif isinstance(message, AIMessage):
        role = "assistant"
    else:
        continue

    with st.chat_message(role):
        st.markdown(message.content)

if not messages:
    prompt_columns = st.columns(len(SUGGESTIONS))
    for index, (column, suggestion) in enumerate(zip(prompt_columns, SUGGESTIONS)):
        with column:
            if st.button(
                suggestion,
                key=f"suggestion_{index}",
                use_container_width=True,
            ):
                st.session_state.suggested_prompt = suggestion
                st.rerun()

user_input = st.chat_input("Message the assistant...")
prompt = st.session_state.pop("suggested_prompt", None) or user_input

if prompt and prompt.strip():
    prompt = prompt.strip()
    st.session_state.chat_history.append(HumanMessage(content=prompt))

    with st.chat_message("user"):
        st.markdown(prompt)

    if is_identity_question(prompt):
        response = IDENTITY_ANSWER
        with st.chat_message("assistant"):
            st.markdown(response)
        st.session_state.chat_history.append(AIMessage(content=response))
    else:
        try:
            model = get_model()
            with st.chat_message("assistant"):
                response = st.write_stream(
                    chunk.content
                    for chunk in model.stream(st.session_state.chat_history)
                    if isinstance(chunk.content, str)
                )
            st.session_state.chat_history.append(AIMessage(content=response))
        except Exception as error:
            st.error(
                "I couldn't generate a response. Please check your Groq setup and try again."
            )
            st.caption(f"Details: {error}")
