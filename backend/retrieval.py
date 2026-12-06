from sklearn.metrics.pairwise import cosine_similarity

from backend.data_loader import load_cases
from backend.preprocessing import clean_text
from backend.chunking import chunk_text
from backend.embeddings import embed_texts


def prepare_cases():
    """Load cases and prepare searchable text chunks."""
    cases = load_cases()
    searchable_chunks = []

    for case in cases:
        case_text = " ".join([
            case.get("title", ""),
            case.get("year", ""),
            case.get("act", ""),
            case.get("sections", ""),
            case.get("summary", ""),
            case.get("judgment", "")
        ])

        case_text = clean_text(case_text)

        for chunk in chunk_text(case_text, chunk_size=100, overlap=20):
            searchable_chunks.append({
                "case_id": case.get("case_id", "Unknown"),
                "title": case.get("title", "Untitled"),
                "year": case.get("year", "Unknown"),
                "court": case.get("court", "Not specified"),
                "act": case.get("act", "Not specified"),
                "sections": case.get("sections", "Not specified"),
                "summary": case.get("summary", "Not provided"),
                "outcome": case.get("outcome", "Not provided"),
                "chunk": chunk
            })

    return searchable_chunks


def search_cases(query, top_k=4):
    """Return the most relevant case chunks for a query."""
    query = clean_text(query)

    if not query:
        return []

    chunks = prepare_cases()

    if not chunks:
        return []

    # Embed the case chunks and the user query.
    case_texts = [item["chunk"] for item in chunks]
    case_vectors = embed_texts(case_texts)
    query_vector = embed_texts([query])

    # Calculate cosine similarity.
    scores = cosine_similarity(query_vector, case_vectors)[0]

    # Get indices of the highest scores.
    ranked_indices = scores.argsort()[::-1]

    results = []
    seen_case_ids = set()

    for index in ranked_indices:
        item = chunks[index]
        case_id = item["case_id"]

        # Avoid showing the same case more than once.
        if case_id in seen_case_ids:
            continue

        seen_case_ids.add(case_id)

        result = item.copy()
        result["similarity"] = round(float(scores[index]) * 100, 2)
        results.append(result)

        if len(results) >= top_k:
            break

    return results