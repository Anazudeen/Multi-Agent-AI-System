import React from "react";
import "../styles/FinalAnswer.css";

export default function FinalAnswer({ answer, code, code_output }) {
  if (!answer) return <div className="final-placeholder">No answer yet.</div>;

  // If answer is a string (raw text)
  if (typeof answer === "string") {
    return (
      <div className="final-card">
        <h2 className="final-title">Final Answer</h2>
        <p className="final-text">{answer}</p>
      </div>
    );
  }

  // answer is JSON
  const { summary, key_points, examples, sources } = answer;

  return (
    <div className="final-card">
      <h2 className="final-title">Final Answer</h2>

      {summary && <p className="final-text">{summary}</p>}

      {key_points?.length > 0 && (
        <section>
          <h3>Key Points</h3>
          <ul>
            {key_points.map((p, i) => (
              <li key={i}>{p}</li>
            ))}
          </ul>
        </section>
      )}

      {examples?.length > 0 && (
        <section>
          <h3>Examples</h3>
          <ul>
            {examples.map((e, i) => (
              <li key={i}>{e}</li>
            ))}
          </ul>
        </section>
      )}

      {sources?.length > 0 && (
        <section>
          <h3>Sources</h3>
          <ul>
            {sources.map((s, i) => (
              <li key={i}>{s}</li>
            ))}
          </ul>
        </section>
      )}

      {code && (
  <section>
    <h3>Generated Code</h3>

    <pre className="code-block">{code}</pre>

    {code_output && (
      <>
        <h4 style={{ marginTop: "10px" }}>Output</h4>
        <pre className="code-block">{code_output}</pre>
      </>
    )}
  </section>
)}

    </div>
  );
}
