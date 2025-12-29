import React, { useState } from "react";
import { runTask } from "../api/api";

import Loader from "../components/Loader";
import FinalAnswer from "../components/FinalAnswer";
import AgentSidebar from "../components/AgentSidebar";
import AgentModal from "../components/AgentModal";

import "../styles/Home.css";

export default function Home() {
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [steps, setSteps] = useState([]);
  const [finalAnswer, setFinalAnswer] = useState(null);
  const [finalCode, setFinalCode] = useState("");
  const [finalOutput, setFinalOutput] = useState("");
  const [selectedAgentStep, setSelectedAgentStep] = useState(null);

  const handleRunTask = async () => {
    if (!query) return;

    setLoading(true);
    setSteps([]);
    setFinalAnswer(null);
    setFinalCode("");
    

    try {
      const response = await runTask(query);

      let parsedFinal = response.final_answer;

      // If backend returns a string
      if (typeof parsedFinal === "string") {
        try {
          parsedFinal = JSON.parse(parsedFinal);
        } catch {
          // leave as string
        }
      }

      // Unwrap nested final_answer if backend returned structured JSON
      if (parsedFinal && parsedFinal.final_answer && parsedFinal.summary) {
        // already correct, no change needed
      }

      setFinalAnswer(parsedFinal);

      // Extract code from backend or final_answer object
      const extractedCode =
        response.code || (parsedFinal && parsedFinal.code) || "";
      setFinalCode(extractedCode);
      setFinalOutput(response.code_output || "");
      setSteps(response.steps || []);
    } catch (err) {
      alert("Backend error");
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="main-container">
      <div className="top-bar">
        <textarea
          className="query-box"
          placeholder="Ask a research or coding question..."
          value={query}
          onChange={(e) => setQuery(e.target.value)}
        />
        <button className="run-btn" onClick={handleRunTask}>
          Run
        </button>
      </div>

      <div className="content-split">
        {/* LEFT: Final Answer */}
        <div className="final-answer-panel">
          {loading ? (
            <Loader />
          ) : (
            <FinalAnswer answer={finalAnswer} code={finalCode} code_output={finalOutput} />
          )}
        </div>

        {/* RIGHT: Agent Sidebar */}
        <div className="agent-sidebar-wrapper">
          <AgentSidebar
            steps={steps}
            onSelect={(step) => setSelectedAgentStep(step)}
          />
        </div>
      </div>

      {/* Agent popup */}
      {selectedAgentStep && (
        <AgentModal
          step={selectedAgentStep}
          onClose={() => setSelectedAgentStep(null)}
        />
      )}
    </div>
  );
}
