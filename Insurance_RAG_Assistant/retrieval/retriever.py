
from VectorStore.chroma_store import ChromaVectorStore
from Ingestion.embedding_generator import EmbeddingGenerator


class PolicyRetriever:

    def __init__(self):

        self.vector_store = ChromaVectorStore()
        self.embedding_generator = EmbeddingGenerator()

    def retrieve(
        self,
        question: str,
        top_k: int = 5
    ) -> list:

        if not question or not question.strip():
            raise ValueError("Question cannot be empty.")

        collection = self.vector_store.collection

        total_chunks = collection.count()

        if total_chunks == 0:
            print("No documents available in ChromaDB.")
            return []

        top_k = min(top_k, total_chunks)

        print("\nGenerating question embedding...")

        query_embedding = (
            self.embedding_generator.generate_single_embedding(
                question
            )
        )

        print("Searching ChromaDB...")

        results = collection.query(
            query_embeddings=[query_embedding],
            n_results=top_k,
            include=[
                "documents",
                "metadatas",
                "distances"
            ]
        )

        retrieved_chunks = []

        for i in range(len(results["ids"][0])):

            retrieved_chunks.append({

                "chunk_id": results["ids"][0][i],

                "text": results["documents"][0][i],

                "metadata": results["metadatas"][0][i],

                "distance": results["distances"][0][i]

            })

        return retrieved_chunks


if __name__ == "__main__":

    retriever = PolicyRetriever()

    question = "Does car insurance cover accidental damage?"

    retrieved_chunks = retriever.retrieve(
        question=question,
        top_k=5
    )

    print("\n========== RETRIEVAL RESULTS ==========")

    for index, chunk in enumerate(retrieved_chunks, start=1):

        print(f"\nResult {index}")

        print("Chunk ID:", chunk["chunk_id"])

        print(
            "Document:",
            chunk["metadata"].get("document_name")
        )

        print(
            "Page:",
            chunk["metadata"].get("page_number")
        )

        print("Distance:", chunk["distance"])

        print("Text:")
        print(chunk["text"][:500])

        print("-" * 60)
