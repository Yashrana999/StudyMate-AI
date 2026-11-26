import streamlit as st
import torch
from sentence_transformers import SentenceTransformer


@st.cache_resource
def load_embedding_model():

    # Reduce CPU thread overhead
    torch.set_num_threads(1)

    model = SentenceTransformer(
        "sentence-transformers/all-MiniLM-L6-v2"
    )

    return model


class EmbeddingModel:

    """
    Generates vector embeddings
    for text chunks.
    """

    def __init__(self):

        # Reuse the same model across Streamlit reruns
        self.model = load_embedding_model()

    def encode(self, texts):

        return self.model.encode(
            texts,
            batch_size=8,
            show_progress_bar=False,
            convert_to_numpy=True
        )