from pathlib import Path
import sys
import pickle
import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

service_dir = Path(__file__).resolve().parent
if str(service_dir) not in sys.path:
    sys.path.insert(0, str(service_dir))

from pdf_reader import chunks

model = SentenceTransformer('all-MiniLM-L6-v2')
embeddings = model.encode(chunks)
embeddings = np.array(embeddings).astype('float32')

index = faiss.IndexFlatIP(embeddings.shape[1])
index.add(embeddings)

output_dir = service_dir.parent / 'database'
output_dir.mkdir(exist_ok=True)

faiss.write_index(index, str(output_dir / 'faiss.index'))
with open(output_dir / 'chunks.pkl', 'wb') as f:
    pickle.dump(chunks, f)
