
import streamlit as st
from answer_generator import generate_answer


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="AgriAssist AI",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)



# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

/* Main application */
.stApp {
    background: #F5F8F4 !important;
    color: #203A2B !important;
}

/* Main content area */
[data-testid="stAppViewContainer"] {
    background: #F5F8F4 !important;
}

[data-testid="stHeader"] {
    background: #F5F8F4 !important;
}

/* Force readable text everywhere */
.stApp,
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4,
.stMarkdown,
.stMarkdown p,
.stMarkdown h1,
.stMarkdown h2,
.stMarkdown h3,
.stMarkdown li {
    color: #203A2B !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #EAF1E8 !important;
    border-right: 1px solid #D5E2D3;
}

[data-testid="stSidebar"] * {
    color: #254632 !important;
}

/* App title */
.main-title {
    color: #174B32 !important;
    font-size: 36px;
    font-weight: 800;
    letter-spacing: -0.8px;
}

.subtitle {
    color: #647B68 !important;
    font-size: 15px;
    margin-top: 5px;
}

/* Information cards */
.info-card {
    background: #E5F1E5;
    padding: 22px 12px;
    border: 1px solid #D6E7D5;
    border-radius: 16px;
    color: #24543A !important;
    text-align: center;
    min-height: 100px;
}

.info-card b,
.info-card small {
    color: #24543A !important;
}

/* Chat messages */
[data-testid="stChatMessage"] {
    background: #FFFFFF !important;
    border: 1px solid #E0E9DE;
    border-radius: 16px;
    padding: 16px;
    margin-bottom: 12px;
}

[data-testid="stChatMessage"] p,
[data-testid="stChatMessage"] li {
    color: #263D2E !important;
}

/* Chat input container */
[data-testid="stChatInput"] {
    background: #FFFFFF !important;
    border: 1px solid #C9DCC8 !important;
    border-radius: 14px !important;
}

[data-testid="stChatInput"] textarea {
    color: #203A2B !important;
    background: #FFFFFF !important;
    -webkit-text-fill-color: #203A2B !important;
}

[data-testid="stChatInput"] textarea::placeholder {
    color: #7B8C7D !important;
    -webkit-text-fill-color: #7B8C7D !important;
}

/* Regular buttons */
.stButton > button {
    background: #FFFFFF !important;
    color: #24543A !important;
    border: 1px solid #C9DCC8 !important;
    border-radius: 12px !important;
    min-height: 48px;
    font-weight: 600;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: #E5F1E5 !important;
    color: #174B32 !important;
    border-color: #238451 !important;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    background: #FFFFFF !important;
    color: #203A2B !important;
    -webkit-text-fill-color: #203A2B !important;
    border: 1px solid #C9DCC8 !important;
    border-radius: 10px !important;
}

/* Expanders */
[data-testid="stExpander"] {
    background: #FFFFFF !important;
    border: 1px solid #DCE8DA !important;
    border-radius: 12px !important;
}

[data-testid="stExpander"] summary,
[data-testid="stExpander"] summary span {
    color: #24543A !important;
}

/* Toggle labels */
[data-testid="stToggle"] label {
    color: #254632 !important;
}

/* Dividers */
hr {
    border-color: #D6E2D4 !important;
}

/* Spinner and captions */
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #718474 !important;
}

/* Hide unnecessary top decoration */
#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# SESSION STATE
# --------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "last_sources" not in st.session_state:
    st.session_state.last_sources = None


# --------------------------------
# SIDEBAR
# --------------------------------

with st.sidebar:

    st.markdown("## 🌱 AgriAssist AI")

    st.caption("Tamil Nadu Agricultural Schemes Assistant")

    st.divider()

    st.markdown("### ⚙️ Retrieval Settings")

    use_vector = st.toggle(
        "FAISS Vector Search",
        value=True,
        help="Search relevant document chunks."
    )

    use_graph = st.toggle(
        "Neo4j Knowledge Graph",
        value=True,
        help="Search connected schemes and entities."
    )

    st.divider()

    st.markdown("### 🧠 AI Configuration")

    st.markdown("""
    - **LLM:** GPT-4o-mini
    - **Embeddings:** text-embedding-3-small
    - **Vector DB:** FAISS
    - **Graph DB:** Neo4j
    """)

    st.divider()

    st.markdown("### 📚 Knowledge Sources")

    st.markdown("""
    - Tamil Nadu Agriculture Schemes
    - Central Government Schemes
    - Agriculture Department
    """)

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.last_sources = None
        st.rerun()

    st.caption("Built with LangChain + Streamlit")


# --------------------------------
# MAIN HEADER
# --------------------------------

st.markdown(
    '<div class="main-title">🌾 AgriAssist AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Your intelligent assistant for Tamil Nadu agricultural schemes'
    '</div>',
    unsafe_allow_html=True
)

st.write("")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        '<div class="info-card">🔍<br><b>Hybrid Retrieval</b>'
        '<br><small>FAISS + Neo4j</small></div>',
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        '<div class="info-card">🤖<br><b>AI Powered</b>'
        '<br><small>GPT-4o-mini</small></div>',
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        '<div class="info-card">🌱<br><b>Agri Knowledge</b>'
        '<br><small>TN & Central Schemes</small></div>',
        unsafe_allow_html=True
    )

st.divider()


# --------------------------------
# SUGGESTED QUESTIONS
# --------------------------------

if not st.session_state.messages:

    st.markdown("### 👋 Welcome to AgriAssist AI!")

    st.write(
        "Ask me anything about agricultural schemes, "
        "farmer eligibility, subsidies and benefits."
    )

    st.markdown("#### 💡 Try asking")

    suggestions = [
        "What schemes are provided by the Agriculture Farmers Welfare Department?",
        "What are the benefits available for farmers?",
        "Which schemes support paddy cultivation?",
        "What subsidies are available for agricultural equipment?"
    ]

    cols = st.columns(2)

    for i, question in enumerate(suggestions):

        with cols[i % 2]:

            if st.button(
                question,
                key=f"suggestion_{i}",
                use_container_width=True
            ):

                st.session_state.pending_question = question
                st.rerun()


# --------------------------------
# DISPLAY CHAT HISTORY
# --------------------------------

for index, message in enumerate(st.session_state.messages):

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant":

            sources = message.get("sources")

            if sources:

                with st.expander("📚 View Retrieved Sources"):

                    st.markdown("**FAISS Vector Results**")

                    for i, item in enumerate(
                        sources["vector_results"], start=1
                    ):
                        st.markdown(f"**Result {i}**")
                        st.write(item["content"])

                    st.markdown("**Neo4j Graph Results**")

                    for i, item in enumerate(
                        sources["graph_results"], start=1
                    ):
                        st.json(item)


# --------------------------------
# HANDLE USER QUESTION
# --------------------------------

pending_question = st.session_state.pop(
    "pending_question", None
)

user_question = st.chat_input(
    "Ask your agriculture question here..."
)

question = pending_question or user_question


if question:

    if not use_vector and not use_graph:

        st.warning(
            "Please enable at least one retrieval method "
            "from the sidebar."
        )

    else:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Searching agricultural knowledge..."):

                try:

                    result = generate_answer(
                        question,
                        use_vector=use_vector,
                        use_graph=use_graph
                    )

                    answer = result["answer"]

                    st.markdown(answer)

                    sources = {
                        "vector_results": result["vector_results"],
                        "graph_results": result["graph_results"]
                    }

                    with st.expander("📚 View Retrieved Sources"):

                        st.markdown("**FAISS Vector Results**")

                        if sources["vector_results"]:

                            for i, item in enumerate(
                                sources["vector_results"], start=1
                            ):

                                st.markdown(f"**Result {i}**")
                                st.write(item["content"])

                        else:
                            st.info("Vector retrieval was not used.")

                        st.markdown("**Neo4j Graph Results**")

                        if sources["graph_results"]:

                            for i, item in enumerate(
                                sources["graph_results"], start=1
                            ):
                                st.json(item)

                        else:
                            st.info("Graph retrieval was not used.")

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": answer,
                        "sources": sources
                    })

                except Exception as e:

                    st.error(f"Unable to generate answer: {e}")
                    st.info(
                        "Check your API connection and database settings."
                    )
