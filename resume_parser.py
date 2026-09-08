import io

def extract_text_from_pdf(file_bytes):
    from pypdf import PdfReader
    return '\n'.join(page.extract_text() or '' for page in PdfReader(io.BytesIO(file_bytes)).pages)

def extract_text_from_docx(file_bytes):
    from docx import Document
    return '\n'.join(p.text for p in Document(io.BytesIO(file_bytes)).paragraphs)
