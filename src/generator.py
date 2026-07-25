from src.ollama_client import client


def generate_answer(
    question,
    retrieved_docs
):
    """
    Generate an answer using phi3:latest
    based on retrieved documents.
    """

    # Keep reasonably relevant documents

    filtered_docs = [
        doc
        for doc in retrieved_docs
        if doc.get("score", 0) >= 0.50
    ]

    if filtered_docs:
        retrieved_docs = filtered_docs

    # Keep top 3 documents

    retrieved_docs = sorted(
        retrieved_docs,
        key=lambda x: x.get("score", 0),
        reverse=True
    )[:3]

    if not retrieved_docs:
        return {
            "answer": (
                "I could not find enough information "
                "in the provided documents."
            ),
            "citations": [],
            "confidence": 0
        }

    context = "\n\n".join(
        [
            f"""
DOCUMENT {i}

SOURCE:
{doc['filename']}

CONTENT:
{doc['content']}
"""
            for i, doc in enumerate(
                retrieved_docs,
                start=1
            )
        ]
    )

    prompt = f"""
You are a document question-answering assistant.

Answer ONLY using information explicitly stated in the context.

Rules:

1. Use only facts present in the context.
2. Do not use outside knowledge.
3. Do not invent information.
4. Keep the answer concise.
5. If the answer is not present in the context, respond exactly with:

I could not find enough information in the provided documents.

CONTEXT

{context}

QUESTION

{question}

ANSWER
"""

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
                f"Error generating answer: {str(e)}"
            ),
            "citations": [],
            "confidence": 0
        }

    if (
        "I could not find enough information"
        in answer
    ):
        answer = (
            "I could not find enough information "
            "in the provided documents."
        )

    citations = []

    for doc in retrieved_docs:

        citation = (
            f"[{doc['filename']}:{doc['page']}]"
        )

        if citation not in citations:
            citations.append(citation)

    confidence = max(
        [
            doc.get("score", 0)
            for doc in retrieved_docs
        ],
        default=0
    )

    return {
        "answer": answer,
        "citations": citations,
        "confidence": round(
            confidence * 100,
            2
        )
    }