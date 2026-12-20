
import os
import json
import streamlit as st
from groq import Groq
from dotenv import load_dotenv

# ==========================================
# 1. CONFIGURATION
# ==========================================

load_dotenv()

st.set_page_config(
    page_title="AI Chat Studio",
    page_icon="🤖",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-title {
        font-size: 36px;
        font-weight: 750;
        margin-bottom: 0;
    }

    .subtitle {
        color: #999999;
        margin-bottom: 25px;
    }

    .stChatMessage {
        border-radius: 14px;
    }

    div.stButton > button {
        border-radius: 10px;
        min-height: 42px;
    }
</style>
""", unsafe_allow_html=True)


# ==========================================
# 2. API CONFIGURATION
# ==========================================

def get_config(name):
    value = os.getenv(name)

    if value:
        return value

    try:
        return st.secrets[name]
    except Exception:
        return None


API_KEY = get_config("GROQ_API_KEY")
MODEL = get_config("GROQ_MODEL")

st.markdown(
    '<div class="main-title">🤖 AI Chat Studio</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your personal AI-powered assistant</div>',
    unsafe_allow_html=True
)

if not API_KEY or not MODEL:
    st.error("Configure GROQ_API_KEY and GROQ_MODEL first.")
    st.stop()

client = Groq(api_key=API_KEY)


# ==========================================
# 3. SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "input_tokens" not in st.session_state:
    st.session_state.input_tokens = 0

if "output_tokens" not in st.session_state:
    st.session_state.output_tokens = 0

if "last_usage" not in st.session_state:
    st.session_state.last_usage = 0

if "pending_prompt" not in st.session_state:
    st.session_state.pending_prompt = None


# ==========================================
# 4. SIDEBAR SETTINGS
# ==========================================

with st.sidebar:

    st.title("⚙️ Settings")

    st.subheader("AI Instructions")

    custom_instructions = st.text_area(
        "Tell the AI how to behave",
        value=(
            "You are a helpful AI assistant. "
            "Explain concepts in simple English. "
            "Use examples when necessary."
        ),
        height=130
    )

    st.divider()

    st.subheader("Model Parameters")

    temperature = st.slider(
        "Temperature",
        0.0,
        2.0,
        0.7,
        0.1
    )

    max_tokens = st.slider(
        "Maximum Response Tokens",
        100,
        2000,
        500,
        100
    )

    history_limit = st.slider(
        "Previous Exchanges to Send",
        1,
        20,
        10
    )

    st.caption(
        "Older messages remain visible but only the "
        "most recent exchanges are sent to the AI."
    )

    st.divider()

    st.subheader("📊 Token Dashboard")

    st.metric(
        "Last Request",
        st.session_state.last_usage
    )

    st.metric(
        "Input Tokens",
        st.session_state.input_tokens
    )

    st.metric(
        "Output Tokens",
        st.session_state.output_tokens
    )

    st.metric(
        "Session Total",
        st.session_state.input_tokens
        + st.session_state.output_tokens
    )

    st.divider()

    # Export conversation
    export_data = json.dumps(
        st.session_state.messages,
        indent=4,
        ensure_ascii=False
    )

    st.download_button(
        "📥 Download Chat History",
        data=export_data,
        file_name="chat_history.json",
        mime="application/json",
        use_container_width=True
    )

    # Clear conversation
    if st.button(
        "🗑️ Clear Conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.session_state.input_tokens = 0
        st.session_state.output_tokens = 0
        st.session_state.last_usage = 0
        st.rerun()


# ==========================================
# 5. WELCOME SCREEN
# ==========================================

if not st.session_state.messages:

    st.markdown("## What would you like to explore today?")

    st.write(
        "Ask questions, learn new concepts, "
        "write code or explore ideas with AI."
    )

    st.markdown("### ✨ Try these prompts")

    col1, col2 = st.columns(2)

    if col1.button(
        "🐍 Explain Python",
        use_container_width=True
    ):
        st.session_state.pending_prompt = (
            "Explain Python programming in simple English."
        )
        st.rerun()

    if col2.button(
        "🤖 Explain Generative AI",
        use_container_width=True
    ):
        st.session_state.pending_prompt = (
            "Explain Generative AI with practical examples."
        )
        st.rerun()

    if col1.button(
        "💻 Write a Python program",
        use_container_width=True
    ):
        st.session_state.pending_prompt = (
            "Write a Python program to check whether a number is prime."
        )
        st.rerun()

    if col2.button(
        "📚 Create a study plan",
        use_container_width=True
    ):
        st.session_state.pending_prompt = (
            "Create a beginner-friendly weekly programming study plan."
        )
        st.rerun()


# ==========================================
# 6. DISPLAY CHAT HISTORY
# ==========================================

for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])


# ==========================================
# 7. USER INPUT
# ==========================================

user_input = st.chat_input(
    "Message AI Chat Studio..."
)

prompt = (
    st.session_state.pending_prompt
    or user_input
)

st.session_state.pending_prompt = None


# ==========================================
# 8. GENERATE AI RESPONSE
# ==========================================

if prompt:

    # Display user question
    with st.chat_message("user"):
        st.markdown(prompt)

    # Select recent conversation history
    recent_messages = (
        st.session_state.messages[-(history_limit * 2):]
    )

    conversation = [
        {
            "role": "system",
            "content": custom_instructions
        }
    ]

    conversation.extend(recent_messages)

    conversation.append({
        "role": "user",
        "content": prompt
    })

    try:

        with st.chat_message("assistant"):

            with st.spinner("Thinking..."):

                response = client.chat.completions.create(
                    model=MODEL,
                    messages=conversation,
                    temperature=temperature,
                    max_completion_tokens=max_tokens
                )

                ai_response = (
                    response.choices[0].message.content
                )

                if not ai_response:
                    raise ValueError("Empty AI response received.")

                st.markdown(ai_response)

        # Save only successful conversations
        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        st.session_state.messages.append({
            "role": "assistant",
            "content": ai_response
        })

        # Track token usage
        if response.usage:

            input_count = response.usage.prompt_tokens
            output_count = response.usage.completion_tokens

            st.session_state.input_tokens += input_count
            st.session_state.output_tokens += output_count

            st.session_state.last_usage = (
                response.usage.total_tokens
            )

    except Exception as error:

        error_type = type(error).__name__

        if error_type == "AuthenticationError":
            st.error("Invalid API key. Check your Groq credentials.")

        elif error_type == "RateLimitError":
            st.error("API rate limit reached. Please try again later.")

        elif error_type == "APIConnectionError":
            st.error("Network connection failed. Check your internet.")

        else:
            st.error(f"Request failed: {error}")

# ==========================================
# 9. FOOTER
# ==========================================

st.divider()

st.caption(
    "AI Chat Studio | Built with Python, Streamlit and Groq API"
)
