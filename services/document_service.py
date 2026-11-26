from pathlib import Path
import fitz

from utils.file_loader import PDFLoader
from rag.chunker import TextChunker
from rag.embeddings import EmbeddingModel
from rag.vector_store import VectorStore

from config import (
    UPLOAD_FOLDER,
    CHROMA_DB_PATH
)


class DocumentService:
    """
    Handles the complete document processing pipeline.
    """

    def __init__(self):

        self.loader = PDFLoader()
        self.chunker = TextChunker()
        self.embedding_model = EmbeddingModel()
        self.vector_store = VectorStore()

    def save_file(self, uploaded_file):

        upload_dir = Path(UPLOAD_FOLDER)
        upload_dir.mkdir(
            parents=True,
            exist_ok=True
        )

        file_path = upload_dir / uploaded_file.name

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        return file_path

    def get_page_count(self, file_path):
        with fitz.open(file_path) as pdf:
            return len(pdf)

    def process(self, uploaded_file):

        # Save uploaded file
        file_path = self.save_file(uploaded_file)

        # Page count
        page_count = self.get_page_count(file_path)

        # Extract text
        text = self.loader.extract_text(str(file_path))

        # Split into chunks
        chunks = self.chunker.split_text(text)

        if len(chunks) == 0:
            return {
                "success": False,
                "message": "No text could be extracted from the PDF."
            }

        # Remove previously uploaded documents
        self.vector_store.clear_collection()

        # Process embeddings in batches
        batch_size = 16

        for start in range(0, len(chunks), batch_size):
            end = start + batch_size

            batch_chunks = chunks[start:end]

            # Generate embeddings for current batch
            embeddings = self.embedding_model.encode(batch_chunks)

            # Generate IDs
            batch_ids = [
                f"chunk_{i}"
                for i in range(start, min(end, len(chunks)))
            ]

            # Store current batch
            self.vector_store.add_documents(
                ids=batch_ids,
                embeddings=embeddings.tolist(),
                documents=batch_chunks
            )

            # Release temporary embedding memory
            del embeddings

        return {
            "success": True,
            "file_name": uploaded_file.name,
            "pages": page_count,
            "chunks": len(chunks),
            "database": CHROMA_DB_PATH
        }