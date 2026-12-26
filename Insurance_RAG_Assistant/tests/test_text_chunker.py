
from Ingestion.document_loader import load_documents

from Ingestion.text_preprocessor import preprocess_documents

from Ingestion.text_chunker import (
    split_text_into_chunks,
    chunk_documents
)


def test_empty_text():

    chunks = split_text_into_chunks("")

    assert chunks == []


def test_text_splitting():

    text = "A" * 2000

    chunks = split_text_into_chunks(
        text,
        chunk_size=800,
        chunk_overlap=150
    )

    assert len(chunks) > 1

    assert all(len(chunk) <= 800 for chunk in chunks)


def test_invalid_chunk_configuration():

    try:
        split_text_into_chunks(
            "Sample text",
            chunk_size=100,
            chunk_overlap=100
        )

        assert False, "Expected ValueError"

    except ValueError:
        pass


def test_chunk_documents():

    pages = load_documents()

    processed_pages = preprocess_documents(pages)

    chunks = chunk_documents(processed_pages)

    assert len(chunks) > 0

    for chunk in chunks:

        assert "chunk_id" in chunk
        assert "document_id" in chunk
        assert "document_name" in chunk
        assert "page_number" in chunk
        assert "chunk_index" in chunk
        assert "text" in chunk
        assert "character_count" in chunk
        assert "metadata" in chunk

        assert chunk["character_count"] == len(chunk["text"])


def test_chunk_metadata_preservation():

    pages = load_documents()

    processed_pages = preprocess_documents(pages)

    chunks = chunk_documents(processed_pages)

    for chunk in chunks:

        assert chunk["document_id"]
        assert chunk["document_name"]
        assert chunk["page_number"] >= 1

        assert "insurer" in chunk["metadata"]
        assert "policy_type" in chunk["metadata"]


if __name__ == "__main__":

    pages = load_documents()

    processed_pages = preprocess_documents(pages)

    chunks = chunk_documents(processed_pages)

    print("\n========== CHUNKING SUMMARY ==========")

    print("Total pages:", len(processed_pages))
    print("Total chunks:", len(chunks))

    for chunk in chunks[:5]:

        print("\nChunk ID:", chunk["chunk_id"])
        print("Document:", chunk["document_name"])
        print("Page:", chunk["page_number"])
        print("Characters:", chunk["character_count"])
        print("Text preview:")
        print(chunk["text"][:300])
