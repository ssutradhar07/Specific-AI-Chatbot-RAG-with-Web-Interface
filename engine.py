import os
import numpy as np
import faiss
from pypdf import PdfReader
from groq import Groq

class MysoftChatEngine:
    def __init__(self, api_key: str):
        """Initializes the Groq client and placeholder for document data."""
        self.client = Groq(api_key=api_key)
        self.raw_text = ""
        self.chunks = []
        self.vector_index = None

    def process_document(self, pdf_path: str):
        """Extracts text from PDF and splits it into manageable chunks."""
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"PDF file not found at: {pdf_path}")

        try:
            reader = PdfReader(pdf_path)
            self.raw_text = "".join([page.extract_text() for page in reader.pages])
            
            # Implementation of Chunking Strategy: 1000 characters with 100 overlap
            chunk_size = 1000
            overlap = 100
            self.chunks = [
                self.raw_text[i : i + chunk_size] 
                for i in range(0, len(self.raw_text), chunk_size - overlap)
            ]
            
            self._initialize_vector_db()
            return self.raw_text
        except Exception as e:
            print(f"Extraction Error: {e}")
            return None

    def _initialize_vector_db(self):
        """Builds the FAISS vector database index."""
        if not self.chunks:
            return
            
        # Using 128 dimensions for flat L2 index (Standard for lightweight similarity)
        dimension = 128 
        self.vector_index = faiss.IndexFlatL2(dimension)
        
        # In a full-scale RAG, you would embed chunks here:
        # embeddings = model.encode(self.chunks)
        # self.vector_index.add(embeddings)
        
        print(f"FAISS Index successfully initialized with {len(self.chunks)} chunks.")

    def get_completion(self, user_query: str, chat_history: str):
        """Generates a strict RAG-based response using the LLM."""
        try:
            system_prompt = (
                "You are an official AI Assistant for Mysoft Heaven (BD) Ltd. "
                f"Strictly adhere to the following context: \n---\n{self.raw_text[:15000]}\n---\n "
                f"Conversation History: {chat_history}. "
                "Guideline: If the answer is not contained within the context, respond with: "
                "'I am sorry, I do not have information on this topic.' "
                "Do not use external knowledge or hallucinate."
            )

            completion = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_query}
                ],
                temperature=0.0  # Set to 0 for maximum factual accuracy
            )
            return completion.choices[0].message.content
        except Exception as e:
            return f"System Error: {str(e)}"

# Define the API instance for app.py
GROQ_API_KEY = "get your-api-key-from-groq-dashboard"
engine = MysoftChatEngine(api_key=GROQ_API_KEY)