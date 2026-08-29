import { useState } from "react";
import AnalysisForm from "./components/AnalysisForm";
import ScoreCard from "./components/ScoreCard";

export default function App() {
  const [result, setResult] = useState(null);

  return (
    <main className="container">
      <header className="hero">
        <p className="eyebrow">AI CAREER TOOL</p>
        <h1>Resume Intelligence Platform</h1>
        <p>
          Compare your resume with a target job, understand your match,
          discover missing skills, and improve your application.
        </p>
      </header>

      <div className="grid">
        <section className="panel">
          <h2>Analyze Your Resume</h2>
          <AnalysisForm onResult={setResult} />
        </section>

        <section className="panel">
          <h2>Analysis Report</h2>
          {result ? (
            <ScoreCard result={result} />
          ) : (
            <div className="empty">
              <div className="empty-icon">✦</div>
              <p>Your analysis report will appear here.</p>
            </div>
          )}
        </section>
      </div>

      <footer>
        Built with React, FastAPI, Python and explainable matching logic.
      </footer>
    </main>
  );
}
