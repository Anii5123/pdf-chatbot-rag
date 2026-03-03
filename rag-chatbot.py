import os
import pdfplumber
import streamlit as st
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings
from groq import Groq

# =========================
# Load API Key
# =========================
load_dotenv()

if "GROQ_API_KEY" in st.secrets:
    GROQ_API_KEY = st.secrets["GROQ_API_KEY"]
else:
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

if not GROQ_API_KEY:
    st.error("GROQ_API_KEY not found in .env file")
    st.stop()

# =========================
# Groq Client
# =========================
client = Groq(api_key=GROQ_API_KEY)

# =========================
# Streamlit UI
# =========================
st.set_page_config(page_title="PDF Chatbot (Groq)", layout="wide")
st.title("📄 PDF Chatbot using Groq (FREE + FAST)")

with st.sidebar:
    st.header("Upload Document")
    file = st.file_uploader("Upload a PDF file", type="pdf")

# =========================
# Process PDF
# =========================
if file is not None:

    with pdfplumber.open(file) as pdf:
        text = ""
        for page in pdf.pages:
            extracted = page.extract_text()
            if extracted:
                text += extracted + "\n"

    if not text.strip():
        st.error("No readable text found in PDF.")
        st.stop()

    # Text splitting
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )
    chunks = text_splitter.split_text(text)

    # Local embeddings (FREE)
    @st.cache_resource
    def create_vector_store(text_chunks):
        embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )
        return FAISS.from_texts(text_chunks, embeddings)

    vector_store = create_vector_store(chunks)
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    # Ask question
    user_question = st.text_input("Ask a question about the document")

    if user_question:

        docs = retriever.invoke(user_question)
        context = "\n\n".join([doc.page_content for doc in docs])

        system_prompt = f"""
You are a helpful assistant answering strictly from the provided context.

Rules:
1. Only use the provided context.
2. If answer not found, say politely that it is not available.
3. Keep answers clear and structured.

Context:
{context}
"""

        try:
            response = client.chat.completions.create(
                model="llama-3.1-8b-instant",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_question}
                ],
                temperature=0.3,
                max_tokens=500
            )

            answer = response.choices[0].message.content

            st.markdown("### 💬 Answer")
            st.write(answer)

        except Exception as e:
            st.error(f"Groq API Error: {e}")