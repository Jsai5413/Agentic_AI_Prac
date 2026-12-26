
from Ingestion.document_loader import load_documents

from Ingestion.text_preprocessor import (
    clean_text,
    preprocess_documents
)


def test_clean_text():

    raw_text = "  HELLO   WORLD  \r\n\r\n  POLICY   CLAUSE  "

    cleaned = clean_text(raw_text)

    assert cleaned == "HELLO WORLD\n\nPOLICY CLAUSE"


def test_empty_text():

    assert clean_text("") == ""


def test_preprocess_documents():

    pages = load_documents()

    processed_pages = preprocess_documents(pages)

    assert len(processed_pages) == len(pages)

    for page in processed_pages:

        assert "text" in page
        assert "character_count" in page
        assert "document_id" in page
        assert "page_number" in page
        assert "metadata" in page

        assert page["character_count"] == len(
            page["text"]
        )


def test_metadata_preservation():

    pages = load_documents()

    processed_pages = preprocess_documents(pages)

    for original, processed in zip(pages, processed_pages):

        assert original["document_id"] == processed["document_id"]

        assert original["page_number"] == processed["page_number"]

        assert original["metadata"] == processed["metadata"]


if __name__ == "__main__":

    pages = load_documents()

    processed_pages = preprocess_documents(pages)

    print("\n========== PREPROCESSING SUMMARY ==========")

    print("Original pages:", len(pages))
    print("Processed pages:", len(processed_pages))

    for page in processed_pages[:3]:

        print("\nDocument:", page["document_name"])
        print("Page:", page["page_number"])
        print("Characters:", page["character_count"])
        print("Preview:")
        print(page["text"][:500])
