import React, { useState } from "react";
import axios from "axios";
import GraphViewer from "./GraphViewer";

interface AgentOutput {
  agent: string;
  summary?: string;
  source?: string;
  related_topics?: any[];
  insight?: string;
  desc?: any;
  code?: string;
  description?: string;
  suggestions?: string;
}

interface TaskResult {
  research?: AgentOutput;
  impact?: AgentOutput;
  developer?: AgentOutput;
  error?: string;
}

interface ApiResponse {
  planner_reasoning?: string[];
  result?: TaskResult;
  status?: string;
  message?: string;
}

const API_BASE = import.meta.env.VITE_API_BASE || "http://localhost:5000";

const App: React.FC = () => {
  const [prompt, setPrompt] = useState<string>("");
  const [result, setResult] = useState<ApiResponse | null>(null);
  const [loading, setLoading] = useState<boolean>(false);

  const handleRun = async (): Promise<void> => {
    if (!prompt.trim()) return;
    setLoading(true);
    try {
      const res = await axios.post<ApiResponse>(`${API_BASE}/run`, { prompt });
      setResult(res.data);
      // refresh graph (GraphViewer auto-refreshes)
    } catch (e) {
      console.error(e);
      const errorMessage =
        e instanceof Error ? e.message : "Unknown error occurred";
      setResult({ status: "error", message: errorMessage });
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="header">
        <h1>🧠 NeuraNexus</h1>
        <p className="tagline">
          Autonomous AI agents for research, developer productivity, and social
          impact.
        </p>
      </header>

      <main className="container">
        <section className="left">
          <div className="card">
            <h2>Run a Task</h2>
            <input
              placeholder="Example: Analyze education outcomes and suggest visualizations"
              value={prompt}
              onChange={(e: React.ChangeEvent<HTMLInputElement>) =>
                setPrompt(e.target.value)
              }
              className="input"
            />
            <div style={{ display: "flex", gap: 8 }}>
              <button className="btn" onClick={handleRun} disabled={loading}>
                {loading ? "Running..." : "Run"}
              </button>
              <a
                className="btn ghost"
                href={`${API_BASE}/export_report`}
                target="_blank"
                rel="noreferrer"
              >
                Download Last Trace
              </a>
            </div>
          </div>

          <div className="card">
            <h3>Planner Reasoning</h3>
            <div className="log">
              {result?.planner_reasoning?.map((r, i) => (
                <div key={i}>• {r}</div>
              )) || <div>Run a task to see reasoning.</div>}
            </div>
          </div>

          <div className="card">
            <h3>Agent Outputs</h3>
            <div>
              {result?.result ? (
                <>
                  <h4>Research</h4>
                  <pre className="small">
                    {JSON.stringify(result.result.research, null, 2)}
                  </pre>
                  <h4>Impact</h4>
                  <pre className="small">
                    {JSON.stringify(result.result.impact, null, 2)}
                  </pre>
                  <h4>Developer</h4>
                  <pre className="small">
                    {JSON.stringify(result.result.developer, null, 2)}
                  </pre>
                </>
              ) : (
                <div>No outputs yet.</div>
              )}
            </div>
          </div>
        </section>

        <section className="right">
          <GraphViewer apiBase={API_BASE} />
        </section>
      </main>

      <footer className="footer">
        <div>NeuraNexus — Demo build</div>
      </footer>
    </div>
  );
};

export default App;
