from pathlib import Path
import pickle
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')


def load_index_and_chunks():
    base_dir = Path(__file__).resolve().parent.parent
    index_path = base_dir / 'database' / 'faiss.index'
    chunks_path = base_dir / 'database' / 'chunks.pkl'

    if not index_path.exists() or not chunks_path.exists():
        raise FileNotFoundError(
            f"Missing index or chunks files. Run embedder.py first.\nExpected: {index_path} and {chunks_path}"
        )

    index = faiss.read_index(str(index_path))
    with open(chunks_path, 'rb') as f:
        chunks = pickle.load(f)

    return index, chunks


def retrieve_chunks(query, top_k=3):
    index, chunks = load_index_and_chunks()
    query_embedding = model.encode([query])
    query_embedding = np.array(query_embedding).astype('float32')

    _, indices = index.search(query_embedding, top_k)
    return [chunks[i] for i in indices[0]]


if __name__ == "__main__":
    query = input("Enter your query: ").strip()
    for i, chunk in enumerate(retrieve_chunks(query), start=1):
        print(f"Best match {i}: {chunk}")
        print("-" * 40)
