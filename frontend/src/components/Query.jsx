import "../css/query.css";

const Query = ({
  isLoading,
  error,
  question,
  setQuestion,
  baseUrl,
  onSubmit,
}) => {
  return (
    <section className="query-section">
      <div className="query-card">
        <div className="query-header">
          <div>
            <span className="section-label">Query Builder</span>

            <h2>Ask your knowledge base anything</h2>
          </div>

          <div className="endpoint-pill">FastAPI</div>
        </div>

        <form onSubmit={onSubmit} className="query-form">
          <div className="textarea-wrapper">
            <textarea
              id="question"
              rows={6}
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="Example: Explain semantic chunking and compare it with recursive chunking..."
            />

            <div className="character-count">{question.length} characters</div>
          </div>

          <div className="query-footer">
            <button
              type="submit"
              disabled={isLoading || !question.trim()}
              className="generate-btn"
            >
              <span className="btn-glow"></span>

              {isLoading ? (
                <>
                  <span className="loader"></span>
                  Comparing...
                </>
              ) : (
                <>
                  Compare All Pipelines
                  <svg viewBox="0 0 24 24" width="18" height="18" fill="none">
                    <path
                      d="M5 12H19"
                      stroke="currentColor"
                      strokeWidth="2"
                      strokeLinecap="round"
                    />
                    <path
                      d="M13 6L19 12L13 18"
                      stroke="currentColor"
                      strokeWidth="2"
                      strokeLinecap="round"
                      strokeLinejoin="round"
                    />
                  </svg>
                </>
              )}
            </button>

            <div className="endpoint-box">
              <span>API Endpoint</span>

              <strong>{baseUrl}</strong>
            </div>
          </div>

          {error && <div className="error-box">{error}</div>}
        </form>
      </div>
    </section>
  );
};

export default Query;
