import { useState } from "react";
import axios from "axios";
import Hero from "./components/Hero";
import Results from "./components/Results";
import "./App.css";
import Query from "./components/Query";

export default function App() {
  const [isLoading, setIsLoading] = useState(false);
  const [response, setResponse] = useState(null);
  const [error, setError] = useState("");
  const [question, setQuestion] = useState("");

  const baseUrl = import.meta.env.VITE_BASE_URL;

  const results = response?.results ?? [];

  async function onSubmit(e) {
    e.preventDefault();

    const trimmed = question.trim();

    if (!trimmed) return;

    setError("");
    setResponse(null);
    setIsLoading(true);

    try {
      const res = await axios.post(
        baseUrl,
        { question: trimmed },
        {
          headers: {
            "Content-Type": "application/json",
          },
        },
      );

      setResponse(res.data);
    } catch (err) {
      setResponse(null);

      setError(
        String(
          err?.response?.data?.detail ||
            err?.response?.data?.message ||
            err?.message ||
            "Something went wrong.",
        ),
      );
    } finally {
      setIsLoading(false);
    }
  }

  return (
    <main className="dashboard">
      {/* ================= Background ================= */}

      <div className="bg-grid"></div>

      <div className="bg-gradient gradient-1"></div>
      <div className="bg-gradient gradient-2"></div>
      <div className="bg-gradient gradient-3"></div>

      <div className="noise"></div>

      {/* ================= Hero ================= */}
      <Hero />
      {/* ================= Query ================= */}
      <Query
        isLoading={isLoading}
        error={error}
        question={question}
        setQuestion={setQuestion}
        baseUrl={baseUrl}
        onSubmit={onSubmit}
      />

      {/* ================= Results ================= */}

      {(results.length > 0 || response) && (
        <Results results={results} isLoading={isLoading} />
      )}

      <footer className="footer">
        <div className="footer-content">
          <div>
            <h3>AI Season Bootcamp</h3>

            <p>RAG Comparison Dashboard</p>
          </div>

          <div className="footer-right">
            <span>Recursive</span>

            <span>Semantic</span>

            <span>Hierarchical</span>

            <span>Similarity</span>

            <span>MMR</span>
          </div>
        </div>
      </footer>
    </main>
  );
}
