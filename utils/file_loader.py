import fitz
from pathlib import Path


class PDFLoader:
    """
    Responsible for loading PDF files
    and extracting plain text.
    """

    def extract_text(self, pdf_path: str) -> str:
        """Extract text from a PDF file efficiently."""

        path = Path(pdf_path)

        if not path.exists():
            raise FileNotFoundError(
                f"File not found: {pdf_path}"
            )

        text_parts = []

        with fitz.open(pdf_path) as document:
            for page in document:
                page_text = page.get_text()

                if page_text:
                    text_parts.append(page_text)

        return "\n".join(text_parts)