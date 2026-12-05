import pymupdf
from pathlib import Path


def extract_text_from_pdf(pdf_path):

    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    pages = []
    full_text = ""

    with pymupdf.open(str(pdf_path)) as doc:

        for page_number, page in enumerate(doc, start=1):

            page_text = page.get_text("text")

            pages.append({
                "page_number": page_number,
                "text": page_text
            })

            full_text += page_text + "\n"

    return full_text, pages