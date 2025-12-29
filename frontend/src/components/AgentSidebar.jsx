import React from "react";
import "../styles/AgentSidebar.css";

export default function AgentSidebar({ steps, onSelect }) {
  return (
    <div className="agent-sidebar">
      <h3 className="agent-sidebar-title">Agents</h3>

      {steps.length === 0 && (
        <p className="agent-empty">No agents yet</p>
      )}

      {steps.map((step, index) => (
        <button
          key={index}
          className="agent-btn"
          onClick={() => onSelect(step)}
        >
          {step.agent}
        </button>
      ))}
    </div>
  );
}
