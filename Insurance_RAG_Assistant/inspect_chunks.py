
from collections import Counter

from Ingestion.document_loader import load_documents
from Ingestion.text_preprocessor import preprocess_documents
from Ingestion.text_chunker import chunk_documents


pages = load_documents()
processed_pages = preprocess_documents(pages)
chunks = chunk_documents(processed_pages)

print("\n========== CHUNK DISTRIBUTION ==========")

distribution = Counter(
    chunk["document_name"] for chunk in chunks
)

for document, count in distribution.items():
    print(f"{document}: {count} chunks")

print("\n========== CHUNK SIZE ANALYSIS ==========")

sizes = [chunk["character_count"] for chunk in chunks]

print("Total chunks:", len(sizes))
print("Minimum characters:", min(sizes))
print("Maximum characters:", max(sizes))
print("Average characters:", round(sum(sizes) / len(sizes), 2))

print("\n========== FIRST 5 CHUNKS ==========")

for chunk in chunks[:5]:
    print("\nChunk ID:", chunk["chunk_id"])
    print("Page:", chunk["page_number"])
    print("Characters:", chunk["character_count"])
    print("Text:", repr(chunk["text"][:200]))
