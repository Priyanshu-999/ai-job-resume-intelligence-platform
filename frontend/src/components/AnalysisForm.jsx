import { useState } from "react";

const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000";

export default function AnalysisForm({ onResult }) {
  const [resume, setResume] = useState(null);
  const [job, setJob] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  async function submit(event) {
    event.preventDefault();
    setError("");

    if (!resume) {
      setError("Please select a PDF or TXT resume.");
      return;
    }

    if (!job.trim()) {
      setError("Please enter a job description.");
      return;
    }

    const form = new FormData();
    form.append("resume", resume);
    form.append("job_description", job);

    try {
      setLoading(true);

      const response = await fetch(`${API_URL}/api/analyze`, {
        method: "POST",
        body: form,
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Analysis failed.");
      }

      onResult(data);
    } catch (err) {
      setError(err.message || "Unable to connect to the backend.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <form className="form" onSubmit={submit}>
      <label>
        Resume
        <input
          type="file"
          accept=".pdf,.txt"
          onChange={(event) => setResume(event.target.files?.[0] || null)}
        />
      </label>

      <label>
        Job Description
        <textarea
          rows="12"
          placeholder="Paste the target job description here..."
          value={job}
          onChange={(event) => setJob(event.target.value)}
        />
      </label>

      {error && <div className="error">{error}</div>}

      <button disabled={loading}>
        {loading ? "Analyzing..." : "Analyze Resume"}
      </button>
    </form>
  );
}
