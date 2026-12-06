from backend.retrieval import search_cases

query = input("Enter your legal search query: ")

results = search_cases(query, top_k=4)

print("\n" + "=" * 60)
print("LAWGPT - SEARCH RESULTS")
print("=" * 60)

if not results:
    print("No cases found.")
else:
    for rank, case in enumerate(results, start=1):
        print(f"\nRank: {rank}")
        print(f"Case ID: {case['case_id']}")
        print(f"Title: {case['title']}")
        print(f"Year: {case['year']}")
        print(f"Court: {case['court']}")
        print(f"Act: {case['act']}")
        print(f"Sections: {case['sections']}")
        print(f"Summary: {case['summary']}")
        print(f"Outcome: {case['outcome']}")
        print(f"Similarity: {case['similarity']}%")
        print("-" * 60)