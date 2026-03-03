# 📄 PDF Chatbot (RAG) using Groq + LLaMA 3.1

A Retrieval-Augmented Generation (RAG) based PDF chatbot that allows users to upload a document and ask contextual questions about its content.

## 🚀 Tech Stack

- **LLM Inference:** Groq (LLaMA 3.1)
- **Vector Database:** FAISS
- **Embeddings:** HuggingFace Sentence Transformers
- **Frontend:** Streamlit
- **Orchestration:** LangChain

---

## 📌 Overview

This project implements a RAG (Retrieval-Augmented Generation) architecture:

1. **PDF Upload:** User uploads a document.
2. **Text Extraction:** Content is extracted using `pdfplumber`.
3. **Chunking:** Text is split into manageable pieces for better context retrieval.
4. **Vectorization:** Chunks are converted into embeddings using `all-MiniLM-L6-v2`.
5. **Storage:** Embeddings are stored in a FAISS vector store.
6. **Querying:** When a question is asked, relevant chunks are retrieved and sent to Groq LLaMA to generate a precise answer based strictly on the document.

---

## 🏗 Architecture Flow

`PDF Upload` ➔ `Text Extraction` ➔ `Text Chunking` ➔ `Embeddings` ➔ `FAISS Store` ➔ `Retriever` ➔ `Groq LLaMA 3.1` ➔ `Generated Answer`

---

## 🛠 Local Setup

### 1. Clone the Repository
```bash
git clone [https://github.com/YOUR_USERNAME/pdf-chatbot-rag.git](https://github.com/YOUR_USERNAME/pdf-chatbot-rag.git)
cd pdf-chatbot-rag

```

### 2. Create Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate

```

**Mac/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate

```

### 3. Install Dependencies

```bash
pip install -r requirements.txt

```

### 4. Environment Configuration

Create a `.env` file in the root directory and add your API key:

```env
GROQ_API_KEY=your_groq_api_key_here

```

> ⚠️ **Note:** Remember to add `.env` to your `.gitignore` to keep your keys private.

---

## ▶️ Running the Application

Launch the Streamlit interface locally:

```bash
streamlit run rag-chatbot.py

```

Access the app at: `http://localhost:8501`

---

## ☁️ Deployment (Streamlit Cloud)

1. Push your code to a GitHub repository.
2. Connect your repo to [Streamlit Cloud](https://share.streamlit.io).
3. In **App Settings** → **Secrets**, add your key:
```toml
GROQ_API_KEY = "your_groq_api_key_here"

```


4. Deploy and enjoy!

---

## 📦 Main Dependencies

* `streamlit`
* `pdfplumber`
* `langchain`
* `faiss-cpu`
* `sentence-transformers`
* `groq`
* `python-dotenv`

---

## 👨‍💻 Author

**Anii**
*AI Engineer in Progress* 🚀

## 📄 License

This project is for educational and portfolio purposes.

