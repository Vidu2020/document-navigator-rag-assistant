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
# 📄 Document Navigator - A Transparent RAG Assistant

A Retrieval-Augmented Generation (RAG) application that enables users to ask questions over a collection of PDF documents and receive grounded answers with citations, retrieval traces, similarity scores, and evaluation metrics.

## 🚀 Features

- PDF document ingestion
- Text chunking and indexing
- Embedding generation
- Vector similarity search
- Retrieval-Augmented Generation (RAG)
- Grounded answers using Phi-3
- Source citations
- Retrieval trace visualization
- Similarity scores
- Confidence scoring
- Evaluation dashboard
- Hallucination reduction using strict context grounding

---

## 🏗️ Architecture

```text
PDF Documents
       │
       ▼
 PDF Processing
       │
       ▼
 Text Chunking
       │
       ▼
 Embedding Generation
       │
       ▼
 Vector Store Index
       │
       ▼
 User Question
       │
       ▼
 Query Embedding
       │
       ▼
 Similarity Search
       │
       ▼
 Top-K Retrieval
       │
       ▼
 Phi-3 Generator
       │
       ▼
 Grounded Answer + Citations
```

---

## 📂 Project Structure

```text
Document-Navigator/
│
├── data/
│   ├── pdfs/
│   └── evaluation/
│
├── src/
│   ├── pdf_loader.py
│   ├── chunker.py
│   ├── embeddings.py
│   ├── vector_store.py
│   ├── retrieval.py
│   ├── generator.py
│   ├── evaluator.py
│   └── utils.py
│
├── streamlit_app.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Technologies Used

### Frontend

- Streamlit

### LLM

- Phi-3 Latest (Ollama)

### Embeddings

- Sentence Transformers

### Vector Search

- FAISS

### PDF Processing

- PyPDF

### Evaluation

- Precision@K
- Citation Accuracy
- Answer Accuracy

---

## 📥 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/document-navigator.git

cd document-navigator
```

### Create Virtual Environment

```bash
python -m venv .venv
```

### Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

Linux/Mac:

```bash
source .venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🦙 Install Ollama

Download Ollama:

https://ollama.com/download

Pull Phi-3 model:

```bash
ollama pull phi3:latest
```

Verify:

```bash
ollama list
```

---

## ▶️ Run Application

```bash
streamlit run streamlit_app.py
```

Application will be available at:

```text
http://localhost:8501
```

---

## 📚 Example Questions

### Shipping Policy

```text
What is the standard delivery timeline?
```

```text
What is the return window for most products?
```

```text
How long do refunds typically take after quality check?
```

### Payment Policy

```text
Name two accepted payment methods.
```

```text
When is Cash on Delivery available?
```

### RAG Concepts

```text
What is hybrid retrieval?
```

```text
Why use chunk overlap?
```

```text
What does Precision@k measure?
```

---

## 🔍 Transparency Features

### Citations

Every answer includes document citations:

```text
[policy_shipping_returns.pdf:1]
```

### Retrieval Trace

Displays:

- Rank
- File Name
- Page Number
- Similarity Score
- Retrieved Content

Example:

```text
Rank: 1

File:
guide_vector_search.pdf

Score:
0.6112
```

### Similarity Scores

Shows confidence of retrieved chunks using cosine similarity.

---

## 🛡️ Hallucination Reduction

This project uses several safeguards:

### Context Grounding

The model is instructed to:

```text
Answer ONLY using information explicitly
stated in the retrieved context.
```

### Top-K Filtering

Low-quality retrievals are removed using score thresholds.

### Deterministic Generation

```python
temperature = 0
```

reduces hallucinations and improves consistency.

### Context-Only Responses

If evidence is insufficient:

```text
I could not find enough information in the provided documents.
```

---

## 📊 Evaluation Metrics

The system includes an evaluation dashboard measuring:

### Precision@K

Measures:

```text
How many retrieved chunks
are relevant.
```

### Citation Accuracy

Measures:

```text
Whether the correct document
was cited.
```

### Answer Accuracy

Measures:

```text
Whether generated answers
match expected answers.
```

---

## 📈 Sample Evaluation Results

```text
Precision@K      : 93.33%

Citation Accuracy: 90.00%

Answer Accuracy  : 85.00%
```

*(Results may vary depending on dataset and model version.)*

---

## 🔧 Future Improvements

- Hybrid Search (BM25 + Vector Search)
- Re-ranking using Cross Encoders
- Multi-document synthesis
- Conversation memory
- Source highlighting
- PDF page previews
- Support for DOCX and TXT files
- Advanced evaluation framework

---

## 🎯 Learning Outcomes

This project demonstrates:

- Retrieval-Augmented Generation (RAG)
- Vector Databases
- Embeddings
- Similarity Search
- Prompt Engineering
- Grounded Generation
- Hallucination Mitigation
- Streamlit Application Development
- Evaluation of LLM Systems

---

## 👨‍💻 Author

Parth

Document Navigator - A Transparent RAG Assistant

Built using:

- Python
- Streamlit
- FAISS
- Ollama
- Phi-3
##########################################################################################################