// API service for making HTTP requests to the backend
import { toast } from 'react-toastify';

// AFTER
const API_BASE_URL = process.env.REACT_APP_API_URL || '/api';

class ApiService {
  async request(endpoint, options = {}) {
    const url = `${API_BASE_URL}${endpoint}`;

    const config = {
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
      ...options,
    };

    try {
      const response = await fetch(url, config);

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      const data = await response.json();
      return data;
    } catch (error) {
      console.error('API request failed:', error);
      throw error;
    }
  }

  // Search endpoints
  async search(query, type = 'all', limit = 20) {
    return this.request(`/search?q=${encodeURIComponent(query)}&type=${type}&limit=${limit}`);
  }

  async getSuggestions(query) {
    return this.request(`/search/suggestions?q=${encodeURIComponent(query)}`);
  }

  // Prediction endpoints
  async generatePrediction(drugId, diseaseId, includeExplanation = true) {
    return this.request('/predictions', {
      method: 'POST',
      body: JSON.stringify({
        drug_id: drugId,
        disease_id: diseaseId,
        include_explanation: includeExplanation
      })
    });
  }

  async batchPredictions(pairs) {
    return this.request('/predictions/batch', {
      method: 'POST',
      body: JSON.stringify({ pairs })
    });
  }

  // Knowledge graph endpoints
  async queryGraph(queryType, entityId, targetId = null, maxHops = 2) {
    const body = {
      query_type: queryType,
      entity_id: entityId,
      max_hops: maxHops
    };

    if (targetId) {
      body.target_id = targetId;
    }

    return this.request('/graph/query', {
      method: 'POST',
      body: JSON.stringify(body)
    });
  }

  async getVisualizationData(limit = 50, includeLabels = true) {
    return this.request(`/graph/visualization?limit=${limit}&include_labels=${includeLabels}`);
  }

  // Statistics endpoint
  async getStatistics() {
    return this.request('/stats');
  }

  // Health check
  async healthCheck() {
    return this.request('/health');
  }
}

// Create singleton instance
const apiService = new ApiService();

export default apiService;