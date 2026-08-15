````markdown
# 💰 Finance AI RAG Chatbot

> An AI-powered Retrieval-Augmented Generation (RAG) chatbot that answers finance-related questions using uploaded PDF documents, semantic search, document reranking, and Large Language Models.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![React](https://img.shields.io/badge/React-Frontend-blue)
![RAG](https://img.shields.io/badge/RAG-Retrieval--Augmented--Generation-orange)
![LLM](https://img.shields.io/badge/LLM-FLAN--T5-red)
![Sentence Transformers](https://img.shields.io/badge/Embeddings-Sentence--Transformers-purple)

---

## 📌 Project Overview

Finance AI RAG Chatbot is a web-based AI assistant designed to answer finance-related questions using information retrieved from uploaded financial PDF documents.

The system follows a Retrieval-Augmented Generation architecture. Instead of relying only on the language model's internal knowledge, the chatbot retrieves relevant information from the uploaded document, reranks the retrieved content, and provides the relevant context to the language model before generating a response.

The application consists of a **React frontend** and a **FastAPI backend** with an AI-powered RAG pipeline.

---

## ✨ Key Features

- 💬 Finance-related question answering
- 📄 Upload financial PDF documents
- 🔍 Retrieval-Augmented Generation (RAG)
- 🧠 Semantic document retrieval
- 📚 Sentence Transformer embeddings
- ⚡ Cross-Encoder document reranking
- 📊 Financial and numeric information extraction
- 🧮 Specialized handling for finance-related questions
- 🤖 LLM-based answer generation
- 🌐 React-based chat interface
- 🖼️ Image analysis
- 🎤 Audio transcription
- 🛡️ Context-based answer generation to reduce hallucinations

---

## 🛠️ Technology Stack

### Frontend

- React
- JavaScript
- HTML
- CSS
- Vite
- React Icons

### Backend

- Python
- FastAPI
- Uvicorn
- Pydantic

### AI / NLP

- Sentence Transformers
- Hugging Face Transformers
- FLAN-T5 Large
- Cross-Encoder Reranker
- OpenAI Whisper
- BLIP Image Captioning

### Document Processing

- PDFPlumber
- LangChain Recursive Character Text Splitter

### Retrieval

- Sentence embeddings
- Cosine similarity
- Cross-Encoder reranking
- Local pickle-based vector storage

---

## 📂 Project Structure

```text
Finance-AI-RAG-Chatbot
│
├── backend/
│   ├── rag/
│   │   ├── pipeline.py
│   │   └── test_chatbot.py
│   │
│   ├── routers/
│   │   ├── chat.py
│   │   ├── upload.py
│   │   ├── image.py
│   │   └── audio.py
│   │
│   ├── app.py
│   ├── requirements.txt
│   └── README.md
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   ├── index.css
│   │   └── main.jsx
│   │
│   ├── package.json
│   ├── package-lock.json
│   ├── vite.config.js
│   └── README.md
│
├── .gitignore
└── README.md
````

---

## 🏗️ System Architecture

```text
                         User
                          │
                          ▼
                   React Frontend
                          │
                          ▼
                   FastAPI Backend
                          │
             ┌────────────┼────────────┐
             │            │            │
             ▼            ▼            ▼
         PDF Upload     Chat       AI Features
             │            │        ┌────┴─────┐
             ▼            ▼        ▼          ▼
      Text Extraction   Question  Image      Audio
             │          Processing Analysis Transcription
             ▼            │
          Chunking        │
             │            ▼
             ▼       Query Embedding
        Embeddings        │
             │            ▼
             ▼      Cosine Similarity
       Local Vector       │
          Store           ▼
                    Candidate Chunks
                          │
                          ▼
                  Cross-Encoder
                    Reranking
                          │
                          ▼
                  Relevant Context
                          │
                          ▼
                     FLAN-T5
                          │
                          ▼
                   Final Response
                          │
                          ▼
                   React Interface
```

---

## 🔄 RAG Working Flow

1. The user uploads a financial PDF document.
2. The FastAPI backend saves the uploaded PDF.
3. PDFPlumber extracts text from the document.
4. The extracted text is divided into smaller chunks using a Recursive Character Text Splitter.
5. Sentence Transformer generates embeddings for each chunk.
6. The document chunks and embeddings are stored locally using pickle.
7. The user asks a finance-related question.
8. The question is converted into an embedding.
9. Cosine similarity identifies the most relevant document chunks.
10. The retrieved candidates are reranked using a Cross-Encoder.
11. The highest-ranked context is selected.
12. The selected context is included in the prompt sent to FLAN-T5.
13. The generated response is returned to the React frontend.

---

## 🧠 RAG Pipeline

The main RAG pipeline is implemented in:

```text
backend/rag/pipeline.py
```

The pipeline follows:

```text
User Question
      ↓
Question Embedding
      ↓
Cosine Similarity Retrieval
      ↓
Top Candidate Chunks
      ↓
Cross-Encoder Reranking
      ↓
Relevant Context
      ↓
Prompt Construction
      ↓
FLAN-T5
      ↓
Generated Answer
```

The pipeline also contains specialized handling for:

* Numeric financial questions
* Advice-oriented questions
* Comparison questions
* General questions
* Low-relevance queries

---

## 🤖 AI Components

### Sentence Transformer

The project uses:

```text
sentence-transformers/all-mpnet-base-v2
```

to generate semantic embeddings for document chunks and user questions.

### Cross-Encoder Reranker

Retrieved candidate chunks are reranked using:

```text
cross-encoder/ms-marco-MiniLM-L-6-v2
```

This improves the relevance of the context provided to the language model.

### Language Model

The chatbot uses:

```text
google/flan-t5-large
```

through the Hugging Face Transformers library to generate responses.

---

## 📄 PDF Upload and Processing

The `/upload` endpoint handles financial PDF documents.

The processing flow is:

```text
PDF Upload
    ↓
PDFPlumber
    ↓
Text Extraction
    ↓
Recursive Character Text Splitting
    ↓
Sentence Transformer
    ↓
Embeddings
    ↓
Local Vector Store
```

The generated vector store is saved locally as:

```text
backend/rag/vector_store.pkl
```

This generated file is excluded from Git using `.gitignore`.

---

## 💬 Chat API

The chatbot exposes a `/chat` endpoint.

Example request:

```json
{
  "question": "What are the main financial statements?"
}
```

The question is processed through the RAG pipeline and the generated response is returned.

Example response structure:

```json
{
  "question": "What are the main financial statements?",
  "answer": "The main financial statements are...",
  "confidence_score": 0.82,
  "mode": "RAG-PDF"
}
```

---

## 🖼️ Image Analysis

The backend provides an `/analyze-image` endpoint.

Image analysis uses:

```text
Salesforce/blip-image-captioning-base
```

The model generates a textual description of the uploaded image.

Processing flow:

```text
Image Upload
     ↓
BLIP Image Captioning
     ↓
Generated Description
```

---

## 🎤 Audio Transcription

The backend provides a `/transcribe` endpoint for audio transcription.

The project uses:

```text
OpenAI Whisper
```

with the `base` model.

Processing flow:

```text
Audio Upload
     ↓
Whisper
     ↓
Transcribed Text
```

---

## 📊 Example Query

### User

```text
What are the main financial statements?
```

### Processing

```text
User Question
      ↓
Question Embedding
      ↓
Semantic Retrieval
      ↓
Relevant Financial Document Chunks
      ↓
Cross-Encoder Reranking
      ↓
Relevant Context
      ↓
FLAN-T5
      ↓
Generated Answer
```

### Example Response

```text
The main financial statements are the balance sheet,
income statement, cash flow statement, and statement
of changes in equity. These statements provide
information about a company's financial position,
performance, and cash flows.
```

---

## 📸 Application Screenshots

### Home Page

<img width="1690" height="860" alt="Home Page" src="https://github.com/user-attachments/assets/caa05a02-aa0e-4a3a-9e53-22f0c5c8c7dc" />

### Upload Documents

<img width="1612" height="816" alt="Upload Documents" src="https://github.com/user-attachments/assets/e39eab1e-c967-4646-b36a-a3a69400ffd5" />

### Chat Interface

<img width="1643" height="852" alt="Chat Interface" src="https://github.com/user-attachments/assets/a6e85c72-2da5-4c38-aa0f-4477753a1442" />

### Generated Response

<img width="1553" height="1013" alt="Generated Response" src="https://github.com/user-attachments/assets/ac2a04ce-a501-49e6-bfb7-1de860bb4152" />

---

## 🚀 Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Sravyasree-080905/Finance-AI-RAG-Chatbot.git
cd Finance-AI-RAG-Chatbot
```

### 2. Backend Setup

Navigate to the backend:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

The backend will run locally at:

```text
http://127.0.0.1:8000
```

### 3. Frontend Setup

Open another terminal and navigate to the frontend:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the development server:

```bash
npm run dev
```

The frontend will normally run at:

```text
http://localhost:5173
```

---

## 🧪 Testing

The RAG pipeline can be tested using:

```bash
python backend/rag/test_chatbot.py
```

The main pipeline can also be syntax-checked using:

```bash
python -m py_compile backend/rag/pipeline.py
```

---

## 🔐 Git & Generated Files

The repository excludes generated and environment-specific files such as:

```text
__pycache__/
*.pyc
venv/
.env
node_modules/
dist/
uploaded files
vector_store.pkl
```

This keeps the repository lightweight and prevents generated files and local environments from being committed.

---

## 🌱 Future Enhancements

* 📈 Live financial market data integration
* 📊 Financial analytics dashboard
* 📑 Automatic financial report summarization
* 🧮 Advanced financial calculations
* 🔎 Improved table extraction
* 🗣️ Improved voice interaction
* 🌍 Multilingual support
* ☁️ Cloud deployment improvements
* 🔐 User authentication
* 📱 Mobile application
* 🧠 More advanced agentic workflows

---

## 🎯 Applications

* Financial document analysis
* Finance question answering
* Financial report understanding
* Investment education
* Banking knowledge assistance
* Personal finance learning
* AI-powered financial research

---

## 👩‍💻 Author

**Sravyasree Gedela**

B.Tech Computer Science and Engineering

AI & Machine Learning Enthusiast

GitHub:

[https://github.com/Sravyasree-080905](https://github.com/Sravyasree-080905)

---

## ⭐ Repository

GitHub Repository:

[https://github.com/Sravyasree-080905/Finance-AI-RAG-Chatbot](https://github.com/Sravyasree-080905/Finance-AI-RAG-Chatbot)

```
```
