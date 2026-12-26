
from Ingestion.embedding_pipeline import run_embedding_pipeline
from VectorStore.chroma_store import ChromaVectorStore


def run_storage_pipeline():

    print("\n========== STEP 1: GENERATE EMBEDDINGS ==========")

    embedded_chunks = run_embedding_pipeline()

    print("\n========== STEP 2: INITIALIZE CHROMADB ==========")

    vector_store = ChromaVectorStore()

    print("\n========== STEP 3: STORE EMBEDDINGS ==========")

    vector_store.add_chunks(embedded_chunks)

    print("\n========== STORAGE SUMMARY ==========")

    print(
        "Total chunks in ChromaDB:",
        vector_store.get_collection_count()
    )

    print("\nVector storage pipeline completed.")


if __name__ == "__main__":

    run_storage_pipeline()
