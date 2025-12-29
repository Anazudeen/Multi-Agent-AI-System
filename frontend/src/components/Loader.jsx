import React from "react";
import "../styles/Loader.css";

export default function Loader() {
  return (
    <div className="loader-wrapper">
      <div className="spinner"></div>
      <p className="loader-text">Processing...</p>
    </div>
  );
}
