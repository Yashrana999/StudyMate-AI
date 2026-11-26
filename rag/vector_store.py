import chromadb
import streamlit as st

from config import CHROMA_DB_PATH, COLLECTION_NAME
from rag.embeddings import EmbeddingModel


@st.cache_resource
def get_chroma_client():
    """Reuse ChromaDB persistent client across Streamlit reruns."""
    return chromadb.PersistentClient(
        path=CHROMA_DB_PATH
    )


class VectorStore:
    """
    Stores and retrieves document embeddings using ChromaDB.
    """

    def __init__(self):
        self.client = get_chroma_client()

        self.embedding_model = EmbeddingModel()

        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME
        )

    def clear_collection(self):
        """
        Delete the existing collection and create a fresh one.
        Useful when uploading a new PDF.
        """
        try:
            self.client.delete_collection(
                name=COLLECTION_NAME
            )
        except Exception:
            pass

        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME
        )

    def add_documents(
        self,
        ids,
        embeddings,
        documents
    ):
        """
        Add document chunks and their embeddings to ChromaDB.
        """
        if not ids or not embeddings or not documents:
            return

        self.collection.add(
            ids=ids,
            embeddings=embeddings,
            documents=documents
        )

    def search(
        self,
        query,
        n_results=8
    ):
        """
        Search for the most relevant document chunks.
        """

        total_documents = self.collection.count()

        if total_documents == 0:
            return {
                "documents": [],
                "ids": [],
                "distances": []
            }

        n_results = min(n_results, total_documents)

        query_embedding = self.embedding_model.encode(
            [query]
        )[0].tolist()

        results = self.collection.query(
            query_embeddings=[query_embedding],
            n_results=n_results
        )

        return {
            "documents": results["documents"][0],
            "ids": results["ids"][0],
            "distances": results["distances"][0]
        }