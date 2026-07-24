import pandas as pd
import numpy as np

from src.embeddings import get_embedding


def precision_at_k(
    retrieved_files,
    gold_file
):
    """
    Returns 1 if the expected file
    appears in retrieved results.
    """

    return int(
        gold_file in retrieved_files
    )


def cosine_similarity(
    vec1,
    vec2
):
    """
    Calculate cosine similarity
    between two embeddings.
    """

    vec1 = np.array(vec1)

    vec2 = np.array(vec2)

    denominator = (
        np.linalg.norm(vec1)
        *
        np.linalg.norm(vec2)
    )

    if denominator == 0:
        return 0.0

    return float(
        np.dot(vec1, vec2)
        / denominator
    )


def answer_match(
    answer,
    gold_key_phrase,
    threshold=0.65
):
    """
    Evaluate answer quality using
    semantic similarity.
    """

    if (
        not answer
        or
        not gold_key_phrase
    ):
        return (
            0,
            0.0
        )

    answer_embedding = get_embedding(
        answer
    )

    gold_embedding = get_embedding(
        gold_key_phrase
    )

    similarity = cosine_similarity(
        answer_embedding,
        gold_embedding
    )

    answer_hit = int(
        similarity >= threshold
    )

    return (
        answer_hit,
        round(
            similarity,
            4
        )
    )


def evaluate(
    eval_file,
    retriever_fn,
    generator_fn
):
    """
    Evaluate retrieval and answer quality.
    """

    df = pd.read_csv(
        eval_file
    )

    if len(df) == 0:

        return (
            0.0,
            0.0,
            []
        )

    results = []

    total_retrieval_hits = 0

    total_answer_hits = 0

    for _, row in df.iterrows():

        question = row[
            "question"
        ]

        gold_citation = str(
            row[
                "gold_citation"
            ]
        )

        gold_key_phrase = str(
            row[
                "gold_key_phrase"
            ]
        )

        gold_file = (
            gold_citation
            .split(":")[0]
        )

        # ----------------------------------
        # Retrieval
        # ----------------------------------

        retrieved_docs = retriever_fn(
            question
        )

        retrieved_files = [

            doc["filename"]

            for doc
            in retrieved_docs

        ]

        retrieval_hit = precision_at_k(
            retrieved_files,
            gold_file
        )

        total_retrieval_hits += (
            retrieval_hit
        )

        # ----------------------------------
        # Generation
        # ----------------------------------

        generated = generator_fn(
            question,
            retrieved_docs
        )

        answer = generated.get(
            "answer",
            ""
        )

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

        # ----------------------------------
        # Store Result
        # ----------------------------------

        results.append(
            {
                "question":
                question,

                "gold_file":
                gold_file,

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

                "answer_hit":
                answer_hit,

                "semantic_similarity":
                semantic_similarity
            }
        )

    precision = (
        total_retrieval_hits
        / len(df)
    )

    answer_accuracy = (
        total_answer_hits
        / len(df)
    )

    return (
        precision,
        answer_accuracy,
        results
    )


def save_report(
    precision,
    answer_accuracy,
    results,
    output_file=
    "reports/retrieval_report.md"
):
    """
    Save evaluation report.
    """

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
            f"Answer Accuracy: "
            f"{answer_accuracy * 100:.2f}%\n\n"
        )

        f.write(
            "## Detailed Results\n\n"
        )

        for r in results:

            retrieval_status = (
                "✅ PASS"
                if r["retrieval_hit"]
                else "❌ FAIL"
            )

            answer_status = (
                "✅ PASS"
                if r["answer_hit"]
                else "❌ FAIL"
            )

            f.write(
                f"### {r['question']}\n"
            )

            f.write(
                f"- Expected File: "
                f"{r['gold_file']}\n"
            )

            f.write(
                f"- Expected Phrase: "
                f"{r['gold_key_phrase']}\n"
            )

            f.write(
                f"- Retrieved Files: "
                f"{r['retrieved_files']}\n"
            )

            f.write(
                f"- Generated Answer: "
                f"{r['generated_answer']}\n"
            )

            f.write(
                f"- Semantic Similarity: "
                f"{r['semantic_similarity']:.4f}\n"
            )

            f.write(
                f"- Retrieval Result: "
                f"{retrieval_status}\n"
            )

            f.write(
                f"- Answer Result: "
                f"{answer_status}\n\n"
            )

    print(
        f"Report saved to {output_file}"
    )


if __name__ == "__main__":

    def dummy_retriever(
        question
    ):

        return [
            {
                "filename":
                "policy_shipping_returns.pdf"
            }
        ]

    def dummy_generator(
        question,
        docs
    ):

        return {
            "answer":
            "Products can be returned within 7 days."
        }

    (
        precision,
        answer_accuracy,
        results
    ) = evaluate(
        "eval_set.csv",
        dummy_retriever,
        dummy_generator
    )

    print(
        f"Precision@K: "
        f"{precision * 100:.2f}%"
    )

    print(
        f"Answer Accuracy: "
        f"{answer_accuracy * 100:.2f}%"
    )

    save_report(
        precision,
        answer_accuracy,
        results
    )