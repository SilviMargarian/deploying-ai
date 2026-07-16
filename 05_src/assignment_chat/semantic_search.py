import sys
import os
from pathlib import Path

from dotenv import load_dotenv

SRC_DIR = Path(__file__).resolve().parent.parent
ASSIGNMENT_DIR = Path(__file__).resolve().parent

sys.path.append(str(SRC_DIR))

load_dotenv(SRC_DIR / ".env")
load_dotenv(SRC_DIR / ".secrets")

import chromadb

from chromadb.utils.embedding_functions import OpenAIEmbeddingFunction

chroma_client = chromadb.PersistentClient(
    path=str(ASSIGNMENT_DIR / "pubmed_chroma_db")
)

collection = chroma_client.get_collection(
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

def semantic_search(query, n_results=4):
    """
    Perform a semantic search over the stored PubMed abstracts.

    Parameters:
        query (str): User's search question.
        n_results (int): Number of abstracts to retrieve.

    Returns:
        dict: ChromaDB search results.
    """

    results = collection.query(
        query_texts=[query],
        n_results=n_results
    )

    return results