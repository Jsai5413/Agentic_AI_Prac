
import re


# Initial chunking configuration
CHUNK_SIZE = 800
CHUNK_OVERLAP = 150



def split_text_into_chunks(
    text: str,
    chunk_size: int = CHUNK_SIZE,
    chunk_overlap: int = CHUNK_OVERLAP
) -> list:

    if not text or not text.strip():
        return []

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must be >= 0 and smaller than chunk_size"
        )

    chunks = []

    start = 0
    text_length = len(text)

    while start < text_length:

        end = min(start + chunk_size, text_length)

        if end < text_length:

            paragraph_boundary = text.rfind(
                "\n\n", start, end
            )

            sentence_boundary = max(
                text.rfind(". ", start, end),
                text.rfind("? ", start, end),
                text.rfind("! ", start, end)
            )

            # Accept a boundary only if it is sufficiently
            # far from the starting position.

            minimum_boundary = start + (chunk_size // 2)

            if paragraph_boundary >= minimum_boundary:

                end = paragraph_boundary

            elif sentence_boundary >= minimum_boundary:

                end = sentence_boundary + 1

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= text_length:
            break

        # Move forward while retaining the configured overlap.
        start = end - chunk_overlap

    return chunks


def chunk_documents(
    processed_pages: list,
    chunk_size: int = CHUNK_SIZE,
    chunk_overlap: int = CHUNK_OVERLAP
) -> list:
    """
    Generate chunks from preprocessed page records.

    Every chunk retains its original document metadata
    and page number.
    """

    all_chunks = []

    for page in processed_pages:

        page_chunks = split_text_into_chunks(
            text=page.get("text", ""),
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

        for chunk_index, chunk_text in enumerate(page_chunks, start=1):

            chunk_record = {
                "chunk_id": (
                    f"{page['document_id']}"
                    f"_page_{page['page_number']}"
                    f"_chunk_{chunk_index}"
                ),
                "document_id": page["document_id"],
                "document_name": page["document_name"],
                "source_path": page["source_path"],
                "page_number": page["page_number"],
                "chunk_index": chunk_index,
                "text": chunk_text,
                "character_count": len(chunk_text),
                "metadata": page["metadata"].copy()
            }

            all_chunks.append(chunk_record)

    return all_chunks

if __name__ == "__main__":

    from Ingestion.document_loader import load_documents
    from Ingestion.text_preprocessor import preprocess_documents

    print("\nLoading PDF documents...")

    pages = load_documents()

    print("\nPreprocessing documents...")

    processed_pages = preprocess_documents(pages)

    print("\nGenerating chunks...")

    chunks = chunk_documents(processed_pages)

    print("\n========== CHUNKING SUMMARY ==========")

    print("Total pages:", len(processed_pages))
    print("Total chunks:", len(chunks))

    print("\n========== FIRST 5 CHUNKS ==========")

    for chunk in chunks[:5]:

        print("\nChunk ID:", chunk["chunk_id"])
        print("Document:", chunk["document_name"])
        print("Page:", chunk["page_number"])
        print("Characters:", chunk["character_count"])
        print("Text preview:")
        print(chunk["text"][:300])

    print("\nChunking completed.")