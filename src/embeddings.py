from src.ollama_client import client


def get_embedding(
    text,
    model="nomic-embed-text"
):
    response = client.embed(
        model=model,
        input=text
    )

    return response["embeddings"][0]


def embed_chunks(chunks):

    embeddings = []

    for chunk in chunks:

        vector = get_embedding(
            chunk["content"]
        )

        embeddings.append(vector)

    return embeddings