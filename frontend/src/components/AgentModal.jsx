import React from "react";
import "../styles/AgentModal.css";

export default function AgentModal({ step, onClose }) {
  const prettyContent = JSON.stringify(step.content, null, 2);

  return (
    <div className="modal-overlay">
      <div className="modal-box">
        
        <div className="modal-header">
          <h2>{step.agent}</h2>
          <button className="close-btn" onClick={onClose}>✖</button>
        </div>

        <p className="modal-step-type">{step.step_type}</p>

        <pre className="modal-content">{prettyContent}</pre>

        <p className="modal-time">{step.timestamp}</p>

      </div>
    </div>
  );
}
