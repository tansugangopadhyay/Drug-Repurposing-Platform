// Utility functions for the drug repurposing platform

// Format confidence score as percentage
export const formatConfidence = (score) => {
  return `${(score * 100).toFixed(1)}%`;
};

// Get confidence level based on score
export const getConfidenceLevel = (score) => {
  if (score >= 0.8) return 'high';
  if (score >= 0.6) return 'medium';
  if (score >= 0.4) return 'low';
  return 'very-low';
};

// Format entity names for display
export const formatEntityName = (entity) => {
  return entity.name || entity.drug_name || entity.disease_name || entity.title || 'Unknown';
};

// Get entity type icon
export const getEntityIcon = (type) => {
  const icons = {
    drug: '💊',
    disease: '🏥',
    target: '🎯',
    trial: '📋',
    pathway: '🧬',
    gene: '🧬'
  };
  return icons[type] || '📄';
};

// Get entity type color
export const getEntityColor = (type) => {
  const colors = {
    drug: '#EA8A5C',
    disease: '#4ECDC4',
    target: '#45B7D1',
    trial: '#99FF99',
    pathway: '#FF6B6B',
    gene: '#9B59B6'
  };
  return colors[type] || '#6C757D';
};

// Debounce function for search
export const debounce = (func, delay) => {
  let timeoutId;
  return (...args) => {
    clearTimeout(timeoutId);
    timeoutId = setTimeout(() => func(...args), delay);
  };
};

// Format numbers with commas
export const formatNumber = (num) => {
  return new Intl.NumberFormat().format(num);
};

// Validate drug/disease IDs
export const isValidEntityId = (id) => {
  return id && typeof id === 'string' && (id.startsWith('drug_') || id.startsWith('disease_'));
};

// Calculate graph layout positions using force-directed algorithm (simple version)
export const calculateGraphLayout = (nodes, edges, width = 800, height = 600) => {
  const positions = {};
  const center = { x: width / 2, y: height / 2 };

  // Initialize random positions
  nodes.forEach((node, index) => {
    const angle = (2 * Math.PI * index) / nodes.length;
    const radius = Math.min(width, height) / 4;
    positions[node.id] = {
      x: center.x + radius * Math.cos(angle),
      y: center.y + radius * Math.sin(angle)
    };
  });

  return positions;
};

// Extract relationship statistics from graph data
export const getGraphStatistics = (graphData) => {
  if (!graphData || !graphData.nodes || !graphData.edges) {
    return {
      totalNodes: 0,
      totalEdges: 0,
      nodeTypes: {},
      relationshipTypes: {}
    };
  }

  const nodeTypes = {};
  const relationshipTypes = {};

  graphData.nodes.forEach(node => {
    nodeTypes[node.type] = (nodeTypes[node.type] || 0) + 1;
  });

  graphData.edges.forEach(edge => {
    const rel = edge.relationship || edge.relation || 'unknown';
    relationshipTypes[rel] = (relationshipTypes[rel] || 0) + 1;
  });

  return {
    totalNodes: graphData.nodes.length,
    totalEdges: graphData.edges.length,
    nodeTypes,
    relationshipTypes
  };
};

// Handle API errors gracefully
export const handleApiError = (error, fallbackMessage = 'An error occurred') => {
  console.error('API Error:', error);

  if (error.name === 'TypeError' && error.message.includes('fetch')) {
    return 'Network error - please check your connection';
  }

  if (error.message.includes('404')) {
    return 'Resource not found';
  }

  if (error.message.includes('500')) {
    return 'Server error - please try again later';
  }

  return error.message || fallbackMessage;
};

// Local storage helpers
export const storage = {
  get: (key) => {
    try {
      const item = localStorage.getItem(key);
      return item ? JSON.parse(item) : null;
    } catch (error) {
      console.warn('Failed to get from localStorage:', error);
      return null;
    }
  },

  set: (key, value) => {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch (error) {
      console.warn('Failed to set localStorage:', error);
    }
  },

  remove: (key) => {
    try {
      localStorage.removeItem(key);
    } catch (error) {
      console.warn('Failed to remove from localStorage:', error);
    }
  }
};