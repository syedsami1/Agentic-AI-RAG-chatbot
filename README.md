# RAG‑based AI Chatbot

A Retrieval-Augmented Generation (RAG) chatbot that answers questions strictly based on the **Agentic AI eBook** using an entirely open-source, CPU-only stack.  
The system is designed to demonstrate production-style RAG architecture suitable for AI Engineer interview assignments.

---

## Deliverables

- GitHub repository containing:
  - README with setup and usage instructions
  - Working RAG chatbot exposed via API
  - Sample queries
  - Clear architecture explanation

---

## Architecture Overview

1. **Document Ingestion**
   - Download and parse the Agentic AI PDF
   - Extract text from all pages
   - Chunk text with overlap for semantic continuity

2. **Embedding & Vector Storage**
   - Generate embeddings using `sentence-transformers`
   - Store embeddings in a persistent local **ChromaDB** vector store

3. **RAG Orchestration (LangGraph)**
   - Embed user query
   - Retrieve relevant document chunks
   - Generate grounded answers using retrieved context
   - Enforce definition-first responses and fallback behavior

4. **API Layer**
   - FastAPI endpoint for chat interaction
   - Returns answer, retrieved context, and confidence score

---

## Tech Stack

- Python 3.10+
- LangGraph
- ChromaDB (persistent local vector database)
- Sentence-Transformers (`all-MiniLM-L6-v2`)
- HuggingFace open-source LLM
- FastAPI & Uvicorn
- PyPDF

---

## Setup Instructions

### 1. Clone the Repository
```bash
git clone https://github.com/syedsami1/Agentic-AI-RAG-chatbot.git
cd Agentic-AI-RAG-chatbot
````

### 2. Create Virtual Environment

```bash
python -m venv venv
```

**Activate**

* Windows:

```powershell
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Ingest the Knowledge Base

```bash
python -m ingestion.ingest
```

Expected output:

```text
Ingested XXX chunks into ChromaDB
```

---

## Run the Application

```bash
uvicorn app.main:app --reload
```

Open API documentation:

```
http://127.0.0.1:8000/docs
```

---

## API Usage

### Endpoint

```
POST /chat
```

### Request

```json
{
  "question": "What is agentic AI?"
}
```

### Response

```json
{
  "answer": "Agentic AI refers to AI systems capable of autonomous decision-making and action toward defined objectives.",
  "contexts": [
    "Agentic AI refers to systems capable of autonomous decision-making...",
    "Artificial intelligence has transitioned from standalone tools..."
  ],
  "confidence": 0.85
}
```

---

## Sample Queries

* What is agentic AI?
* How does agentic AI differ from traditional AI?
* What are the key characteristics of agentic AI systems?
* What is an agentic AI system?
* How do autonomous agents operate?
* What problems does agentic AI aim to solve?

---

## Grounding & Safety

* Answers are generated strictly from retrieved document context

* If relevant information is missing, the system responds:

  > *I don’t know based on the document.*


