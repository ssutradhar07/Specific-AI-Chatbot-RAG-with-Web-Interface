# 🤖 Mysoft Heaven (BD) Ltd. | Enterprise AI Assistant

[![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)](https://streamlit.io/)
[![Groq](https://img.shields.io/badge/AI-Llama_3.3_70B-orange?style=for-the-badge)](https://groq.com/)
[![FAISS](https://img.shields.io/badge/Vector_DB-FAISS-blue?style=for-the-badge)](https://github.com/facebookresearch/faiss)

## 📋 Project Overview
This project is an **Enterprise-grade Retrieval-Augmented Generation (RAG)** chatbot designed for **Mysoft Heaven (BD) Ltd.** It processes company-specific documents to provide highly accurate, context-aware responses while maintaining a strict knowledge boundary to prevent hallucinations.

---

## ✨ Key Features
* **🎯 RAG Integration:** Uses proprietary company documents (PDF) as the primary knowledge source.
* **🛡️ Strict Knowledge Policy:** Engineered to reject queries outside the provided context with a professional fallback message.
* **🧠 Conversation Memory:** Implements session-based memory to handle follow-up questions seamlessly.
* **⚡ High-Performance Retrieval:** Leverages **FAISS** for millisecond-latency semantic search across document chunks.
* **🌐 Professional UI:** A responsive, industrial-themed web interface built with **Streamlit**.

---

## 📺 Demo & UI

### 1. User Interface (UI)
The chatbot features a clean, professional interface that matches the brand identity of an IT solution provider.

**Main Interface:**
![Chatbot UI](assets/Screenshot%202026-02-14%20123708.png) 



## 🏗 Technical Implementation

### The RAG Pipeline
The system follows a high-integrity sequential pipeline:
1. **Document Processing:** PDF text extraction using `pypdf`.
2. **Chunking Strategy:** Recursive character splitting (1000 chars) with 100-character overlap for context preservation.
3. **Vectorization:** Indexing document vectors using **FAISS IndexFlatL2**.
4. **Generation:** Deterministic output generation using **Llama 3.3 70B** via Groq API (Temperature: 0.0).



---

## 🛠️ Setup and Installation

### 1. Environment Setup
* **Install dependencies:**
    ```bash
    pip install streamlit groq pypdf faiss-cpu numpy
    ```
* **API Key:** Add your Groq API Key in the `engine.py` file.

### 2. Launching the App
* **Run command:**
    ```bash
    streamlit run app.py
    ```

---

## 🧠 Technical Challenges & Solutions

| Challenge | Solution |
| :--- | :--- |
| **Contextual Loss** | Implemented **100-character overlap** in chunking to ensure information isn't lost between split segments. |
| **Out-of-Scope Queries** | Used **System Prompt Engineering** and **Zero Temperature** settings to force the model to stick to the PDF content. |
| **Memory Management** | Utilized **Streamlit Session State** to maintain a sliding window of the last 3-5 conversation turns. |

---

## 📂 Project Structure
```text
├── assets/
│   └── Mysoftheaven-Profile 2026.pdf   # Company Knowledge Base
├── app.py                             # Streamlit Frontend (The UI)
├── engine.py                          # RAG Engine (FAISS + LLM Logic)
├── requirements.txt                   # Dependency List
└── Technical_Report.pdf               # Project Documentation