import React from 'react';
import { Link } from 'react-router-dom';

const Footer = () => {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="app-footer">
      <div className="container">
        <div className="footer-content">
          <div className="footer-section">
            <h3>🧬 DrugRepurposing.ai</h3>
            <p>
              Advanced AI-powered platform for drug repurposing research using 
              Graph Neural Networks and explainable machine learning.
            </p>
            <div className="footer-stats">
              <div className="stat">
                <strong>16</strong>
                <span>Drugs</span>
              </div>
              <div className="stat">
                <strong>16</strong>
                <span>Diseases</span>
              </div>
              <div className="stat">
                <strong>42</strong>
                <span>Interactions</span>
              </div>
            </div>
          </div>

          <div className="footer-section">
            <h4>Platform</h4>
            <ul>
              <li><Link to="/search">🔍 Smart Search</Link></li>
              <li><Link to="/predictions">🧠 AI Predictions</Link></li>
              <li><Link to="/knowledge-graph">🕸️ Knowledge Graph</Link></li>
              <li><Link to="/documentation">📚 Documentation</Link></li>
            </ul>
          </div>

          <div className="footer-section">
            <h4>Resources</h4>
            <ul>
              <li><Link to="/about">ℹ️ About</Link></li>
              <li><a href="#api-docs">📡 API Reference</a></li>
              <li><a href="#research">📊 Research Papers</a></li>
              <li><a href="#datasets">💾 Datasets</a></li>
            </ul>
          </div>

          <div className="footer-section">
            <h4>Technology</h4>
            <ul>
              <li>🤖 Graph Attention Networks</li>
              <li>🔍 Explainable AI (SHAP/LIME)</li>
              <li>🏥 Neo4j Knowledge Graphs</li>
              <li>⚖️ Ethical AI Framework</li>
            </ul>
          </div>
        </div>

        <div className="footer-bottom">
          <p>
            &copy; {currentYear} DrugRepurposing.ai. Built with React 18, PyTorch, and Neo4j.
          </p>
          <div className="footer-tech">
            Powered by Graph Neural Networks & Explainable AI
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;