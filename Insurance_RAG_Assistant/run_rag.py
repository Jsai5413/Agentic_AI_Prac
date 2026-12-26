
from retrieval.retriever import PolicyRetriever
from generation.context_builder import build_context
from generation.response_generator import ResponseGenerator


def run_rag():

    print("\n========== INSURANCE RAG ASSISTANT ==========")

    question = input("\nAsk your insurance question: ")

    # STEP 1: Retrieve relevant policy chunks
    print("\n1. Retrieving relevant policy information...")

    retriever = PolicyRetriever()

    retrieved_chunks = retriever.retrieve(
        question=question,
        top_k=5
    )

    if not retrieved_chunks:
        print("\nNo relevant policy information found.")
        return

    # STEP 2: Build LLM context
    print("\n2. Preparing context...")

    context, sources = build_context(retrieved_chunks)

    # STEP 3: Generate LLM response
    print("\n3. Generating answer using OpenAI...")

    generator = ResponseGenerator()

    answer = generator.generate_response(
        question=question,
        context=context
    )

    # STEP 4: Display final response
    print("\n========== FINAL ANSWER ==========")

    print(answer)

    # STEP 5: Display source references
    print("\n========== SOURCE REFERENCES ==========")

    for source_id, source in sources.items():

        print(f"\n[{source_id}]")

        print(
            "Document:",
            source["document_name"]
        )

        print(
            "Page:",
            source["page_number"]
        )

    print("\nRAG execution completed.")


if __name__ == "__main__":

    run_rag()
