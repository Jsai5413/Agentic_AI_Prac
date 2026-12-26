
from Ingestion.document_loader import load_documents
from Ingestion.text_preprocessor import preprocess_documents
from Ingestion.text_chunker import chunk_documents
from Ingestion.embedding_generator import EmbeddingGenerator


BATCH_SIZE = 50


def generate_chunk_embeddings(chunks, batch_size=BATCH_SIZE):

    if not chunks:
        return []

    generator = EmbeddingGenerator()

    embedded_chunks = []

    total_chunks = len(chunks)

    print("\nTotal chunks to embed:", total_chunks)
    print("Batch size:", batch_size)

    for start in range(0, total_chunks, batch_size):

        end = min(start + batch_size, total_chunks)

        batch = chunks[start:end]

        texts = [
            chunk["text"] for chunk in batch
        ]

        print(
            f"\nGenerating embeddings for chunks "
            f"{start + 1} to {end}..."
        )

        embeddings = generator.generate_embeddings(texts)

        for chunk, embedding in zip(batch, embeddings):

            embedded_chunk = chunk.copy()

            embedded_chunk["embedding"] = embedding

            embedded_chunks.append(embedded_chunk)

        print(f"Completed batch: {end}/{total_chunks}")

    return embedded_chunks


def run_embedding_pipeline():

    print("\n========== STEP 1: PDF EXTRACTION ==========")

    pages = load_documents()

    print("Total pages extracted:", len(pages))

    print("\n========== STEP 2: TEXT PREPROCESSING ==========")

    processed_pages = preprocess_documents(pages)

    print("Total pages preprocessed:", len(processed_pages))

    print("\n========== STEP 3: TEXT CHUNKING ==========")

    chunks = chunk_documents(processed_pages)

    print("Total chunks generated:", len(chunks))

    print("\n========== STEP 4: EMBEDDING GENERATION ==========")

    embedded_chunks = generate_chunk_embeddings(chunks)

    print("\n========== PIPELINE SUMMARY ==========")

    print("Total documents:", len(set(
        chunk["document_id"] for chunk in embedded_chunks
    )))

    print("Total chunks:", len(embedded_chunks))

    if embedded_chunks:
        print(
            "Embedding dimensions:",
            len(embedded_chunks[0]["embedding"])
        )

        print(
            "First chunk ID:",
            embedded_chunks[0]["chunk_id"]
        )

    print("\nEmbedding pipeline completed successfully.")

    return embedded_chunks


if __name__ == "__main__":

    embedded_chunks = run_embedding_pipeline()
