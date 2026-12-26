
import re
from pathlib import Path

import pymupdf


# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[1]

# Default PDF directory
POLICY_DIRECTORY = PROJECT_ROOT / "documents" / "policies"


def create_document_id(filename: str) -> str:
    """
    Convert a filename into a consistent document ID.
    Example:
    Private-Car-Package-Policy.pdf
    -> private_car_package_policy
    """

    name = Path(filename).stem.lower()
    name = re.sub(r"[^a-z0-9]+", "_", name)

    return name.strip("_")


def get_document_metadata(filename: str) -> dict:
    """
    Identify insurer and policy type using the filename.

    These are initial metadata mappings for our sample PDFs.
    """

    normalized_name = filename.lower()

    if "liability" in normalized_name:
        return {
            "document_type": "policy",
            "insurer": "ICICI Lombard",
            "policy_type": "Third Party Liability"
        }

    if "standalone" in normalized_name or "own-damage" in normalized_name:
        return {
            "document_type": "policy",
            "insurer": "Bajaj General",
            "policy_type": "Standalone Own Damage"
        }

    if "package" in normalized_name:
        return {
            "document_type": "policy",
            "insurer": "Bajaj General",
            "policy_type": "Private Car Package"
        }

    return {
        "document_type": "policy",
        "insurer": "Unknown",
        "policy_type": "Unknown"
    }


def extract_pdf_pages(pdf_path: Path) -> list:
    """
    Extract text from a PDF page by page.

    Each page is returned as a separate dictionary
    with its document information and metadata.
    """

    extracted_pages = []

    if not pdf_path.exists():
        raise FileNotFoundError(f"PDF not found: {pdf_path}")

    metadata = get_document_metadata(pdf_path.name)
    document_id = create_document_id(pdf_path.name)

    try:
        with pymupdf.open(pdf_path) as pdf:

            for page_index, page in enumerate(pdf):

                page_text = page.get_text("text").strip()

                page_record = {
                    "document_id": document_id,
                    "document_name": pdf_path.name,
                    "source_path": str(
                        pdf_path.relative_to(PROJECT_ROOT)
                    ),
                    "page_number": page_index + 1,
                    "text": page_text,
                    "metadata": metadata.copy()
                }

                extracted_pages.append(page_record)

    except Exception as error:
        raise RuntimeError(
            f"Error extracting PDF {pdf_path.name}: {error}"
        ) from error

    return extracted_pages


def load_documents(directory: Path = POLICY_DIRECTORY) -> list:
    """
    Load every PDF from the specified directory.

    Returns a list containing page-level extraction records.
    """

    directory = Path(directory)

    if not directory.exists():
        raise FileNotFoundError(
            f"Document directory does not exist: {directory}"
        )

    pdf_files = sorted(directory.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF files found in: {directory}"
        )

    all_pages = []

    for pdf_path in pdf_files:

        print(f"\nReading: {pdf_path.name}")

        pages = extract_pdf_pages(pdf_path)

        all_pages.extend(pages)

        print(f"Pages extracted: {len(pages)}")

    return all_pages


if __name__ == "__main__":

    pages = load_documents()

    print("\n========== EXTRACTION SUMMARY ==========")

    print(f"Total pages extracted: {len(pages)}")

    document_ids = set(
        page["document_id"] for page in pages
    )

    print(f"Total documents: {len(document_ids)}")

    for document_id in document_ids:

        document_pages = [
            page for page in pages
            if page["document_id"] == document_id
        ]

        print(
            f"{document_id}: {len(document_pages)} pages"
        )

    print("\n========== FIRST PAGE PREVIEW ==========")

    if pages:
        first_page = pages[0]

        print("Document:", first_page["document_name"])
        print("Page:", first_page["page_number"])
        print("Metadata:", first_page["metadata"])
        print("Text preview:")
        print(first_page["text"][:1000])
