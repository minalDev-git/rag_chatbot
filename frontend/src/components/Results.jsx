import ReactMarkdown from "react-markdown";
import "../css/results.css";

const Results = ({ results, isLoading }) => {
  const CHUNKING_OPTIONS = [
    { key: "recursive", label: "Recursive" },
    { key: "semantic", label: "Semantic" },
    { key: "hierarchical", label: "Hierarchical" },
  ];

  const RETRIEVAL_OPTIONS = [
    { key: "similarity", label: "Similarity" },
    { key: "mmr", label: "MMR" },
  ];
  const COMBINATIONS = CHUNKING_OPTIONS.flatMap((chunking) =>
    RETRIEVAL_OPTIONS.map((retrieval) => ({
      chunking,
      retrieval,
      key: `${chunking.key}-${retrieval.key}`,
    })),
  );

  function getResultItem(results, chunking, retrieval) {
    if (!Array.isArray(results)) return null;

    const direct = results.find(
      (item) => item.chunking === chunking && item.retrieval === retrieval,
    );

    if (direct) return direct;

    const idx =
      CHUNKING_OPTIONS.findIndex((c) => c.key === chunking) *
        RETRIEVAL_OPTIONS.length +
      RETRIEVAL_OPTIONS.findIndex((r) => r.key === retrieval);

    return results[idx] ?? null;
  }

  return (
    <section className="results-section">
      <div className="results-header">
        <div>
          <span className="section-label">Results</span>

          <h2>Compare Every Pipeline</h2>

          <p>
            View all six combinations side-by-side with token usage and
            generated responses.
          </p>
        </div>
      </div>

      <div className="results-grid">
        {COMBINATIONS.map(({ chunking, retrieval, key }) => {
          const item = getResultItem(results, chunking.key, retrieval.key);

          return (
            <article
              key={key}
              className={`result-card ${item ? "loaded" : ""}`}
            >
              <div className="card-top">
                <div className="pipeline-tags">
                  <span className="tag chunking">{chunking.label}</span>

                  <span className="tag retrieval">{retrieval.label}</span>
                </div>

                <div className={`status-badge ${item ? "live" : "pending"}`}>
                  <span className="status-indicator"></span>

                  {item ? "Live" : "Pending"}
                </div>
              </div>

              <div className="token-panel">
                <div className="token-row">
                  <span>Prompt Tokens</span>

                  <strong>{item?.prompt_tokens ?? "—"}</strong>
                </div>

                <div className="token-row">
                  <span>Completion</span>

                  <strong>{item?.completion_tokens ?? "—"}</strong>
                </div>

                <div className="token-row total">
                  <span>Total</span>

                  <strong>{item?.total_tokens ?? "—"}</strong>
                </div>
              </div>

              <div className="answer-panel">
                {item?.answer ? (
                  <div className="markdown-content">
                    <ReactMarkdown>{item.answer}</ReactMarkdown>
                  </div>
                ) : isLoading ? (
                  <div className="loading-answer">
                    <div className="skeleton line"></div>
                    <div className="skeleton line short"></div>
                    <div className="skeleton line"></div>
                    <div className="skeleton line medium"></div>
                  </div>
                ) : (
                  <div className="empty-answer">
                    <svg width="42" height="42" viewBox="0 0 24 24" fill="none">
                      <path
                        d="M12 3V21"
                        stroke="currentColor"
                        strokeWidth="1.7"
                        strokeLinecap="round"
                      />

                      <path
                        d="M3 12H21"
                        stroke="currentColor"
                        strokeWidth="1.7"
                        strokeLinecap="round"
                      />
                    </svg>

                    <p>Run a query to view the generated response.</p>
                  </div>
                )}
              </div>
            </article>
          );
        })}
      </div>
    </section>
  );
};

export default Results;
