import faiss
import pickle
import numpy as np


class VectorStore:

    def __init__(self, dim):
        """
        dim = embedding dimension
        Example: 768
        """

        self.index = faiss.IndexFlatIP(dim)

        self.metadata = []

    def add_vectors(
        self,
        vectors,
        metadata
    ):
        """
        Add vectors and their metadata.
        """

        vectors = np.array(
            vectors,
            dtype=np.float32
        )

        faiss.normalize_L2(vectors)

        self.index.add(vectors)

        self.metadata.extend(metadata)

    def search(
        self,
        query_vector,
        k=5
    ):
        """
        Search top-k similar chunks.
        """

        query_vector = np.array(
            [query_vector],
            dtype=np.float32
        )

        faiss.normalize_L2(query_vector)

        scores, indices = self.index.search(
            query_vector,
            k
        )

        results = []

        for score, idx in zip(
            scores[0],
            indices[0]
        ):

            if idx == -1:
                continue

            doc = self.metadata[idx].copy()

            doc["score"] = float(score)

            results.append(doc)

        return results

    def save(
        self,
        index_path="storage/faiss.index",
        metadata_path="storage/metadata.pkl"
    ):
        """
        Save FAISS index and metadata.
        """

        faiss.write_index(
            self.index,
            index_path
        )

        with open(
            metadata_path,
            "wb"
        ) as f:

            pickle.dump(
                self.metadata,
                f
            )

    def load(
        self,
        index_path="storage/faiss.index",
        metadata_path="storage/metadata.pkl"
    ):
        """
        Load FAISS index and metadata.
        """

        self.index = faiss.read_index(
            index_path
        )

        with open(
            metadata_path,
            "rb"
        ) as f:

            self.metadata = pickle.load(f)