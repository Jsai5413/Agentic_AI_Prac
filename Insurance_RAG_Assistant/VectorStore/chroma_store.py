
import os
import chromadb


PROJECT_ROOT = os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))
)

CHROMA_DB_PATH = os.path.join(
    PROJECT_ROOT, "data", "chroma_db"
)

COLLECTION_NAME = "insurance_policy_chunks"


class ChromaVectorStore:

    def __init__(self):

        self.client = chromadb.PersistentClient(
            path=CHROMA_DB_PATH
        )

        self.collection = self.client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"}
        )

    @staticmethod
    def prepare_metadata(chunk):

        metadata = {}

        # Preserve custom document metadata.
        for key, value in chunk.get("metadata", {}).items():

            if isinstance(value, (str, int, float, bool)):
                metadata[key] = value

        # Preserve chunk-level metadata.
        metadata.update({
            "document_id": chunk["document_id"],
            "document_name": chunk["document_name"],
            "source_path": chunk["source_path"],
            "page_number": chunk["page_number"],
            "chunk_index": chunk["chunk_index"],
            "character_count": chunk["character_count"]
        })

        return metadata

    def add_chunks(self, embedded_chunks, batch_size=100):

        total_chunks = len(embedded_chunks)

        if total_chunks == 0:
            print("No chunks available to store.")
            return

        print("\nStoring chunks in ChromaDB...")

        for start in range(0, total_chunks, batch_size):

            end = min(start + batch_size, total_chunks)

            batch = embedded_chunks[start:end]

            ids = [
                chunk["chunk_id"] for chunk in batch
            ]

            documents = [
                chunk["text"] for chunk in batch
            ]

            embeddings = [
                chunk["embedding"] for chunk in batch
            ]

            metadatas = [
                self.prepare_metadata(chunk)
                for chunk in batch
            ]

            self.collection.upsert(
                ids=ids,
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas
            )

            print(
                f"Stored chunks: {end}/{total_chunks}"
            )

        print("\nAll chunks stored successfully.")

    def get_collection_count(self):

        return self.collection.count()
