from docling.document_converter import DocumentConverter
from pathlib import Path
import logging

logger = logging.getLogger(__name__)

converter = DocumentConverter()

def parse_pdf_to_markdown(pdf_path: str) -> str:
    """Parse PDF using Docling - best for your irregular tables"""
    try:
        result = converter.convert(pdf_path)
        return result.document.export_to_markdown()
    except Exception as e:
        logger.error(f"Docling parsing failed: {e}")
        # Fallback to pdfplumber if needed
        return ""