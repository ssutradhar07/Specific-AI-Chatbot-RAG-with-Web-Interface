import streamlit as st
from engine import engine

st.set_page_config(page_title="Mysoft Heaven AI", layout="centered")
st.title("🤖 Mysoft Heaven (BD) Ltd.")
st.caption("Standard Retrieval-Augmented Generation (RAG) System")

# Automatic Asset Loading
PDF_PATH = "assets/Mysoftheaven-Profile 2026.pdf"

if "initialized" not in st.session_state:
    with st.spinner("Loading Knowledge Base..."):
        context = engine.process_document(PDF_PATH)
        if context:
            st.session_state.initialized = True
            st.sidebar.success("✅ Engine & FAISS Ready")
        else:
            st.sidebar.error("❌ Failed to load assets")

if "messages" not in st.session_state:
    st.session_state.messages = []

# Render chat history
for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

if prompt := st.chat_input("Ask a question about the company..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.chat_message("user").write(prompt)

    with st.chat_message("assistant"):
        # Compile history for context
        history_str = "\n".join([f"{m['role']}: {m['content']}" for m in st.session_state.messages[-3:]])
        
        # Get response from standardized engine
        response = engine.get_completion(prompt, history_str)
        
        st.write(response)
        st.session_state.messages.append({"role": "assistant", "content": response})