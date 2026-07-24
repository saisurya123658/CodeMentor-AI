import streamlit as st
from utils.llm import MentorAI

# ---------------- Page Config ----------------
st.set_page_config(
    page_title="CodeMentor AI",
    page_icon="🤖",
    layout="wide"
)

# ---------------- Sidebar ----------------
st.sidebar.title("🤖 CodeMentor AI")

st.sidebar.markdown("""
### Features

✅ Ask questions from PDFs

✅ ChromaDB Retrieval

✅ Gemini AI

✅ Resume / Notes Assistant
""")

if st.sidebar.button("🗑 Clear Chat"):
    st.session_state.messages = []
    st.rerun()

# ---------------- Initialize AI ----------------
@st.cache_resource
def load_ai():
    return MentorAI()

agent = load_ai()

# ---------------- Chat History ----------------
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("📚 CodeMentor AI")

st.caption("Ask anything from your uploaded knowledge base.")

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# ---------------- Chat Input ----------------
question = st.chat_input("Ask your question...")

if question:

    # User message
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.markdown(question)

    # AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            answer = agent.ask(question)

            st.markdown(answer)

    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )