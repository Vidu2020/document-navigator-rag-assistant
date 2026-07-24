from src.embeddings import get_embedding


def retrieve(
    question,
    vector_store,
    top_k=3
):

    print(
        f"Question: {question}"
    )

    query_embedding = get_embedding(
        question
    )

    print(
        f"Embedding Dimension: {len(query_embedding)}"
    )

    results = vector_store.search(
        query_embedding,
        top_k
    )

    print(
        f"Retrieved {len(results)} documents"
    )

    print("\nQUESTION")
    print(question)

    print("\nTOP RETRIEVALS")

    for i, doc in enumerate(
        results,
        start=1
    ):

        print(
            f"""
Rank      : {i}
File      : {doc['filename']}
Page      : {doc['page']}
Score     : {doc['score']:.4f}
Content   : {doc['content'][:300]}
"""
        )

    return results
