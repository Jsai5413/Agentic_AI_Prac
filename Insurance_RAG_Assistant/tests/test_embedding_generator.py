
from Ingestion.embedding_generator import EmbeddingGenerator


def test_single_embedding():

    generator = EmbeddingGenerator()

    text = "What documents are required for a motor insurance claim?"

    embedding = generator.generate_single_embedding(text)

    assert isinstance(embedding, list)
    assert len(embedding) == 1536
    assert all(isinstance(value, float) for value in embedding)


def test_multiple_embeddings():

    generator = EmbeddingGenerator()

    texts = [
        "What documents are required for a claim?",
        "How do I report a motor accident?",
        "What is the policy deductible?"
    ]

    embeddings = generator.generate_embeddings(texts)

    assert len(embeddings) == len(texts)

    for embedding in embeddings:

        assert len(embedding) == 1536


if __name__ == "__main__":

    generator = EmbeddingGenerator()

    sample_texts = [
        "What documents are required for a claim?",
        "How do I report a motor accident?"
    ]

    embeddings = generator.generate_embeddings(sample_texts)

    print("\n========== EMBEDDING SUMMARY ==========")

    print("Input texts:", len(sample_texts))
    print("Generated embeddings:", len(embeddings))
    print("Vector dimensions:", len(embeddings[0]))

    print("\nEmbedding generation completed.")
