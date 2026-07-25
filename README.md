# Document Navigator: A Transparent RAG Assistant – Sample Data Pack

This pack contains a **synthetic, test-only** set of PDFs plus a small evaluation set.
It is designed for a local PDF question-answering system that shows **why** it answered:
- Retrieval traces (top-k sources + similarity scores)
- Cited answers using a consistent format
- Lightweight evaluation (precision@k + examples)

## Contents
- pdfs/ : 10 synthetic PDFs (1 page each)
- eval_set.csv : 15 questions with gold citations and key phrases
- retrieval_report_template.md : report template
- README_DATA_PACK.md : this file

## Citation Format
Use `[filename:page]` (all PDFs are page 1 in this dataset).

## Suggested Retrieval Evaluation
- Build a vector index over chunked PDF text.
- For each eval question, retrieve top-k chunks and compute precision@k
  by checking whether the gold citation’s file appears in top-k.

## Suggested Answer Evaluation
- Use key-phrase string match for a lightweight score.
- Include manual checks for citation correctness and “weak evidence” behavior.

##########################################################################################################

````markdown
# 📄 Document Navigator - A Transparent RAG Assistant

A production-style Retrieval-Augmented Generation (RAG) application that enables users to ask questions over PDF documents and receive grounded answers with citations, retrieval traces, confidence scores, and evaluation metrics.

Built with **Streamlit**, **FAISS**, **Ollama**, **nomic-embed-text embeddings**, and **Phi-3**.

---

# 🚀 Features

## Document Intelligence

- PDF document ingestion
- Automatic text extraction
- Recursive text chunking
- Embedding generation with Ollama
- Vector indexing with FAISS

## Retrieval-Augmented Generation

- Semantic similarity search
- Top-K document retrieval
- Context-grounded answer generation
- Phi-3 powered responses via Ollama
- Source citations

## Transparency & Explainability

- Retrieval trace visualization
- Similarity score inspection
- Confidence scoring
- Retrieved source previews
- Trace export to JSON

## Evaluation Dashboard

- Precision@K
- Citation Accuracy
- Answer Accuracy
- Semantic similarity scoring
- Failed retrieval analysis
- Failed answer analysis

## Reliability

- Context-only answering
- Hallucination reduction
- Confidence thresholding
- Source verification through citations
- Refusal behavior for insufficient evidence

# 🏗️ System Architecture

```text
                    ┌─────────────────┐
                    │   PDF Files     │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ PDF Extraction  │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Text Chunking   │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Embeddings      │
                    │ nomic-embed-text│
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ FAISS Index     │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ User Question   │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Query Embedding │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Similarity      │
                    │ Search          │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Top-K Results   │
                    └────────┬────────┘
                             │
                             ▼
                    ┌─────────────────┐
                    │ Phi-3 Generator │
                    └────────┬────────┘
                             │
                             ▼
        ┌─────────────────────────────────────┐
        │ Answer + Citations + Confidence     │
        │ + Retrieval Trace + Evaluation      │
        └─────────────────────────────────────┘
````

***

# 📂 Project Structure

```text
Document-Navigator/
│
├── pdfs/
│   ├── policy_shipping_returns.pdf
│   ├── policy_payments_security.pdf
│   ├── guide_rag_basics.pdf
│   └── ...
│
├── reports/
│   ├── retrieval_trace.json
│   ├── trace_YYYYMMDD_HHMMSS.json
│   └── retrieval_report.md
│
├── src/
│   ├── pdf_loader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── ollama_client.py
│   ├── vector_store.py
│   ├── retriever.py
│   ├── generator.py
│   ├── logger.py
│   ├── evaluater.py
│   └── prompts.py
│
├── eval_set.csv
├── streamlit_app.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
└── README.md
```

***

# ⚙️ Technology Stack

## Frontend

* Streamlit

## LLM

* Phi-3
* Ollama

## Embeddings

* Ollama Embeddings
* nomic-embed-text

## Vector Database

* FAISS

## PDF Processing

* PyPDF

## Data Analysis

* Pandas
* NumPy

## Visualization

* Plotly
* Streamlit Charts

## Deployment

* Docker
* Docker Compose
* Docker Hub

***

# 📊 Evaluation Results

Latest benchmark results:

```text
Precision@K       : 100.00%
Citation Accuracy : 93.33%
Answer Accuracy   : 93.33%
```

| Metric            | Score   |
| ----------------- | ------- |
| Precision@K       | 100.00% |
| Citation Accuracy | 93.33%  |
| Answer Accuracy   | 93.33%  |

The evaluation suite contains 15 benchmark questions with expected citations and answer key phrases.

Evaluation is performed using:

- Precision@K
- Citation Accuracy
- Semantic Answer Accuracy

The system consistently retrieves the correct supporting document while maintaining strong citation quality and answer relevance.
***

# 📋 Evaluation Dataset

The project includes a manually curated evaluation dataset:

```text
eval_set.csv
```

Each record contains:

```csv
question,
gold_citation,
gold_key_phrase
```

Example:

```csv
What is hybrid retrieval?,
guide_vector_search.pdf:1,
merges BM25 and vector search
```

Purpose:

- Validate retrieval quality
- Verify citation correctness
- Measure answer quality
- Detect regressions after code changes
- Benchmark overall RAG performance

The evaluation dataset is not used during answering. It is only used to measure system performance.

# 📥 Installation

## Clone Repository

```bash
git clone https://github.com/Vidu2020/document-navigator-rag-assistant.git

cd document-navigator-rag-assistant
```

## Create Virtual Environment

### Windows

```bash
python -m venv .venv

.venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv .venv

source .venv/bin/activate
```

## Install Dependencies

```bash
pip install -r requirements.txt
```

***

# 🦙 Install Ollama

Download:

```text
https://ollama.com/download
```

Start Ollama:

```bash
ollama serve
```

Pull Required Models:

```bash
ollama pull phi3:latest

ollama pull nomic-embed-text:latest
```

Verify:

```bash
ollama list
```

Expected:

```text
phi3:latest
nomic-embed-text:latest
```

***

# ▶️ Running the Application

```bash
streamlit run streamlit_app.py
```

Open:

```text
http://localhost:8501
```

***

# 🐳 Docker Deployment

## Pull from Docker Hub

```bash
docker pull mokividu/document-navigator:v1.1.0
```

***

## Windows PowerShell

```powershell
docker run -p 8501:8501 `
  -e OLLAMA_HOST=http://host.docker.internal:11434 `
  mokividu/document-navigator:v1.1.0
```

***

## Linux/macOS

```bash
docker run -p 8501:8501 \
  -e OLLAMA_HOST=http://host.docker.internal:11434 \
  mokividu/document-navigator:v1.1.0
```

Open:

```text
http://localhost:8501
```

***

## Docker Compose

```bash
docker compose up --build
```

***

# 🚀 Docker Hub

Published Image:

```text
mokividu/document-navigator:v1.1.0
```

Pull:

```bash
docker pull mokividu/document-navigator:v1.1.0
```

***

# 📚 Example Questions

## Shipping & Returns

```text
What is the standard delivery timeline?
```

```text
What is the return window for most products?
```

```text
How long do refunds typically take after quality check?
```

## Payments & Security

```text
Name two accepted payment methods.
```

```text
When is Cash on Delivery available?
```

```text
Give one privacy best practice for payment data.
```

## RAG Concepts

```text
What is hybrid retrieval?
```

```text
Why use chunk overlap?
```

```text
What does Precision@K measure?
```

```text
What is one benefit of citations in a RAG assistant?
```

***

# 🔍 Transparency Features

## Citations

Example:

```text
[policy_shipping_returns.pdf:1]
```

## Retrieval Trace

Example:

```text
Rank      : 1
File      : guide_vector_search.pdf
Page      : 1
Score     : 0.6112
```

## Confidence Scoring

Confidence is derived from the highest retrieval similarity score.

Example:

```text
Top Retrieval Score = 0.6112

Confidence = 61.12%
```

Low-confidence answers are flagged automatically.

# 📝 Retrieval Trace Export

Example output:

```text
reports/
└── trace_20260725_101352.json
```

Example trace:

```json
{
  "query": "What is hybrid retrieval?",
  "retrieval_trace": [
    {
      "rank": 1,
      "filename": "guide_vector_search.pdf",
      "page": 1,
      "score": 0.6112
    }
  ]
}
```

***

# 📊 Evaluation Dashboard

Includes:

* Precision\@K
* Citation Accuracy
* Answer Accuracy
* Semantic Similarity
* Retrieval Failure Analysis
* Citation Failure Analysis
* Answer Failure Analysis

***

# 🛡️ Hallucination Mitigation

### Context Grounding

```text
Answer ONLY using information
found in the provided context.
```

### Mandatory Citations

```text
[source.pdf:page]
```

### Deterministic Generation

```python
temperature = 0
```

### Confidence Threshold

```python
MIN_RETRIEVAL_SCORE = 0.45
```

If retrieved evidence is weak, the assistant refuses to answer.

Example:

Question:

```text
What is the capital of Germany?
```

Top Retrieval Score:

```text
0.3948
```

Response:

```text
I could not find sufficient evidence
in the provided documents.
```

### Retrieval Transparency

Users can inspect exactly which retrieved documents supported each answer.

# 📦 Release

Current Release:

```text
v1.2.0
```

Highlights:

* Phi-3 via Ollama
* Nomic Embeddings
* FAISS Vector Search
* Retrieval Trace Logging
* Confidence Scoring
* Evaluation Dashboard
* Precision@K Evaluation
* Citation Accuracy Evaluation
* Semantic Answer Evaluation
* Hallucination Mitigation Threshold
* Docker Support
* Docker Compose Support
* Docker Hub Publishing

# 🔮 Future Improvements

* Hybrid Retrieval (BM25 + Dense Search)
* Cross-Encoder Re-Ranking
* Conversation Memory
* Multi-turn Chat Support
* Metadata Filtering
* Source Highlighting
* PDF Page Rendering
* DOCX/TXT Support
* RAGAS Integration
* Automated Regression Testing

***

# 🎯 Learning Outcomes

This project demonstrates:

* Retrieval-Augmented Generation (RAG)
* FAISS Vector Search
* Semantic Retrieval
* Local LLM Deployment
* Ollama Integration
* Prompt Engineering
* Grounded Generation
* Hallucination Mitigation
* Explainable AI
* Docker Deployment
* Docker Compose
* Docker Hub Publishing
* RAG Evaluation
* Streamlit Development

***

# 👨‍💻 Author

**Parth**

### Document Navigator - A Transparent RAG Assistant

Built using:

* Python
* Streamlit
* FAISS
* Ollama
* Phi-3
* nomic-embed-text
* Plotly
* Pandas
* Docker

```
```

##########################################################################################################