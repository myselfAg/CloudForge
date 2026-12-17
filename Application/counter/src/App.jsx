import { useState } from "react";
import "./App.css";

export default function App() {
  const [count, setCount] = useState(0);

  return (
    <main className="container">
      <div className="counter-card">
        <span className="eyebrow">THE LITTLE THINGS</span>

        <h1>Simple Counter</h1>
        <p className="subtitle">One step at a time.</p>

        <div className="count" aria-live="polite">
          {count}
        </div>

        <div className="controls">
          <button
            aria-label="Decrease count"
            onClick={() => setCount(c => c - 1)}
          >
            −
          </button>

          <button
            className="primary"
            aria-label="Increase count"
            onClick={() => setCount(c => c + 1)}
          >
            +
          </button>
        </div>

        <button
          className="reset"
          onClick={() => setCount(0)}
        >
          ↻ Reset counter
        </button>

        <footer>MINIMAL BY DESIGN · MADE TO COUNT</footer>
      </div>
    </main>
  );
}