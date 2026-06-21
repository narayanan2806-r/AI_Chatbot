# backend/chatbot/retriever.py

import os
import pandas as pd
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer


# ----------------------------
# Paths
# ----------------------------

BASE_DIR = os.path.dirname(os.path.dirname(__file__))


DATASET_PATH = os.path.join(
    BASE_DIR,
    "dataset",
    "knowledge.csv"
)


INDEX_PATH = os.path.join(
    BASE_DIR,
    "vector_store",
    "knowledge.index"
)


# ----------------------------
# Load embedding model
# ----------------------------

model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


# ----------------------------
# Load dataset
# ----------------------------

data = pd.read_csv(
    DATASET_PATH
)

data["intent"] = data["intent"].str.strip().str.lower()
print(data.shape)
print(data.tail())


documents = data["content"].tolist()


# ----------------------------
# Load or create FAISS index
# ----------------------------

if os.path.exists(INDEX_PATH):

    print("Loading existing FAISS index...")

    index = faiss.read_index(
        INDEX_PATH
    )


else:

    print("Creating new FAISS index...")


    embeddings = model.encode(
        documents,
        normalize_embeddings=True
    )


    embeddings = np.array(
        embeddings
    ).astype("float32")


    dimension = embeddings.shape[1]


    index = faiss.IndexFlatIP(
        dimension
    )


    index.add(
        embeddings
    )


    faiss.write_index(
        index,
        INDEX_PATH
    )


    print("FAISS index saved successfully")



# ----------------------------
# Retrieve answer context
# ----------------------------
def retrieve_context(question, intent, top_k=5):

    query_embedding = model.encode(
        [question],
        normalize_embeddings=True
    )

    query_embedding = np.array(query_embedding).astype("float32")

    scores, indices = index.search(query_embedding, top_k)

   

    # DEBUG
    print("\nQUESTION:", question)
    print("INTENT:", intent)
    print("SCORES:", scores[0])

    print("MATCHES:")

    for i in indices[0]:
        print(
            data.iloc[i]["topic"],
            "|",
            data.iloc[i]["intent"]
        )

    best_score = scores[0][0]
    # If similarity too low → return EMPTY (not text)
    if best_score < 0.18:
        return None


    results = []

    for position, i in enumerate(indices[0]):

     row = data.iloc[i]

     print("ROW INTENT:", repr(row["intent"]))
     print("USER INTENT:", repr(intent))

     if row["intent"] == intent:

      results.append(row["content"])
      break


    if len(results) == 0:
       print("NO MATCH FOUND")
       return None


    return "\n\n".join(results)