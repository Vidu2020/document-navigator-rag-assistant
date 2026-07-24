def chunk_text(
    text,
    chunk_size=100,
    overlap=20
):
    """
    Split text into overlapping chunks.

    Args:
        text (str): Input text
        chunk_size (int): Number of words per chunk
        overlap (int): Number of overlapping words

    Returns:
        List[str]
    """

    if not text:
        return []

    words = text.split()

    chunks = []

    start = 0

    while start < len(words):

        end = start + chunk_size

        chunk = " ".join(
            words[start:end]
        )

        chunks.append(chunk)

        start += (chunk_size - overlap)

    return chunks


def create_chunks(documents):
    """
    Convert PDF documents into chunk records.
    """

    all_chunks = []

    for doc in documents:

        chunks = chunk_text(
            doc["text"]
        )

        for chunk_id, chunk in enumerate(chunks):

            all_chunks.append(
                {
                    "chunk_id": chunk_id,
                    "content": chunk,
                    "filename": doc["filename"],
                    "page": doc["page"]
                }
            )

    return all_chunks


# if __name__ == "__main__":

#     sample_text = """
#     Retrieval Augmented Generation combines
#     retrieval and generation.

#     Chunking improves retrieval quality.

#     Vector databases store embeddings.

#     FAISS is a popular vector database.
#     """

#     chunks = chunk_text(
#         sample_text,
#         chunk_size=10,
#         overlap=2
#     )

#     for i, chunk in enumerate(chunks):

#         print(f"\nChunk {i+1}")

#         print(chunk)