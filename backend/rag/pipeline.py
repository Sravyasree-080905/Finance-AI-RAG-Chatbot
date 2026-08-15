import os
import pickle
import re

import numpy as np
from sentence_transformers import SentenceTransformer, CrossEncoder
from transformers import pipeline as hf_pipeline
from sklearn.metrics.pairwise import cosine_similarity


# ==============================
# GLOBAL VARIABLES
# ==============================

_embed_model = None
_llm = None
_documents = None
_embeddings = None
_reranker = None


# ==============================
# LOAD MODELS (ONLY ONCE)
# ==============================

def load_models():
    global _embed_model, _llm, _reranker

    if _embed_model is None:
        print("Loading embedding model...")
        _embed_model = SentenceTransformer("all-mpnet-base-v2")

    if _llm is None:
        print("Loading language model...")
        _llm = hf_pipeline(
            "text2text-generation",
            model="google/flan-t5-large",
            max_new_tokens=300,
            do_sample=False,
            temperature=0.0
        )

    if _reranker is None:
        print("Loading reranker model...")
        _reranker = CrossEncoder(
            "cross-encoder/ms-marco-MiniLM-L-6-v2"
        )


# ==============================
# LOAD VECTOR STORE (ONLY ONCE)
# ==============================

def load_vector_store():
    global _documents, _embeddings

    if _documents is not None and _embeddings is not None:
        return

    backend_dir = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
    file_path = os.path.join(backend_dir, "rag", "vector_store.pkl")

    if not os.path.exists(file_path):
        raise Exception("Please upload a PDF first.")

    with open(file_path, "rb") as f:
        data = pickle.load(f)

    _documents = data["documents"]
    _embeddings = np.array(data["embeddings"])

    print("Vector store loaded successfully.")


# ==============================
# RETRIEVAL
# ==============================

def retrieve(query, top_k=3, initial_k=8, max_chars=3000):

    query_embedding = _embed_model.encode([query])
    similarities = cosine_similarity(
        query_embedding,
        _embeddings
    )[0]

    initial_indices = similarities.argsort()[-initial_k:][::-1]
    candidate_docs = [_documents[i] for i in initial_indices]

    # Rerank
    pairs = [[query, doc] for doc in candidate_docs]
    rerank_scores = _reranker.predict(pairs)

    reranked_indices = np.argsort(rerank_scores)[-top_k:][::-1]

    retrieved_docs = []
    retrieved_scores = []
    total_chars = 0

    for idx in reranked_indices:
        doc = candidate_docs[idx]

        if total_chars + len(doc) > max_chars:
            continue

        retrieved_docs.append(doc)
        retrieved_scores.append(float(rerank_scores[idx]))
        total_chars += len(doc)

    return retrieved_docs, retrieved_scores


# ==============================
# QUESTION TYPE DETECTION
# ==============================

def is_table_question(question):
    numeric_keywords = [
        "how much",
        "how many",
        "amount",
        "total",
        "profit",
        "loss",
        "revenue",
        "sales",
        "income",
        "balance",
        "expense",
        "year ended",
        "calculate",
        "percentage",
        "share capital",
        "capital",
        "balance sheet"
    ]

    return any(
        keyword in question.lower()
        for keyword in numeric_keywords
    )


def is_advice_question(question):
    advice_words = [
        "suggest",
        "recommend",
        "should i",
        "where to invest",
        "which stock",
        "best investment"
    ]

    return any(
        word in question.lower()
        for word in advice_words
    )


def is_comparison_question(question):
    comparison_words = [
        "difference",
        "compare",
        "distinguish",
        "vs",
        "versus"
    ]

    return any(
        word in question.lower()
        for word in comparison_words
    )


# ==============================
# EXACT NUMERIC EXTRACTION
# ==============================

def extract_exact_numeric(context_docs, question):

    q_lower = question.lower()

    metric_aliases = {
        "net sales": ["net sales", "sales"],
        "revenue": ["revenue", "net sales", "turnover"],
        "interest": [
            "interest",
            "finance cost",
            "financial cost",
            "interest expense"
        ],
        "profit": ["profit", "pbt", "pat"],
        "tax": ["tax"],
        "dividend": ["dividend"],
        "retained earnings": ["retained earnings"],
        "cost of goods sold": [
            "cost of goods sold",
            "cogs"
        ]
    }

    requested_metric = None

    for key, aliases in metric_aliases.items():
        for alias in aliases:
            if alias in q_lower:
                requested_metric = key
                break

        if requested_metric:
            break

    if not requested_metric:
        return None

    # Detect year such as 20X6
    year_match = re.search(r"20x\d+", q_lower)
    requested_year = year_match.group() if year_match else None

    # Combine context because tables may be split across chunks
    full_text = "\n".join(context_docs)
    lines = [
        line.strip()
        for line in full_text.split("\n")
        if line.strip()
    ]

    year_columns = {}

    # Find header row containing years
    for line in lines:
        years_found = re.findall(
            r"20x\d+",
            line.lower()
        )

        if years_found:
            for idx, year in enumerate(years_found):
                year_columns[year] = idx
            break

    # Find metric row
    for line in lines:
        for alias in metric_aliases[requested_metric]:
            if alias in line.lower():

                numbers = re.findall(
                    r"\d[\d,\.]*",
                    line
                )

                if not numbers:
                    continue

                # If a specific year was requested
                if requested_year and requested_year in year_columns:
                    column_index = year_columns[requested_year]

                    if column_index < len(numbers):
                        return numbers[column_index]

                # Fallback to the last numeric value
                return numbers[-1]

    return None


# ==============================
# REMOVE REPETITION
# ==============================

def remove_repetition(text):
    sentences = text.split(".")
    seen = set()
    cleaned = []

    for sentence in sentences:
        sentence_clean = sentence.strip().lower()

        if sentence_clean and sentence_clean not in seen:
            seen.add(sentence_clean)
            cleaned.append(sentence.strip())

    return ". ".join(cleaned)


# ==============================
# BUILD PROMPT
# ==============================

def build_rag_prompt(context_docs, question):

    context = "\n\n".join(context_docs)

    if is_comparison_question(question):
        return f"""
You are a finance professor.

Using ONLY the context below, explain clearly in a comparison table.

Include:
- Definition
- Formula
- Key differences
- Example

Context:
{context}

Question:
{question}

Answer in table format:
"""

    return f"""
You are a finance professor.

Using ONLY the context below, give a detailed explanation.

Rules:
- Minimum 6 sentences
- Explain concept clearly
- Include formula if applicable
- Include simple example
- No repetition

Context:
{context}

Question:
{question}

Detailed Answer:
"""


# ==============================
# MAIN RAG FUNCTION
# ==============================

def rag_answer(question: str):

    load_models()
    load_vector_store()

    context_docs, scores = retrieve(question)
    max_score = max(scores) if scores else 0

    # STRICT NUMERIC MODE
    if is_table_question(question):
        exact = extract_exact_numeric(
            context_docs,
            question
        )

        if exact:
            return {
                "question": question,
                "answer": exact,
                "mode": "Exact-Numeric"
            }

    # ADVICE MODE
    if is_advice_question(question):

        advice_prompt = f"""
You are a certified financial advisor.

Give 5 practical bullet points for a student investor.
Low risk focused. No repetition.

Question:
{question}

Answer:
"""

        result = _llm(advice_prompt)
        answer = remove_repetition(
            result[0]["generated_text"].strip()
        )

        return {
            "question": question,
            "answer": answer,
            "mode": "LLM-Advice"
        }

    # GENERAL MODE
    if max_score < 0.30:

        general_prompt = f"""
Explain clearly in detail.
Include formula if applicable and simple example.
Minimum 6 sentences.

Question:
{question}

Answer:
"""

        result = _llm(general_prompt)
        answer = remove_repetition(
            result[0]["generated_text"].strip()
        )

        return {
            "question": question,
            "answer": answer,
            "mode": "LLM-General"
        }

    # RAG MODE
    if not context_docs:
        return {
            "question": question,
            "answer": "Answer not found in document",
            "mode": "Not-Found"
        }

    prompt = build_rag_prompt(
        context_docs,
        question
    )

    result = _llm(prompt)

    answer = remove_repetition(
        result[0]["generated_text"].strip()
    )

    confidence = round(max_score, 2)

    return {
        "question": question,
        "answer": answer,
        "confidence_score": confidence,
        "mode": "RAG-PDF"
    }