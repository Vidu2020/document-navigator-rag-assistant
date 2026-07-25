import os
import pandas as pd
import numpy as np

from src.embeddings import get_embedding


# --------------------------------------------------
# Embedding Cache
# --------------------------------------------------

_embedding_cache = {}


def cached_embedding(text):

    if text not in _embedding_cache:
        _embedding_cache[text] = (
            get_embedding(text)
        )

    return _embedding_cache[text]


# --------------------------------------------------
# Retrieval Evaluation
# --------------------------------------------------

def precision_at_k(
    retrieved_files,
    gold_files
):

    return int(
        any(
            file in retrieved_files
            for file in gold_files
        )
    )


# --------------------------------------------------
# Cosine Similarity
# --------------------------------------------------

def cosine_similarity(
    vec1,
    vec2
):

    vec1 = np.array(vec1)
    vec2 = np.array(vec2)

    denominator = (
        np.linalg.norm(vec1)
        * np.linalg.norm(vec2)
    )

    if denominator == 0:
        return 0.0

    return float(
        np.dot(vec1, vec2)
        / denominator
    )


# --------------------------------------------------
# Answer Evaluation
# --------------------------------------------------

def answer_match(
    answer,
    gold_key_phrase,
    threshold=0.50
):
    """
    Semantic answer evaluation.
    Lowered from 0.60 -> 0.50
    to handle valid paraphrases.
    """

    if (
        not answer
        or not gold_key_phrase
    ):
        return (
            0,
            0.0
        )

    refusal_phrases = [
        "I could not find sufficient evidence",
        "I could not find enough information"
    ]

    if any(
        phrase.lower() in answer.lower()
        for phrase in refusal_phrases
    ):
        return (
            0,
            0.0
        )

    answer_embedding = cached_embedding(
        answer
    )

    gold_embedding = cached_embedding(
        gold_key_phrase
    )

    similarity = cosine_similarity(
        answer_embedding,
        gold_embedding
    )

    return (
        int(similarity >= threshold),
        round(similarity, 4)
    )


# --------------------------------------------------
# Main Evaluation
# --------------------------------------------------

def evaluate(
    eval_file,
    retriever_fn,
    generator_fn
):

    df = pd.read_csv(
        eval_file
    )

    if len(df) == 0:

        return (
            0.0,
            0.0,
            0.0,
            []
        )

    results = []

    total_retrieval_hits = 0
    total_citation_hits = 0
    total_answer_hits = 0

    for _, row in df.iterrows():

        question = row["question"]

        gold_citation = str(
            row["gold_citation"]
        )

        gold_key_phrase = str(
            row["gold_key_phrase"]
        )

        gold_files = [
            citation.split(":")[0].strip()
            for citation in gold_citation.split("|")
        ]

        # ------------------------------------------
        # Retrieve
        # ------------------------------------------

        retrieved_docs = retriever_fn(
            question
        )

        retrieved_files = [
            doc["filename"]
            for doc in retrieved_docs
        ]

        retrieval_hit = precision_at_k(
            retrieved_files,
            gold_files
        )

        total_retrieval_hits += (
            retrieval_hit
        )

        # ------------------------------------------
        # Generate
        # ------------------------------------------

        generated = generator_fn(
            question,
            retrieved_docs
        )

        answer = generated.get(
            "answer",
            ""
        )

        citations = generated.get(
            "citations",
            []
        )

        # ------------------------------------------
        # DEBUG OUTPUT
        # ------------------------------------------

        print("\nGENERATED ANSWER:")
        print(answer)

        # ------------------------------------------
        # Citation Accuracy
        # ------------------------------------------

        citation_hit = int(
            any(
                gold_file in citation
                for gold_file in gold_files
                for citation in citations
            )
        )

        total_citation_hits += (
            citation_hit
        )

        # ------------------------------------------
        # Answer Accuracy
        # ------------------------------------------

        (
            answer_hit,
            semantic_similarity
        ) = answer_match(
            answer,
            gold_key_phrase
        )

        total_answer_hits += (
            answer_hit
        )

        # ------------------------------------------
        # Debug
        # ------------------------------------------

        print("\n" + "=" * 60)
        print("QUESTION:", question)
        print("GOLD FILES:", gold_files)
        print("RETRIEVED FILES:", retrieved_files)
        print("CITATIONS:", citations)
        print("RETRIEVAL HIT:", retrieval_hit)
        print("CITATION HIT:", citation_hit)
        print("ANSWER HIT:", answer_hit)
        print("SIMILARITY:", semantic_similarity)

        results.append(
            {
                "question":
                    question,

                "gold_file":
                    ", ".join(
                        gold_files
                    ),

                "gold_key_phrase":
                    gold_key_phrase,

                "retrieved_files":
                    ", ".join(
                        retrieved_files
                    ),

                "generated_answer":
                    answer,

                "retrieval_hit":
                    retrieval_hit,

                "citation_hit":
                    citation_hit,

                "answer_hit":
                    answer_hit,

                "semantic_similarity":
                    semantic_similarity
            }
        )

    # ------------------------------------------
    # Aggregate Metrics
    # ------------------------------------------

    precision = (
        total_retrieval_hits
        / len(df)
    )

    citation_accuracy = (
        total_citation_hits
        / len(df)
    )

    answer_accuracy = (
        total_answer_hits
        / len(df)
    )

    print(
        "\nRETURNING:",
        precision,
        citation_accuracy,
        answer_accuracy,
        len(results)
    )

    return (
        precision,
        citation_accuracy,
        answer_accuracy,
        results
    )


# --------------------------------------------------
# Save Report
# --------------------------------------------------

def save_report(
    precision,
    citation_accuracy,
    answer_accuracy,
    results,
    output_file="reports/retrieval_report.md"
):

    os.makedirs(
        os.path.dirname(
            output_file
        ),
        exist_ok=True
    )

    with open(
        output_file,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(
            "# Retrieval Evaluation Report\n\n"
        )

        f.write(
            f"Precision@K: "
            f"{precision * 100:.2f}%\n\n"
        )

        f.write(
            f"Citation Accuracy: "
            f"{citation_accuracy * 100:.2f}%\n\n"
        )

        f.write(
            f"Answer Accuracy: "
            f"{answer_accuracy * 100:.2f}%\n\n"
        )

    print(
        f"Report saved to {output_file}"
    )