import BaymaxRobot from "./BaymaxRobot";
import "../css/hero.css";

const Hero = () => {
  return (
    <section className="hero">
      <div className="hero-content">
        <div className="hero-left">
          <div className="hero-badge">
            <span className="hero-dot"></span>
            AI Season Bootcamp
          </div>

          <h1 className="hero-title">
            AI Season
            <span> RAG Chatbot</span>
          </h1>

          <p className="hero-description">
            Evaluate Recursive, Semantic and Hierarchical chunking against
            Similarity and MMR retrieval in one elegant, interactive dashboard.
          </p>

          <div className="hero-stats">
            <div className="stat-card">
              <span className="stat-number">6</span>
              <span className="stat-label">Pipeline Variants</span>
            </div>

            <div className="stat-card">
              <span className="stat-number">3</span>
              <span className="stat-label">Chunking Methods</span>
            </div>

            <div className="stat-card">
              <span className="stat-number">2</span>
              <span className="stat-label">Retrieval Methods</span>
            </div>
          </div>
        </div>

        <div className="hero-right">
          <div className="robot-panel">
            <div className="robot-glow"></div>

            <BaymaxRobot />

            <div className="assistant-status">
              <div className="status-row">
                <span className="status-dot"></span>
                Assistant Online
              </div>

              <p>Ready to compare all retrieval strategies in real time.</p>
            </div>
          </div>
        </div>
      </div>
    </section>
  );
};

export default Hero;
