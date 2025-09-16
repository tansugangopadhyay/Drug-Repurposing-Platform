import React, { useState, useEffect } from 'react';
import { Link } from 'react-router-dom';
import { useApi } from '../context/ApiContext';
import LoadingSpinner from '../components/LoadingSpinner';

const Home = () => {
  const [stats, setStats] = useState({
    totalDrugs: 16,
    totalDiseases: 16,
    totalInteractions: 42,
    modelAccuracy: 92
  });
  const [isLoading, setIsLoading] = useState(true);

  const { apiCall } = useApi();

  useEffect(() => {
    const fetchStats = async () => {
      try {
        const response = await apiCall('/stats');
        if (response.success) {
          setStats(response.data);
        }
      } catch (error) {
        console.log('Using default stats due to API error');
      } finally {
        setIsLoading(false);
      }
    };

    fetchStats();
  }, [apiCall]);

  if (isLoading) {
    return <LoadingSpinner size="large" text="Loading platform statistics..." />;
  }

  return (
    <div className="home-page">
      {/* Hero Section */}
      <section className="hero-section">
        <div className="container">
          <div className="hero-content">
            <div className="hero-text">
              <h1 className="hero-title">
                Accelerate Drug Discovery with 
                <span className="highlight"> AI-Powered Repurposing</span>
              </h1>
              <p className="hero-description">
                Discover new therapeutic applications for existing drugs using advanced 
                Graph Neural Networks, comprehensive biomedical knowledge graphs, and 
                explainable machine learning for faster, safer drug development.
              </p>
              <div className="hero-actions">
                <Link to="/predictions" className="btn btn-primary btn-large">
                  🧠 Try AI Predictions
                </Link>
                <Link to="/search" className="btn btn-secondary btn-large">
                  🔍 Explore Database
                </Link>
              </div>
            </div>

            <div className="hero-stats">
              <div className="stat-card">
                <div className="stat-number">{stats.totalDrugs}</div>
                <div className="stat-label">Drugs Analyzed</div>
              </div>
              <div className="stat-card">
                <div className="stat-number">{stats.totalDiseases}</div>
                <div className="stat-label">Disease Targets</div>
              </div>
              <div className="stat-card">
                <div className="stat-number">{stats.totalInteractions}</div>
                <div className="stat-label">Interactions Mapped</div>
              </div>
              <div className="stat-card">
                <div className="stat-number">{stats.modelAccuracy}%</div>
                <div className="stat-label">Model Accuracy</div>
              </div>
            </div>
          </div>
        </div>
      </section>

      {/* Features Section */}
      <section className="features-section">
        <div className="container">
          <div className="section-header">
            <h2>Powerful AI-Driven Drug Repurposing</h2>
            <p>
              Our platform combines cutting-edge machine learning with comprehensive 
              biomedical data to identify promising drug repurposing opportunities.
            </p>
          </div>

          <div className="features-grid">
            <Link to="/search" className="feature-card">
              <div className="feature-icon">🔍</div>
              <h3 className="feature-title">Intelligent Search</h3>
              <p className="feature-description">
                Advanced semantic search across drugs, diseases, and clinical trials 
                with real-time suggestions and comprehensive filtering.
              </p>
              <span className="feature-arrow">→</span>
            </Link>

            <Link to="/predictions" className="feature-card">
              <div className="feature-icon">🧠</div>
              <h3 className="feature-title">AI Predictions</h3>
              <p className="feature-description">
                Graph Attention Networks analyze complex biomedical relationships 
                to predict drug-disease interactions with high accuracy.
              </p>
              <span className="feature-arrow">→</span>
            </Link>

            <Link to="/knowledge-graph" className="feature-card">
              <div className="feature-icon">🕸️</div>
              <h3 className="feature-title">Knowledge Graphs</h3>
              <p className="feature-description">
                Interactive visualization of drug-disease networks revealing hidden 
                connections and repurposing opportunities.
              </p>
              <span className="feature-arrow">→</span>
            </Link>

            <div className="feature-card">
              <div className="feature-icon">🔍</div>
              <h3 className="feature-title">Explainable AI</h3>
              <p className="feature-description">
                SHAP and LIME explanations provide transparent insights into model 
                predictions for trusted decision-making.
              </p>
              <span className="feature-arrow">→</span>
            </div>

            <div className="feature-card">
              <div className="feature-icon">⚖️</div>
              <h3 className="feature-title">Ethical AI</h3>
              <p className="feature-description">
                Comprehensive bias detection and fairness monitoring ensures 
                equitable predictions across all populations.
              </p>
              <span className="feature-arrow">→</span>
            </div>

            <div className="feature-card">
              <div className="feature-icon">🚀</div>
              <h3 className="feature-title">High Performance</h3>
              <p className="feature-description">
                Optimized architecture with Redis caching and Neo4j delivers 
                sub-second response times for real-time analysis.
              </p>
              <span className="feature-arrow">→</span>
            </div>
          </div>
        </div>
      </section>

      {/* Technology Section */}
      <section className="technology-section">
        <div className="container">
          <div className="section-header">
            <h2>Built with Advanced AI Technologies</h2>
            <p>
              State-of-the-art machine learning and modern web technologies 
              power our drug repurposing platform.
            </p>
          </div>

          <div className="tech-grid">
            <div className="tech-item">
              <div className="tech-icon">🧠</div>
              <h4>Graph Attention Networks</h4>
              <p>Multi-head attention mechanisms learn complex biomedical relationships</p>
            </div>

            <div className="tech-item">
              <div className="tech-icon">🕸️</div>
              <h4>Neo4j Knowledge Graphs</h4>
              <p>Comprehensive biomedical relationship modeling and querying</p>
            </div>

            <div className="tech-item">
              <div className="tech-icon">🔍</div>
              <h4>Explainable AI</h4>
              <p>SHAP and LIME implementations for model transparency</p>
            </div>

            <div className="tech-item">
              <div className="tech-icon">⚡</div>
              <h4>Redis Caching</h4>
              <p>High-performance caching for sub-second response times</p>
            </div>

            <div className="tech-item">
              <div className="tech-icon">🐳</div>
              <h4>Docker Deployment</h4>
              <p>Container orchestration for scalable, reliable deployment</p>
            </div>

            <div className="tech-item">
              <div className="tech-icon">⚛️</div>
              <h4>React 18 Frontend</h4>
              <p>Modern, responsive user interface with real-time visualizations</p>
            </div>
          </div>
        </div>
      </section>

      {/* Call to Action */}
      <section className="cta-section">
        <div className="container">
          <div className="cta-content">
            <h2>Ready to Accelerate Drug Discovery?</h2>
            <p>
              Join researchers worldwide using AI-powered drug repurposing to identify 
              new therapeutic opportunities and bring treatments to patients faster.
            </p>
            <div className="cta-actions">
              <Link to="/predictions" className="btn btn-primary btn-large">
                🧠 Start Predicting
              </Link>
              <Link to="/documentation" className="btn btn-secondary btn-large">
                📚 View Documentation
              </Link>
            </div>
          </div>
        </div>
      </section>
    </div>
  );
};

export default Home;