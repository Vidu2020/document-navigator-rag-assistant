from src.ollama_client import client


# --------------------------------------------------
# Configuration
# --------------------------------------------------

MIN_RETRIEVAL_SCORE = 0.45


# --------------------------------------------------
# Generate Answer
# --------------------------------------------------

def generate_answer(
    question,
    retrieved_docs
):
    """
    Generate an answer using Phi-3
    based only on retrieved documents.
    """

    # ------------------------------------------
    # No retrievals
    # ------------------------------------------

    if not retrieved_docs:

        return {
            "answer": (
                "I could not find sufficient "
                "evidence in the provided documents."
            ),
            "citations": [],
            "confidence": 0
        }

    # ------------------------------------------
    # Sort by score first
    # ------------------------------------------

    retrieved_docs = sorted(
        retrieved_docs,
        key=lambda x: x.get(
            "score",
            0
        ),
        reverse=True
    )

    best_score = retrieved_docs[0].get(
        "score",
        0
    )

    # ------------------------------------------
    # Reject weak retrievals
    # ------------------------------------------

    if best_score < MIN_RETRIEVAL_SCORE:

        return {
            "answer": (
                "I could not find sufficient "
                "evidence in the provided documents "
                "to answer this question."
            ),
            "citations": [],
            "confidence": round(
                best_score * 100,
                2
            )
        }

    # ------------------------------------------
    # Keep Top 3
    # ------------------------------------------

    retrieved_docs = retrieved_docs[:3]

    # ------------------------------------------
    # Build Context
    # ------------------------------------------

    context = "\n\n".join(
        [
            f"""
DOCUMENT {i}

SOURCE:
{doc['filename']}

PAGE:
{doc['page']}

CONTENT:
{doc['content']}
"""
            for i, doc in enumerate(
                retrieved_docs,
                start=1
            )
        ]
    )

    # ------------------------------------------
    # Prompt
    # ------------------------------------------

    prompt = f"""
    You are a document question-answering assistant.

    Answer ONLY using information found
    in the provided context.

    Rules:

    1. Use only the supplied context.
    2. Do not use outside knowledge.
    3. Do not guess.
    4. Do not invent facts.
    5. If the answer exists in the context,
    extract it directly and answer.
    6. Prefer copying the relevant phrase
    from the context when possible.
    7. Refuse only when the answer cannot
    be found anywhere in the context.

    Example:

    Context:
    Cash on Delivery may be available
    for eligible pin codes and products.

    Question:
    When is Cash on Delivery available?

    Answer:
    Cash on Delivery may be available
    for eligible pin codes and products.

    If the answer cannot be found,
    reply exactly:

    I could not find sufficient evidence
    in the provided documents.

    CONTEXT

    {context}

    QUESTION

    {question}

    ANSWER
    """

    # ------------------------------------------
    # LLM Call
    # ------------------------------------------

    try:

        response = client.chat(
            model="phi3:latest",
            options={
                "temperature": 0,
                "top_p": 0.1
            },
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        answer = (
            response["message"]["content"]
            .strip()
        )

    except Exception as e:

        return {
            "answer": (
                f"Error generating answer: {e}"
            ),
            "citations": [],
            "confidence": 0
        }

    # ------------------------------------------
    # Normalize refusals
    # ------------------------------------------

    refusal_phrases = [
        "I could not find sufficient evidence",
        "I could not find enough information"
    ]

    if any(
        phrase.lower() in answer.lower()
        for phrase in refusal_phrases
    ):

        return {
            "answer": (
                "I could not find sufficient "
                "evidence in the provided documents."
            ),
            "citations": [],
            "confidence": round(
                best_score * 100,
                2
            )
        }

    # ------------------------------------------
    # Citations
    # ------------------------------------------

    citations = []

    for doc in retrieved_docs:

        citation = (
            f"[{doc['filename']}:{doc['page']}]"
        )

        if citation not in citations:
            citations.append(
                citation
            )

    # ------------------------------------------
    # Confidence
    # ------------------------------------------

    confidence = round(
        best_score * 100,
        2
    )

    return {
        "answer": answer,
        "citations": citations,
        "confidence": confidence
    }