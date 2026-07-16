import sys
import os
from pathlib import Path

from dotenv import load_dotenv

SRC_DIR = Path(__file__).resolve().parent.parent
ASSIGNMENT_DIR = Path(__file__).resolve().parent

sys.path.append(str(SRC_DIR))

load_dotenv(SRC_DIR / ".env")
load_dotenv(SRC_DIR / ".secrets")

import pandas as pd
import chromadb

from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction
from utils.clients import get_client

client = get_client()

df = pd.read_csv(ASSIGNMENT_DIR / "neuroscience_pubmed_200.csv")

# Extract abstracts and titles
documents = df["abstract"].tolist()
titles = df["article"].tolist()

response = client.embeddings.create(
    input=documents,
    model="text-embedding-3-small"
)

embeddings = [item.embedding for item in response.data]

ids = [
    f"paper_{i}"
    for i in range(len(documents))
]

chroma_client = chromadb.PersistentClient(
    path=str(ASSIGNMENT_DIR / "pubmed_chroma_db")
)

collection = chroma_client.get_or_create_collection(
    name="pubmed_papers",

    embedding_function=OpenAIEmbeddingFunction(
        model_name="text-embedding-3-small",
        api_key="any value",
        api_base="https://k7uffyg03f.execute-api.us-east-1.amazonaws.com/prod/openai/v1",
        default_headers={
            "x-api-key": os.getenv("API_GATEWAY_KEY")
        }
    )
)

collection.add(
    embeddings=embeddings,
    documents=documents,
    ids=ids,
    metadatas=[
        {"title": title}
        for title in titles
    ]
)

