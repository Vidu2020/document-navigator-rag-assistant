import ollama


def generate_answer(
    question,
    retrieved_docs
):
    """
    Generate an answer using the phi3:latest model
    based on the retrieved documents.
    """

    # Filter weak matches

    filtered_docs = [
        doc
        for doc in retrieved_docs
        if doc["score"] >= 0.50
    ]

    if filtered_docs:
        retrieved_docs = filtered_docs

    # Keep only strongest document

    retrieved_docs = sorted(
        retrieved_docs,
        key=lambda x: x["score"],
        reverse=True
    )[:1]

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

    print("\nQUESTION")
    print(question)

    print("\nCONTEXT")
    print(context[:2000])

    prompt = f"""
You are a document question-answering assistant.

Answer ONLY using information explicitly stated in the context.

Rules:

1. Use only facts present in the context.
2. Prefer exact wording from the context.
3. Do not add explanations.
4. Do not add examples.
5. Do not add outside knowledge.
6. Do not infer missing information.
7. If a sentence in the context answers the question, return that sentence exactly.
8. Keep the answer to one sentence whenever possible.
9. If no relevant information exists, output ONLY:

I could not find enough information in the provided documents.

CONTEXT

{context}

QUESTION

{question}

ANSWER
"""

    response = ollama.chat(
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

    answer = response["message"]["content"].strip()

    if "I could not find enough information" in answer:
        answer = (
            "I could not find enough information "
            "in the provided documents."
        )

    print("\nGENERATED ANSWER")
    print(answer)

    citations = []

    for doc in retrieved_docs:

        citation = (
            f"[{doc['filename']}:{doc['page']}]"
        )

        if citation not in citations:
            citations.append(citation)

    return {
        "answer": answer,
        "citations": citations
    }