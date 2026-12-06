
import { useState } from "react";
import "./App.css";

type CaseResult = {
  case_id: string;
  title: string;
  year: string;
  court: string;
  act: string;
  sections: string;
  summary: string;
  outcome: string;
  similarity: number;
};

type SearchResponse = {
  query: string;
  total_results: number;
  results: CaseResult[];
};

const exampleQueries = [
  "Money laundering",
  "Property attachment",
  "Cyber financial fraud",
];

function App() {
  const [query, setQuery] = useState("");
  const [results, setResults] = useState<CaseResult[]>([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [searched, setSearched] = useState(false);


async function handleSearch(
  event: React.FormEvent<HTMLFormElement>
) {
  event.preventDefault();

  const searchQuery = query.trim();

  if (!searchQuery) {
    setError("Please enter your legal search query.");
    return;
  }

  setLoading(true);
  setError("");
  setSearched(true);
  setResults([]);

  try {
    const response = await fetch("http://127.0.0.1:8000/search", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        query: searchQuery,
        top_k: 4,
      }),
    });

    if (!response.ok) {
      throw new Error(`Search failed (${response.status}).`);
    }

    const data: SearchResponse = await response.json();
    setResults(data.results);
  } catch (err) {
    setError(
      err instanceof Error
        ? `${err.message} Please check that the backend is running.`
        : "Something went wrong."
    );
  } finally {
    setLoading(false);
  }
}


  return (
    <main className="app">
      <header className="brand-header">
        <p className="eyebrow">LEGAL CASE RETRIEVAL</p>
        <h1 className="brand-title">LawGPT</h1>
        <p className="subtitle">
          Search legal cases using keywords and semantic similarity.
        </p>
      </header>

      <section className="search-section">
        <form 
          className="search-form" 
          onSubmit={handleSearch}
          >
          <input
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            placeholder="Ask your query..."
            aria-label="Ask your legal query"
          />

          <button type="submit" disabled={loading}>
            {loading ? "Searching..." : "Search Cases"}
          </button>
        </form>

        
        <div className="example-queries">
          {exampleQueries.map((example) => (
            <button
              type="button"
              className="query-chip"
              key={example}
              onClick={() => {
                setQuery(example);
                setError("");
              }}
            >
              {example}
            </button>
          ))}
        </div>

      </section>

      <section className="results-section">
        <h2>Retrieved Cases</h2>

        {loading && (
          <p className="status-message">
            Searching the dataset for relevant cases...
          </p>
        )}

        {error && <p className="error-message">{error}</p>}

        {!searched && !loading && (
          <p className="status-message">
            Enter a query or select an example to retrieve cases.
          </p>
        )}

        {searched && !loading && !error && results.length === 0 && (
          <p className="status-message">
            No cases returned. Try a different query.
          </p>
        )}

        <div className="case-list">
          {results.map((item) => (
            <article className="case-card" key={item.case_id}>
              <div className="case-top">
                <span className="case-id">{item.case_id}</span>
                <span className="similarity">
                  {item.similarity.toFixed(2)}% similarity
                </span>
              </div>

              <h3>{item.title}</h3>

              <p className="case-meta">
                {item.court} · {item.year}
              </p>

              <p className="case-summary">{item.summary}</p>

              <div className="case-details">
                <div>
                  <span className="detail-label">ACT</span>
                  <p>{item.act}</p>
                </div>

                <div>
                  <span className="detail-label">SECTIONS</span>
                  <p>{item.sections}</p>
                </div>
              </div>

              <div className="case-outcome">
                <span className="detail-label">OUTCOME</span>
                <p>{item.outcome}</p>
              </div>
            </article>
          ))}
        </div>

        {results.length > 0 && (
          <p className="disclaimer">
            Similarity scores measure textual similarity, not legal
            correctness. The current sample records are illustrative,
            not verified judgments.
          </p>
        )}
      </section>
    </main>
  );
}

export default App;
