from backend.embeddings import embed_texts

texts = [
    "This case concerns money laundering and proceeds of crime.",
    "This case concerns a dishonoured cheque under Section 138.",
    "The accused challenged the attachment of property under PMLA."
]

vectors = embed_texts(texts)

print("\nEmbedding Test Results")
print("-" * 30)

print("Number of texts:", len(texts))
print("Vector dimensions:", vectors.shape)

print("\nFirst text vector (first 10 numbers):")
print(vectors[0][:10])