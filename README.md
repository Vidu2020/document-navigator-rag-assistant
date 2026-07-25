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

Built with Streamlit, FAISS, Sentence Transformers, and Phi-3 via Ollama.

---

## 🚀 Features

### Document Intelligence

- PDF document ingestion
- Automatic text extraction
- Recursive text chunking
- Embedding generation
- Vector indexing with FAISS

### Retrieval-Augmented Generation

- Semantic similarity search
- Top-K document retrieval
- Context-grounded answer generation
- Phi-3 powered responses via Ollama
- Source citations

### Transparency & Explainability

- Retrieval trace visualization
- Similarity score inspection
- Confidence scoring
- Retrieved source previews
- Trace export to JSON

### Evaluation Dashboard

- Precision@K
- Citation Accuracy
- Answer Accuracy
- Semantic similarity scoring
- Failed retrieval analysis
- Failed answer analysis

### Reliability

- Context-only answering
- Hallucination reduction
- Confidence warnings
- Source verification through citations

---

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
└── README.md
```

***

# ⚙️ Technology Stack

## Frontend

* Streamlit

## LLM

* Phi-3 Latest
* Ollama

## Embeddings

* Sentence Transformers
* all-MiniLM-L6-v2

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

***

# 📊 Evaluation Results

Latest evaluation on the provided benchmark dataset:

```text
Precision@K       : 93.33%
Citation Accuracy : 93.33%
Answer Accuracy   : 80.00%
```

### Interpretation

| Metric            | Score  |
| ----------------- | ------ |
| Precision\@K      | 93.33% |
| Citation Accuracy | 93.33% |
| Answer Accuracy   | 80.00% |

The system successfully retrieves the correct supporting document for most evaluation questions while maintaining strong citation quality and answer relevance.

***

# 📥 Installation

## Clone Repository

```bash
git clone https://github.com/Vidu2020/document-navigator-rag-assistant.git

cd document-navigator
```

***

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

***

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

Pull Phi-3:

```bash
ollama pull phi3:latest
```

Verify installation:

```bash
ollama list
```

***

# ▶️ Running the Application

Start Streamlit:

```bash
streamlit run streamlit_app.py
```

Open:

```text
http://localhost:8501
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

***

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

***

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

Every generated answer includes source references.

Example:

```text
[policy_shipping_returns.pdf:1]
```

***

## Retrieval Trace

Every query records:

* Retrieved files
* Rank
* Page numbers
* Similarity scores
* Content previews

Example:

```text
Rank      : 1
File      : guide_vector_search.pdf
Page      : 1
Score     : 0.6112
```

***

## Retrieval Scores Visualization

Displays retrieval confidence for every returned document.

Example:

```text
guide_vector_search.pdf      0.6112
guide_evaluation_metrics.pdf 0.5049
guide_rag_basics.pdf         0.4556
```

***

## Confidence Scoring

Generated answers receive confidence estimates based on retrieval quality.

Low-confidence responses trigger warnings:

```text
Weak evidence detected.

The answer may be unreliable because
the retrieved documents do not strongly
match the question.
```

***

# 📝 Retrieval Trace Export

Every search automatically generates a detailed trace file:

```text
reports/
└── trace_20260725_101352.json
```

Example:

```json
{
  "timestamp": "...",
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

The built-in evaluation suite provides:

## Precision\@K

Measures whether the expected supporting document appears in the retrieved results.

***

## Citation Accuracy

Measures whether generated citations include the correct source document.

***

## Answer Accuracy

Uses embedding-based semantic similarity between:

```text
Generated Answer
```

and

```text
Expected Answer
```

to determine correctness.

***

## Failure Analysis

Automatically identifies:

* Retrieval failures
* Citation failures
* Answer failures

for debugging and model improvement.

***

# 🛡️ Hallucination Mitigation

The application uses several safeguards:

## Context Grounding

The model is instructed to answer only from retrieved content.

```text
Answer ONLY using information
found in the provided context.
```

***

## Mandatory Citations

Responses reference supporting sources.

```text
[source.pdf:page]
```

***

## Temperature Control

```python
temperature = 0
```

for deterministic outputs.

***

## Confidence Warnings

Low-confidence generations are flagged automatically.

***

## Retrieval Transparency

Users can inspect exactly which documents influenced the answer.

***

# 🐳 Docker Deployment

## Build

```bash
docker build -t document-navigator .
```

## Run

```bash
docker run -p 8501:8501 document-navigator
```

Open:

```text
http://localhost:8501
```

***

# 🔮 Future Improvements

* Hybrid Retrieval (BM25 + Dense Search)
* Cross-Encoder Re-Ranking
* Conversation Memory
* Multi-turn Chat Support
* Metadata Filtering
* Source Highlighting
* PDF Page Rendering
* DOCX/TXT Support
* Advanced RAG Evaluation
* RAGAS Integration
* Automated Regression Testing

***

# 🎯 Learning Outcomes

This project demonstrates:

* Retrieval-Augmented Generation (RAG)
* Vector Search
* Semantic Retrieval
* Embeddings
* FAISS Indexing
* Prompt Engineering
* Grounded Generation
* Hallucination Mitigation
* Evaluation of LLM Systems
* Explainable AI
* Streamlit Application Development

***

# 👨‍💻 Author

**Parth**

**Document Navigator - A Transparent RAG Assistant**

Built using:

* Python
* Streamlit
* FAISS
* Sentence Transformers
* Ollama
* Phi-3
* Plotly
* Pandas

```
```


##########################################################################################################