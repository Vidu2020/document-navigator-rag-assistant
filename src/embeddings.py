import ollama


def get_embedding(text):
    """
    Generate embedding for a single text.
    """

    response = ollama.embed(
        model="nomic-embed-text",
        input=text
    )

    return response["embeddings"][0]


def embed_chunks(chunks):
    """
    Generate embeddings for all chunks.
    """

    embeddings = []

    for chunk in chunks:

        vector = get_embedding(
            chunk["content"]
        )

        embeddings.append(vector)

    return embeddings



# if __name__ == "__main__":

#     sample_text = """
#     Returns are accepted
#     within 7 days.
#     """

#     embedding = get_embedding(
#         sample_text
#     )

#     print(
#         f"Embedding length: {len(embedding)}"
#     )

#     print(
#         embedding[:5]
#     )