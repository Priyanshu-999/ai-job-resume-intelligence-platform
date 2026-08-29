export default function ScoreCard({ result }) {
  if (!result) return null;

  return (
    <section className="results">
      <div className="score">
        <span>{result.match_score}%</span>
        <small>Match Score</small>
      </div>

      <div className="metrics">
        <div>
          <strong>{result.skill_score}%</strong>
          <span>Skill Match</span>
        </div>
        <div>
          <strong>{result.keyword_score}%</strong>
          <span>Keyword Match</span>
        </div>
        <div>
          <strong>{result.experience_signal_score}%</strong>
          <span>Experience Signals</span>
        </div>
      </div>

      <div className="columns">
        <div>
          <h3>Matched Skills</h3>
          <div className="tags">
            {result.matched_skills.length
              ? result.matched_skills.map((skill) => <span key={skill}>{skill}</span>)
              : <em>No matching skills found.</em>}
          </div>
        </div>

        <div>
          <h3>Missing Skills</h3>
          <div className="tags missing">
            {result.missing_skills.length
              ? result.missing_skills.map((skill) => <span key={skill}>{skill}</span>)
              : <em>No missing skills detected.</em>}
          </div>
        </div>
      </div>

      <div>
        <h3>Suggestions</h3>
        <ul>
          {result.suggestions.map((item, index) => <li key={index}>{item}</li>)}
        </ul>
      </div>
    </section>
  );
}
