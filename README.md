Yes. Copy **everything inside this one block** and paste it directly into your root `README.md`. I’ve kept the four screenshot sections as placeholders so you can add the images afterward.

````markdown
# 💰 Finance AI RAG Chatbot

> An AI-powered Retrieval-Augmented Generation (RAG) chatbot for answering finance-related questions from uploaded financial documents.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![FastAPI](https://img.shields.io/badge/FastAPI-Backend-green)
![React](https://img.shields.io/badge/React-Frontend-blue)
![RAG](https://img.shields.io/badge/RAG-AI-orange)
![LLM](https://img.shields.io/badge/LLM-Powered-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## 📌 Project Overview

**Finance AI RAG Chatbot** is a web-based AI assistant that answers finance-related questions using information retrieved from uploaded PDF documents.

The system follows a Retrieval-Augmented Generation architecture. Financial documents are processed into text chunks, converted into vector embeddings, and stored for semantic retrieval. When a user asks a question, the system retrieves the most relevant information and uses a Large Language Model to generate a context-aware response.

The application consists of a **React frontend** and a **FastAPI backend** with an AI-powered RAG pipeline.

---

## ✨ Key Features

- 💬 AI-powered finance question answering
- 📄 Upload and analyse financial PDF documents
- 🔍 Retrieval-Augmented Generation (RAG)
- 🧠 Semantic search using Sentence Transformers
- ⚡ Document retrieval and reranking
- 📊 Financial and numerical question handling
- 📝 Context-aware answer generation
- 🎤 Audio transcription support
- 🖼️ Image analysis support
- 🌐 React-based chat interface
- 🚀 FastAPI backend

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

### AI / Machine Learning

- Sentence Transformers
- Hugging Face Transformers
- FLAN-T5
- Cross Encoder
- Large Language Models

### Retrieval

- Vector Embeddings
- Cosine Similarity
- Cross Encoder Reranking

### Document Processing

- PyPDF2
- PDFPlumber
- LangChain Recursive Character Text Splitter

### Additional AI Features

- Whisper for Speech-to-Text
- BLIP for Image Captioning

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
│   └── vite.config.js
│
├── README.md
└── .gitignore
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
          ┌───────────┴───────────┐
          │                       │
          ▼                       ▼
     PDF Upload              User Query
          │                       │
          ▼                       ▼
   Text Extraction         Query Embedding
          │                       │
          ▼                       ▼
    Text Chunking          Semantic Retrieval
          │                       │
          ▼                       ▼
     Embeddings             Relevant Chunks
          │                       │
          └───────────┬───────────┘
                      ▼
             Cross Encoder
                Reranking
                      │
                      ▼
              Relevant Context
                      │
                      ▼
                LLM (FLAN-T5)
                      │
                      ▼
              Generated Answer
                      │
                      ▼
               React Chat UI
```

---

## 🔄 Working Flow

1. User uploads a financial PDF document.
2. The backend extracts text from the document.
3. The extracted text is divided into smaller chunks.
4. Sentence Transformers generate embeddings for the chunks.
5. The embeddings are stored for retrieval.
6. The user asks a finance-related question.
7. The question is converted into an embedding.
8. Semantic similarity is used to retrieve relevant chunks.
9. A Cross Encoder reranks the retrieved chunks.
10. The most relevant context is passed to the language model.
11. The language model generates the final response.
12. The answer is displayed in the React chat interface.

---

# 📸 Application Screenshots

## 🏠 Home Page


<img width="759" height="400" alt="image" src="https://github.com/user-attachments/assets/dcf670fe-df12-4cc5-80f8-91ffa71c1ef1" />


---

## 📄 Upload Documents

<img width="786" height="407" alt="image" src="https://github.com/user-attachments/assets/9cd4c39d-eec2-4b51-ae4b-6af4d053fafb" />


---

## 💬 Chat Interface

<img width="822" height="421" alt="image" src="https://github.com/user-attachments/assets/b1315f32-f229-4111-9e2d-c2f6a5955aab" />


---

## 🤖 Generated Response

<img width="818" height="530" alt="image" src="https://github.com/user-attachments/assets/bda02d10-41a2-4b14-a8c4-a7b2a25a872c" />


---

## 🧠 RAG Pipeline

The main RAG implementation is contained in:

```text
backend/rag/pipeline.py
```

The pipeline includes:

* Embedding model loading
* Vector store loading
* Semantic retrieval
* Cross Encoder reranking
* Question type detection
* Numerical information extraction
* Context construction
* LLM-based response generation
* Confidence scoring

---

## 📊 Question Handling

### General Finance Questions

Example:

```text
What is working capital management?
```

The system retrieves relevant context and generates an explanatory answer.

### Comparison Questions

Example:

```text
What is the difference between assets and liabilities?
```

The system identifies comparison-based queries and generates a structured response.

### Numerical Questions

Example:

```text
What was the net sales in 20X6?
```

The pipeline contains dedicated logic for extracting relevant financial values from retrieved context.

### Investment Advice Questions

The system can identify advice-oriented questions and provide general educational guidance.

> This chatbot is intended for educational and informational purposes and does not provide personalized financial advice.

---

## 🖼️ Image Analysis

The backend provides an image analysis endpoint using:

```text
Salesforce/blip-image-captioning-base
```

The model generates a textual description of an uploaded image.

---

## 🎤 Audio Transcription

The backend supports audio transcription using:

```text
OpenAI Whisper
```

Uploaded audio is converted into text for further processing.

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/Sravyasree-080905/Finance-AI-RAG-Chatbot.git
cd Finance-AI-RAG-Chatbot
```

---

## ⚙️ Backend Setup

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

Backend:

```text
http://127.0.0.1:8000
```

---

## 💻 Frontend Setup

Open another terminal:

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

Frontend:

```text
http://localhost:5173
```

---

## 🧪 Testing

The RAG pipeline can be tested using:

```bash
python backend/rag/test_chatbot.py
```

The test file contains sample finance-related questions for evaluating the chatbot.

---

## 🔐 Git and Security

Generated files and sensitive information are excluded from version control using `.gitignore`.

The repository excludes:

* Python cache files
* Virtual environments
* Environment variables
* Uploaded documents
* Generated vector stores
* Node modules
* Frontend build files

---

## 🔮 Future Enhancements

* 📈 Live stock market data integration
* 📊 Financial analytics dashboard
* 📑 Automatic financial report summarization
* 🔎 Improved table extraction
* 🌍 Multi-language support
* 🎤 Voice-based financial assistant
* ☁️ Cloud deployment
* 👤 User authentication
* 📱 Mobile application
* 🧠 More advanced agentic workflows

---

## 🎯 Applications

* Financial Question Answering
* Financial Document Analysis
* Financial Report Understanding
* Banking Support
* Finance Education
* Investment Knowledge Assistance
* AI-powered Financial Research

---

## 👩‍💻 Author

**Sravyasree Gedela**

B.Tech Computer Science and Engineering
MVGR College of Engineering, Vizianagaram

AI/ML & Software Development Enthusiast

GitHub:
[https://github.com/Sravyasree-080905](https://github.com/Sravyasree-080905)

---

## 📜 License

This project is licensed under the MIT License.

```
```
