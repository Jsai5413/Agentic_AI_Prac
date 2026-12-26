
from pathlib import Path
from Ingestion.document_loader import (
    load_documents,
    extract_pdf_pages,
    POLICY_DIRECTORY
)


def test_pdf_files_exist():

    pdf_files = list(POLICY_DIRECTORY.glob("*.pdf"))

    assert len(pdf_files) > 0, "No PDF files found"


def test_document_extraction():

    pages = load_documents()

    assert len(pages) > 0

    for page in pages:

        assert "document_id" in page
        assert "document_name" in page
        assert "source_path" in page
        assert "page_number" in page
        assert "text" in page
        assert "metadata" in page

        assert page["page_number"] >= 1

        assert isinstance(page["text"], str)


def test_single_pdf_extraction():

    pdf_files = list(POLICY_DIRECTORY.glob("*.pdf"))

    pages = extract_pdf_pages(pdf_files[0])

    assert len(pages) > 0

    assert pages[0]["page_number"] == 1

    assert pages[0]["document_name"] == pdf_files[0].name


if __name__ == "__main__":

    pages = load_documents()

    print("\nTotal extracted pages:", len(pages))

    for page in pages:

        print(
            page["document_name"],
            "| Page:",
            page["page_number"],
            "| Characters:",
            len(page["text"])
        )
