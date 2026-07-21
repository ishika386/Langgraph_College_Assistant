import streamlit as st
from conditional_RAG import workflow


st.set_page_config(
    page_title="College Assistant",
    page_icon="🎓",
    layout="centered",
)

# --- Custom CSS ---
st.markdown("""
<style>
.main-header {
    text-align: center;
    padding: 1rem 0 0.5rem 0;
}
.main-header h1 {
    font-size: 2.2rem;
    margin-bottom: 0.2rem;
}
.main-header p {
    color: #888;
    font-size: 0.95rem;
}
.stChatMessage {
    border-radius: 12px;
}
div[data-testid="stChatInput"] {
    border-radius: 12px;
}
.query-badge {
    display: inline-block;
    padding: 2px 10px;
    border-radius: 999px;
    font-size: 0.7rem;
    font-weight: 600;
    margin-bottom: 4px;
}
.badge-academic { background-color: #1f3a5f; color: #93c5fd; }
.badge-fee { background-color: #4a3110; color: #fcd34d; }
.badge-general { background-color: #1f4a2e; color: #86efac; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="main-header">
    <h1>🎓 College Assistant</h1>
    <p>Ask me about academics, fees, or anything else campus-related</p>
</div>
""", unsafe_allow_html=True)

# --- Sidebar: programme selection ---
with st.sidebar:
    st.header("⚙️ Setup")

    programme_map = {
        "BCA": "BCA",
        "BBA": "BBA",
        "B.Com (H)": "B.Com (H)",
    }

    student_programme = st.selectbox(
        "Select your programme",
        options=list(programme_map.keys()),
        index=0,
    )

    st.markdown("---")
    st.caption(f"📌 Currently set as: **{student_programme}** student")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.lc_messages = []
        st.rerun()

    st.markdown("---")
    st.caption("Routes queries to:")
    st.caption("📘 Academic Handbook (RAG)")
    st.caption("💰 Fee Structure (RAG)")
    st.caption("💬 General Knowledge")

# --- Session state init ---
if "messages" not in st.session_state:
    st.session_state.messages = []  # for display: list of {"role", "content", "query_type"}

if "lc_messages" not in st.session_state:
    st.session_state.lc_messages = []  # actual langgraph message history (human/ai tuples)

# --- Render chat history ---
for msg in st.session_state.messages:
    avatar = "🧑‍🎓" if msg["role"] == "user" else "🎓"
    with st.chat_message(msg["role"], avatar=avatar):
        if msg["role"] == "assistant" and msg.get("query_type"):
            badge_class = f"badge-{msg['query_type']}"
            st.markdown(
                f'<span class="query-badge {badge_class}">{msg["query_type"].upper()}</span>',
                unsafe_allow_html=True
            )
        st.markdown(msg["content"])

# --- Chat input ---
user_query = st.chat_input("Type your question here...")

if user_query:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": user_query})
    with st.chat_message("user", avatar="🧑‍🎓"):
        st.markdown(user_query)

    # Append to LangGraph message history
    st.session_state.lc_messages.append(("human", user_query))

    # Invoke the graph
    with st.chat_message("assistant", avatar="🎓"):
        with st.spinner("Thinking..."):
            result = workflow.invoke({
                "programme": student_programme,
                "messages": st.session_state.lc_messages
            })

            ai_response = result["messages"][-1].content
            query_type = result.get("query_type", "general")

            badge_class = f"badge-{query_type}"
            st.markdown(
                f'<span class="query-badge {badge_class}">{query_type.upper()}</span>',
                unsafe_allow_html=True
            )
            st.markdown(ai_response)

    # Update histories
    st.session_state.lc_messages = result["messages"]
    st.session_state.messages.append({
        "role": "assistant",
        "content": ai_response,
        "query_type": query_type
    })