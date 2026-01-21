from sentence_transformers import SentenceTransformer
from typing import List
import numpy as np

class EmbeddingService:
    def __init__(self, model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        embeddings = self.model.encode(
            texts,
            show_progress_bar=False,
            convert_to_numpy=True
        )

        embeddings = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)

        print("Embedding norm:", np.linalg.norm(embeddings[0]))

        return embeddings.tolist()
