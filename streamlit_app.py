import streamlit as st
import pandas as pd
import plotly.express as px

from datetime import datetime

from src.pdf_loader import load_pdfs
from src.pdf_loader import load_uploaded_pdfs
from src.chunker import create_chunks
from src.embeddings import embed_chunks
from src.vector_store import VectorStore
from src.retriever import retrieve
from src.generator import generate_answer
from src.evaluater import evaluate

from src.logger import (
    log_retrieval_trace,
    save_trace
)


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="Document Navigator",
    page_icon="📄",
    layout="wide",
)

# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("📄 Document Navigator")

st.markdown(
    """
### Transparent RAG Assistant

Features:

- PDF Question Answering
- Citations
- Retrieval Traces
- Similarity Scores
- Confidence Score
- Evaluation Dashboard
"""
)

st.subheader("Upload Documents")

uploaded_files = st.file_uploader(
    "Upload PDF files",
    type=["pdf"],
    accept_multiple_files=True,
)

# --------------------------------------------------
# Build Index Once
# --------------------------------------------------
# --------------------------------------------------
# Build Index
# --------------------------------------------------

@st.cache_resource(show_spinner=False)
def initialize_index(uploaded_files):

    documents = load_uploaded_pdfs(uploaded_files)

    if not documents:
        raise ValueError("No PDF documents found.")

    chunks = create_chunks(documents)

    if not chunks:
        raise ValueError("No chunks were created.")

    embeddings = embed_chunks(chunks)

    if not embeddings:
        raise ValueError("No embeddings generated.")

    dimension = len(embeddings[0])

    store = VectorStore(dimension)

    store.add_vectors(
        embeddings,
        chunks
    )

    return store

# --------------------------------------------------
# Initialize Vector Store
# --------------------------------------------------

store = None

if uploaded_files:

    try:

        with st.spinner(
            "Building vector index..."
        ):

            store = initialize_index(
                uploaded_files
            )

        st.success(
            f"Indexed {len(uploaded_files)} PDF(s)"
        )

    except Exception as e:

        st.error(
            f"Failed to initialize vector store: {e}"
        )

else:

    st.info(
        "Please upload one or more PDF files."
    )

# --------------------------------------------------
# User Question
# --------------------------------------------------

question = st.text_input(
    "Ask a question",
    placeholder="Example: What is the return window?"
)

# --------------------------------------------------
# Search Button
# --------------------------------------------------

if st.button("Get Answer"):

    if store is None:
        st.warning(
            "Please upload PDFs first."
        )

    elif not question.strip():
        st.warning(
            "Please enter a question."
        )

    else:

        retrieved_docs = retrieve(
            question,
            store,
            top_k=3
        )

        result = generate_answer(
            question,
            retrieved_docs
        )

        # ------------------------------------------
        # Answer
        # ------------------------------------------

        st.subheader("Answer")

        col1, col2 = st.columns([4, 1])

        with col1:
            st.success(
                result["answer"]
            )

        with col2:
            st.metric(
                "Confidence",
                f"{result['confidence']}%"
            )

        # ------------------------------------------
        # Citations
        # ------------------------------------------

        st.subheader("Citations")

        if result["citations"]:
            for citation in result["citations"]:
                st.markdown(
                    f"- {citation}"
                )
        else:
            st.info(
                "No citations available."
            )
        # ------------------------------------------
        # Retrieval Trace
        # ------------------------------------------

        trace = log_retrieval_trace(
            question,
            retrieved_docs
        )

        save_trace(
            trace,
            f"reports/trace_{datetime.now():%Y%m%d_%H%M%S}.json"
        )

        st.subheader("Retrieval Trace")

        trace_df = pd.DataFrame(
            trace["retrieval_trace"]
        )

        st.dataframe(
            trace_df,
            use_container_width=True
        )

        # ------------------------------------------
        # Retrieval Scores
        # ------------------------------------------

        if not trace_df.empty:

            st.subheader(
                "Retrieval Scores"
            )

            score_df = trace_df[
                ["filename", "score"]
            ]

            st.bar_chart(
                score_df.set_index(
                    "filename"
                )
            )

        # ------------------------------------------
        # Confidence Warning
        # ------------------------------------------

        if result["confidence"] < 50:

            st.warning(
                """
            Weak evidence detected.

            The answer may be unreliable because
            the retrieved documents do not strongly
            match the question.
            """
            )


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

st.sidebar.header("Evaluation")

st.sidebar.write(
    "Run retrieval evaluation using eval_set.csv"
)

# --------------------------------------------------
# Evaluation
# --------------------------------------------------

if st.sidebar.button("Run Evaluation"):

    try:

        def evaluation_retriever(question):
            return retrieve(
                question,
                store,
                top_k=3
            )

        precision, citation_accuracy, answer_accuracy, results = evaluate(
            "eval_set.csv",
            evaluation_retriever,
            generate_answer
        )

        # ------------------------------------------
        # Metrics
        # ------------------------------------------

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Precision@K",
            f"{precision * 100:.2f}%"
        )

        col2.metric(
            "Citation Accuracy",
            f"{citation_accuracy * 100:.2f}%"
        )

        col3.metric(
            "Answer Accuracy",
            f"{answer_accuracy * 100:.2f}%"
        )

        # ------------------------------------------
        # Results DataFrame
        # ------------------------------------------

        results_df = pd.DataFrame(results)

        if not results_df.empty:

            results_df = results_df.sort_values(
                by="semantic_similarity",
                ascending=False
            )

            results_df[
                "semantic_similarity_pct"
            ] = (
                results_df["semantic_similarity"] * 100
            ).round(2)

        # ------------------------------------------
        # Evaluation Results
        # ------------------------------------------

        st.subheader("Evaluation Results")

        if not results_df.empty:

            st.dataframe(
                results_df[
                    [
                        "question",
                        "gold_file",
                        "semantic_similarity_pct",
                        "retrieval_hit",
                        "citation_hit",
                        "answer_hit"
                    ]
                ],
                use_container_width=True
            )

        # ------------------------------------------
        # Similarity Chart
        # ------------------------------------------

        if (
            not results_df.empty
            and "semantic_similarity" in results_df.columns
        ):

            st.subheader(
                "Semantic Similarity Scores"
            )

            fig = px.bar(
                results_df,
                x="semantic_similarity",
                y="question",
                orientation="h",
                text="semantic_similarity_pct"
            )

            fig.update_traces(
                texttemplate="%{text:.2f}%",
                textposition="outside"
            )

            fig.update_layout(
                height=700,
                xaxis_title="Similarity Score",
                yaxis_title="Question",
                yaxis={
                    "categoryorder":
                    "total ascending"
                }
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

        # ------------------------------------------
        # Failed Retrievals
        # ------------------------------------------

        if (
            not results_df.empty
            and "retrieval_hit" in results_df.columns
        ):

            failed_df = results_df[
                results_df["retrieval_hit"] == 0
            ]

            st.subheader("Failed Retrievals")

            if failed_df.empty:

                st.success(
                    "No retrieval failures detected."
                )

            else:

                st.dataframe(
                    failed_df[
                        [
                            "question",
                            "gold_file",
                            "retrieved_files"
                        ]
                    ],
                    use_container_width=True
                )

        # ------------------------------------------
        # Failed Answers
        # ------------------------------------------

        if (
            not results_df.empty
            and "answer_hit" in results_df.columns
        ):

            failed_answers_df = results_df[
                results_df["answer_hit"] == 0
            ]

            st.subheader("Failed Answers")

            if failed_answers_df.empty:

                st.success(
                    "No answer failures detected."
                )

            else:

                st.dataframe(
                    failed_answers_df[
                        [
                            "question",
                            "gold_key_phrase",
                            "generated_answer",
                            "semantic_similarity_pct"
                        ]
                    ],
                    use_container_width=True
                   )

    except Exception as e:

        st.sidebar.error(
            f"Evaluation failed: {e}"
        )


    