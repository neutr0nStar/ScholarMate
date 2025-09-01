import hashlib
from fastapi import UploadFile
from marker.converters.pdf import PdfConverter
from marker.models import create_model_dict
from marker.output import text_from_rendered


async def hash_pdf_file(file_content: bytes) -> str:
    """Generate SHA-256 hash from PDF file content (UploadFile)."""
    h = hashlib.sha256()
    h.update(file_content)
    return h.hexdigest()


async def pdf_to_md(file_path: str):
    converter = PdfConverter(
        artifact_dict=create_model_dict(),
    )
    rendered = converter(file_path)
    text, _, images = text_from_rendered(rendered)

    md_file_path = file_path.replace(".pdf", ".md")

    with open(md_file_path, "w", encoding="utf-8") as f:
        f.write(text)
