import pandas as pd
from openai import OpenAI
import numpy as np
import faiss

client = OpenAI(api_key="YOUR_KEY")

df = pd.read_csv("maintenance_notes_clean.csv")

# Create embeddings
embeddings = []
for text in df['note']:
    emb = client.embeddings.create(
        input=text,
        model="text-embedding-3-large"
    ).data[0].embedding
    embeddings.append(emb)
embeddings = np.array(embeddings).astype('float32')

index = faiss.IndexFlatL2(embeddings.shape[1])
index.add(embeddings)

# Query
query = "Bag filter air leakage solution"
q_emb = client.embeddings.create(
    input=query,
    model="text-embedding-3-large"
).data[0].embedding
q_emb = np.array([q_emb]).astype('float32')

distances, indices = index.search(q_emb, k=5)
for i in indices[0]:
    print(df['note'][i])
