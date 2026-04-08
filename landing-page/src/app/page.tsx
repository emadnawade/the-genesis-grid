import React from 'react';

export default function Home() {
  return (
    <main className="container animate-up">
      <h1 className="delay-1">The Genesis Grid</h1>
      <p className="subtitle animate-up delay-2">
        An autonomous, offline-first invention engine powered by Local AI Cortex architecture (Ollama Qwen2.5).
      </p>

      <div className="grid animate-up delay-3">
        <div className="card">
          <h2>Core Kernel</h2>
          <p>
            A lightweight, persistent C-based job dispatcher that guarantees process continuity without external dependencies.
          </p>
        </div>
        
        <div className="card">
          <h2>Local AI Cortex</h2>
          <p>
            The Python Engine powered by Ollama. A completely offline self-healing intelligence loop that autonomously codes, tests, and corrects itself.
          </p>
        </div>
        
        <div className="card">
          <h2>Invention Vault</h2>
          <p>
            Specific domain verticals built by the autonomous swarm spanning aerospace, quantum-compute, and bio-health architectures.
          </p>
        </div>
      </div>

      <a href="https://github.com/emadnawade/the-genesis-grid" target="_blank" rel="noreferrer" className="btn-primary animate-up delay-3">
        Initialize Local Swarm
      </a>
    </main>
  );
}
