
from openai import OpenAI
from config import OPENAI_API_KEY

MODEL_NAME = "text-embedding-3-small"


class EmbeddingGenerator:

    def __init__(self):
        self.client = OpenAI(api_key=OPENAI_API_KEY)

    def generate_embeddings(self, texts: list[str]) -> list[list[float]]:
        """
        Generate embeddings for multiple text inputs.
        """

        if not texts:
            return []

        response = self.client.embeddings.create(
            model=MODEL_NAME,
            input=texts
        )

        # Preserve the original input order
        sorted_data = sorted(response.data, key=lambda item: item.index)

        embeddings = [
            item.embedding for item in sorted_data
        ]

        return embeddings

    def generate_single_embedding(self, text: str) -> list[float]:
        """
        Generate an embedding for a single text input.
        """

        embeddings = self.generate_embeddings([text])

        return embeddings[0]


if __name__ == "__main__":

    print("Initializing Embedding Generator...")

    generator = EmbeddingGenerator()

    sample_text = (
        "A car insurance policy provides coverage "
        "for damages to the insured vehicle."
    )

    print("\nGenerating embedding...")

    embedding = generator.generate_single_embedding(sample_text)

    print("\n========== EMBEDDING RESULT ==========")
    print("Model:", MODEL_NAME)
    print("Vector dimensions:", len(embedding))
    print("First 10 values:", embedding[:10])
    print("\nEmbedding generation completed.")
