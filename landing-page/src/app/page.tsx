import React from 'react';

export default function Home() {
  return (
    <main className="container animate-up">
      <h1 className="delay-1">The Genesis Grid</h1>
      <p className="subtitle animate-up delay-2">
        An open-source, multi-agent operating system designed to autonomously solve engineering, medical, and scientific bottlenecks.
      </p>

      <div className="grid animate-up delay-3">
        <div className="card">
          <h2>Core Kernel</h2>
          <p>
            A highly optimized, low-level data-vault and intelligent dispatcher written in C for maximum efficiency and memory management control.
          </p>
        </div>
        
        <div className="card">
          <h2>Agent Swarm</h2>
          <p>
            A library of autonomous AI bots (Researchers, Engineers, Reviewers) built in Python using real open-source APIs.
          </p>
        </div>
        
        <div className="card">
          <h2>Invention Vault</h2>
          <p>
            Specific domain verticals built by the community spanning aerospace, quantum-compute, and bio-health architectures.
          </p>
        </div>
      </div>

      <a href="https://github.com/emadnawade/the-genesis-grid" target="_blank" rel="noreferrer" className="btn-primary animate-up delay-3">
        Initialize Swarm
      </a>
    </main>
  );
}
