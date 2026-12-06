from backend.preprocessing import clean_text
from backend.chunking import chunk_text


sample = """
The court considered allegations of money laundering.
The case involved proceeds of crime under Section 3 of PMLA.
"""

print("ORIGINAL TEXT:")
print(sample)

print("\nCLEANED TEXT:")
print(clean_text(sample))

print("\nCHUNKS:")
chunks = chunk_text(sample, chunk_size=10, overlap=3)

for i, chunk in enumerate(chunks, start=1):
    print(f"Chunk {i}: {chunk}")