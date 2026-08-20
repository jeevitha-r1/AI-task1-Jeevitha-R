import streamlit as st
import sys
import os
import random

# ============================================================
# CONNECT TO CAMPUS BUDDY ENGINE
# ============================================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SRC_DIR = os.path.join(BASE_DIR, "src")

if SRC_DIR not in sys.path:
    sys.path.insert(0, SRC_DIR)

from campus_buddy import (
    get_response,
    sanitize,
    tell_joke,
    tell_riddle,
    fun_fact,
    motivate,
    mini_challenge,
    would_you_rather,
    suggest_break,
    light_roast,
    show_help,
    show_stats,
    BOT_NAME,
)


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Campus Buddy",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown(
    """
    <style>

    /* Main page */
    .stApp {
        background: linear-gradient(
            135deg,
            #f5f7ff 0%,
            #eef2ff 50%,
            #f8faff 100%
        );
    }

    /* Header */
    .hero {
        padding: 25px;
        border-radius: 20px;
        background: linear-gradient(
            135deg,
            #4f46e5,
            #7c3aed
        );
        color: white;
        text-align: center;
        margin-bottom: 25px;
        box-shadow: 0 8px 25px rgba(79, 70, 229, 0.25);
    }

    .hero h1 {
        font-size: 42px;
        margin-bottom: 5px;
    }

    .hero p {
        font-size: 17px;
        opacity: 0.9;
    }

    /* Feature cards */
    .feature-card {
        background: white;
        padding: 18px;
        border-radius: 16px;
        text-align: center;
        min-height: 125px;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.07);
        border: 1px solid #e5e7eb;
    }

    .feature-icon {
        font-size: 30px;
    }

    .feature-title {
        font-weight: 700;
        font-size: 16px;
        margin-top: 5px;
    }

    .feature-text {
        font-size: 13px;
        color: #6b7280;
    }

    /* Chat area */
    .chat-title {
        font-size: 25px;
        font-weight: 700;
        margin-top: 20px;
    }

    /* Prediction / response box */
    .response-box {
        padding: 20px;
        border-radius: 16px;
        background: white;
        border-left: 5px solid #6366f1;
        box-shadow: 0 4px 15px rgba(0, 0, 0, 0.06);
        margin: 10px 0;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: #ffffff;
    }

    /* Buttons */
    .stButton button {
        border-radius: 10px;
        font-weight: 600;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #6b7280;
        padding: 25px;
        font-size: 13px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SESSION STATE
# ============================================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "message_count" not in st.session_state:
    st.session_state.message_count = 0

if "fun_count" not in st.session_state:
    st.session_state.fun_count = 0


# ============================================================
# HERO SECTION
# ============================================================

st.markdown(
    """
    <div class="hero">
        <h1>🎓 Campus Buddy</h1>
        <p>
            Your rule-based AI companion for campus life,
            academics & quick mind refreshment.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.header("🎓 Campus Buddy")

    st.write(
        "A student-friendly rule-based chatbot "
        "built using Python."
    )

    st.divider()

    st.subheader("🧭 Quick Navigation")

    if st.button(
        "😂 Tell me a Joke",
        use_container_width=True
    ):
        response = tell_joke()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Tell me a joke"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1
        st.rerun()

    if st.button(
        "🧩 Give me a Riddle",
        use_container_width=True
    ):
        response = tell_riddle()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Give me a riddle"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1
        st.rerun()

    if st.button(
        "🧠 Fun Fact",
        use_container_width=True
    ):
        response = fun_fact()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Give me a fun fact"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1
        st.rerun()

    if st.button(
        "✨ Motivate Me",
        use_container_width=True
    ):
        response = motivate()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Motivate me"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1
        st.rerun()

    if st.button(
        "🎯 Mini Challenge",
        use_container_width=True
    ):
        response = mini_challenge()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Give me a challenge"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1
        st.rerun()

    if st.button(
        "🎲 Would You Rather",
        use_container_width=True
    ):
        response = would_you_rather()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Would you rather?"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1
        st.rerun()

    if st.button(
        "😎 Campus Roast",
        use_container_width=True
    ):
        response = light_roast()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Roast me"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1
        st.rerun()

    if st.button(
        "🌿 Quick Break",
        use_container_width=True
    ):
        response = suggest_break()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Suggest a break"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1
        st.rerun()

    st.divider()

    st.subheader("📊 Session")

    st.metric(
        "Messages",
        st.session_state.message_count
    )

    st.metric(
        "Fun Interactions",
        st.session_state.fun_count
    )

    st.divider()

    if st.button(
        "🗑️ Clear Chat",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.session_state.message_count = 0
        st.session_state.fun_count = 0
        st.rerun()


# ============================================================
# FEATURE CARDS
# ============================================================

st.subheader("🌟 What can Campus Buddy do?")

c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">📚</div>
            <div class="feature-title">Study Support</div>
            <div class="feature-text">
                Exams, assignments & projects
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c2:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">🏫</div>
            <div class="feature-title">Campus Info</div>
            <div class="feature-text">
                Library, canteen & buses
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c3:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">😂</div>
            <div class="feature-title">Chill Zone</div>
            <div class="feature-text">
                Jokes, riddles & fun facts
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )

with c4:
    st.markdown(
        """
        <div class="feature-card">
            <div class="feature-icon">🎯</div>
            <div class="feature-title">Mind Reset</div>
            <div class="feature-text">
                Challenges & quick breaks
            </div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# CHAT SECTION
# ============================================================

st.markdown(
    '<div class="chat-title">💬 Chat with Campus Buddy</div>',
    unsafe_allow_html=True
)

st.caption(
    "Try: “library”, “exam”, “joke”, “riddle”, "
    "“fun fact”, “motivate me”, or “I am bored”"
)


# ============================================================
# DISPLAY CHAT HISTORY
# ============================================================

for message in st.session_state.messages:

    with st.chat_message(
        message["role"]
    ):

        st.markdown(
            message["content"]
        )


# ============================================================
# CHAT INPUT
# ============================================================

user_input = st.chat_input(
    "Type your message here..."
)


if user_input:

    clean_input = sanitize(
        user_input
    )

    if not clean_input:
        st.warning(
            "Please type something first 🙂"
        )
        st.stop()

    # --------------------------------------------------------
    # STORE USER MESSAGE
    # --------------------------------------------------------

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_input
        }
    )

    st.session_state.message_count += 1

    # --------------------------------------------------------
    # GET RESPONSE FROM ORIGINAL ENGINE
    # --------------------------------------------------------

    response = get_response(
        clean_input
    )

    # --------------------------------------------------------
    # DETECT FUN INTERACTION
    # --------------------------------------------------------

    fun_words = [
        "joke",
        "riddle",
        "fun fact",
        "motivate",
        "challenge",
        "would you rather",
        "roast",
        "break",
        "bored"
    ]

    if any(
        word in clean_input
        for word in fun_words
    ):
        st.session_state.fun_count += 1

    # --------------------------------------------------------
    # STORE BOT RESPONSE
    # --------------------------------------------------------

    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )

    st.rerun()


# ============================================================
# QUICK PROMPTS
# ============================================================

st.divider()

st.subheader("⚡ Quick Prompts")

q1, q2, q3, q4 = st.columns(4)

with q1:

    if st.button(
        "😂 Make me laugh",
        use_container_width=True
    ):

        response = tell_joke()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Make me laugh"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1

        st.rerun()


with q2:

    if st.button(
        "🧩 Challenge my brain",
        use_container_width=True
    ):

        response = tell_riddle()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Challenge my brain"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1

        st.rerun()


with q3:

    if st.button(
        "🌟 Give me motivation",
        use_container_width=True
    ):

        response = motivate()

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Give me motivation"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1

        st.rerun()


with q4:

    if st.button(
        "🎲 Surprise me",
        use_container_width=True
    ):

        response = random.choice(
            [
                tell_joke(),
                fun_fact(),
                mini_challenge(),
                would_you_rather(),
                motivate()
            ]
        )

        st.session_state.messages.append(
            {
                "role": "user",
                "content": "Surprise me!"
            }
        )

        st.session_state.messages.append(
            {
                "role": "assistant",
                "content": response
            }
        )

        st.session_state.fun_count += 1

        st.rerun()


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <div class="footer">
        🎓 Campus Buddy • Rule-Based AI Chatbot
        <br>
        Built with Python + Streamlit
        <br>
        <small>
        INPUT → SANITIZE → RULE ENGINE → RESPONSE
        </small>
    </div>
    """,
    unsafe_allow_html=True
)