
import json
import sys
from pathlib import Path

# Import project modules
from src.pdf_extractor import extract_text_from_pdf
from src.text_cleaner import clean_text
from src.text_chunker import create_chunks


# --------------------------------------------------
# 1. PROJECT PATH CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output"

OUTPUT_PATH = OUTPUT_DIR / "chunks.json"

# Automatically find PDF files inside the data folder
PDF_FILES = list(DATA_DIR.glob("*.pdf")) if DATA_DIR.exists() else []


# --------------------------------------------------
# 2. SELECT RESEARCH PAPER
# --------------------------------------------------

def get_pdf_path():

    if not DATA_DIR.exists():
        raise FileNotFoundError(
            f"Data folder not found: {DATA_DIR}\n"
            "Please create a folder named 'data' in your project."
        )

    if not PDF_FILES:
        raise FileNotFoundError(
            f"No PDF file found in: {DATA_DIR}\n"
            "Please place your research paper PDF inside the data folder."
        )

    if len(PDF_FILES) > 1:
        print("\nMultiple PDF files found:")

        for index, file in enumerate(PDF_FILES, start=1):
            print(f"{index}. {file.name}")

        choice = input("\nEnter the number of the PDF to process: ").strip()

        if not choice.isdigit():
            raise ValueError("Please enter a valid number.")

        choice = int(choice)

        if choice < 1 or choice > len(PDF_FILES):
            raise ValueError("Invalid PDF selection.")

        return PDF_FILES[choice - 1]

    return PDF_FILES[0]


# --------------------------------------------------
# 3. MAIN PROCESSING FUNCTION
# --------------------------------------------------

def process_research_paper():

    print("\n======================================")
    print("   AI RESEARCH PAPER ANALYZER")
    print("======================================")

    try:

        # Get PDF path
        pdf_path = get_pdf_path()

        print("\nStarting PDF processing...")
        print(f"Selected PDF: {pdf_path.name}")

        # Create output directory
        OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

        # Extract text from PDF
        print("\n[1/4] Extracting text from PDF...")

        full_text, pages = extract_text_from_pdf(pdf_path)

        if not full_text or not full_text.strip():
            raise ValueError(
                "No text could be extracted from this PDF. "
                "It may be a scanned document requiring OCR."
            )

        print(f"Successfully extracted {len(pages)} pages.")

        # Clean extracted text
        print("\n[2/4] Cleaning extracted text...")

        cleaned_pages = []

        for page in pages:

            cleaned_text = clean_text(page["text"])

            if cleaned_text.strip():
                cleaned_pages.append({
                    "page_number": page["page_number"],
                    "text": cleaned_text
                })

        print(f"Successfully cleaned {len(cleaned_pages)} pages.")

        # Generate chunks
        print("\n[3/4] Creating text chunks...")

        all_chunks = []

        chunk_size = 1000
        overlap = 200

        for page in cleaned_pages:

            page_chunks = create_chunks(
                page["text"],
                chunk_size=chunk_size,
                overlap=overlap
            )

            for chunk_number, chunk in enumerate(page_chunks, start=1):

                all_chunks.append({
                    "chunk_id": len(all_chunks) + 1,
                    "page_number": page["page_number"],
                    "local_chunk_number": chunk_number,
                    "content": chunk
                })

        if not all_chunks:
            raise ValueError("No text chunks were generated.")

        print(f"Successfully generated {len(all_chunks)} chunks.")

        # Save output JSON
        print("\n[4/4] Saving processed data...")

        output_data = {
            "project": "AI Research Paper Analyzer",
            "source_file": pdf_path.name,
            "total_pages": len(pages),
            "total_cleaned_pages": len(cleaned_pages),
            "total_chunks": len(all_chunks),
            "chunk_size": chunk_size,
            "chunk_overlap": overlap,
            "chunks": all_chunks
        }

        with open(OUTPUT_PATH, "w", encoding="utf-8") as file:
            json.dump(
                output_data,
                file,
                indent=4,
                ensure_ascii=False
            )

        # Final success message
        print("\n======================================")
        print("       PROCESSING COMPLETED!")
        print("======================================")

        print(f"PDF File       : {pdf_path.name}")
        print(f"Total Pages    : {len(pages)}")
        print(f"Cleaned Pages  : {len(cleaned_pages)}")
        print(f"Total Chunks   : {len(all_chunks)}")
        print(f"Output File    : {OUTPUT_PATH}")

        print("\nYour research paper is ready for the next stage!")

    except FileNotFoundError as error:
        print("\nFILE ERROR:")
        print(error)
        sys.exit(1)

    except Exception as error:
        print("\nPROCESSING ERROR:")
        print(f"{type(error).__name__}: {error}")
        sys.exit(1)


# --------------------------------------------------
# 4. PROGRAM ENTRY POINT
# --------------------------------------------------

if __name__ == "__main__":
    process_research_paper()
