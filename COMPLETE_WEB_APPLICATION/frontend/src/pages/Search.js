import React, { useState, useEffect, useCallback } from 'react';
import { useApi } from '../context/ApiContext';
import { debounce } from '../utils/helpers';
import LoadingSpinner from '../components/LoadingSpinner';
import EntityCard from '../components/EntityCard';
import { toast } from 'react-toastify';

const Search = () => {
  const [query, setQuery] = useState('');
  const [results, setResults] = useState([]);
  const [suggestions, setSuggestions] = useState([]);
  const [showSuggestions, setShowSuggestions] = useState(false);
  const [activeFilter, setActiveFilter] = useState('all');
  const [isSearching, setIsSearching] = useState(false);
  const [hasSearched, setHasSearched] = useState(false);

  const { apiCall } = useApi();

  const filters = [
    { id: 'all', label: 'All', icon: '🔍' },
    { id: 'drug', label: 'Drugs', icon: '💊' },
    { id: 'disease', label: 'Diseases', icon: '🏥' },
    { id: 'trial', label: 'Trials', icon: '📋' }
  ];

  const exampleSearches = [
    'Aspirin', 'Diabetes', 'COVID-19', 'Metformin', 'Hypertension', 
    'Alzheimer', 'Heart Failure', 'Arthritis', 'Depression', 'Asthma'
  ];

  // Debounced search function
  const debouncedSearch = useCallback(
    debounce(async (searchQuery, filter) => {
      if (!searchQuery.trim()) {
        setSuggestions([]);
        setShowSuggestions(false);
        return;
      }

      try {
        const response = await apiCall(`/search/suggestions?q=${encodeURIComponent(searchQuery)}`);
        if (response.success && response.data) {
          setSuggestions(response.data);
          setShowSuggestions(true);
        }
      } catch (error) {
        // Show mock suggestions on error
        const mockSuggestions = [
          { name: 'Aspirin', type: 'drug' },
          { name: 'Hypertension', type: 'disease' },
          { name: 'COVID-19 Treatment Trial', type: 'trial' }
        ].filter(item => item.name.toLowerCase().includes(searchQuery.toLowerCase()));

        setSuggestions(mockSuggestions);
        setShowSuggestions(mockSuggestions.length > 0);
      }
    }, 300),
    [apiCall]
  );

  useEffect(() => {
    debouncedSearch(query, activeFilter);
  }, [query, activeFilter, debouncedSearch]);

  const handleSearch = async (e) => {
    e.preventDefault();

    if (!query.trim()) {
      toast.error('Please enter a search term');
      return;
    }

    setIsSearching(true);
    setShowSuggestions(false);
    setHasSearched(true);

    try {
      const response = await apiCall(`/search?q=${encodeURIComponent(query)}&type=${activeFilter}&limit=20`);

      if (response.success && response.data) {
        setResults(response.data);
        toast.success(`Found ${response.data.length} results`);
      } else {
        setResults([]);
        toast.info('No results found');
      }
    } catch (error) {
      // Show mock results on error
      const mockResults = [
        {
          id: 'drug_aspirin',
          name: 'Aspirin',
          type: 'drug',
          description: 'Anti-inflammatory drug with cardioprotective properties',
          molecular_weight: 180.16,
          mechanism_of_action: 'COX inhibitor'
        },
        {
          id: 'disease_hypertension',
          name: 'Hypertension',
          type: 'disease',
          description: 'High blood pressure affecting millions worldwide',
          prevalence_percent: 45.4,
          icd_code: 'I10'
        },
        {
          id: 'trial_001',
          name: 'COVID-19 Treatment Trial',
          type: 'trial',
          description: 'Phase III trial evaluating antiviral efficacy',
          phase: 'Phase III',
          participant_count: 2000
        }
      ].filter(item => 
        item.name.toLowerCase().includes(query.toLowerCase()) ||
        (item.description && item.description.toLowerCase().includes(query.toLowerCase()))
      );

      setResults(mockResults);
      toast.info('Using demo search results');
    } finally {
      setIsSearching(false);
    }
  };

  const handleSuggestionClick = (suggestion) => {
    setQuery(suggestion.name);
    setShowSuggestions(false);

    // Trigger search with suggestion
    setTimeout(() => {
      const searchForm = document.querySelector('.search-form');
      if (searchForm) {
        searchForm.dispatchEvent(new Event('submit', { cancelable: true, bubbles: true }));
      }
    }, 100);
  };

  const handleExampleClick = (example) => {
    setQuery(example);
    setShowSuggestions(false);
  };

  return (
    <div className="search-page">
      <div className="container">
        <div className="page-header">
          <h1>🔍 Intelligent Search</h1>
          <p>Search across drugs, diseases, and clinical trials with AI-powered suggestions</p>
        </div>

        <div className="search-section">
          <form className="search-form" onSubmit={handleSearch}>
            <div className="search-input-group">
              <input
                type="text"
                className="search-input"
                placeholder="Search drugs, diseases, trials..."
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                onFocus={() => setShowSuggestions(suggestions.length > 0)}
                aria-label="Search input"
              />
              <button type="submit" className="search-button" disabled={isSearching}>
                {isSearching ? '⏳' : '🔍'}
              </button>

              {/* Suggestions Dropdown */}
              {showSuggestions && suggestions.length > 0 && (
                <div className="suggestions-dropdown">
                  {suggestions.map((suggestion, index) => (
                    <div
                      key={index}
                      className="suggestion-item"
                      onClick={() => handleSuggestionClick(suggestion)}
                    >
                      <span className="suggestion-icon">
                        {suggestion.type === 'drug' ? '💊' : 
                         suggestion.type === 'disease' ? '🏥' : '📋'}
                      </span>
                      <span className="suggestion-text">{suggestion.name}</span>
                      <span className="suggestion-type">{suggestion.type}</span>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </form>

          {/* Search Filters */}
          <div className="search-filters">
            {filters.map((filter) => (
              <button
                key={filter.id}
                className={`filter-tab ${activeFilter === filter.id ? 'active' : ''}`}
                onClick={() => setActiveFilter(filter.id)}
              >
                <span className="filter-icon">{filter.icon}</span>
                {filter.label}
              </button>
            ))}
          </div>
        </div>

        {/* Search Results */}
        <div className="search-results">
          {isSearching ? (
            <div className="search-loading">
              <LoadingSpinner size="large" text="Searching..." />
            </div>
          ) : hasSearched ? (
            results.length > 0 ? (
              <>
                <div className="results-header">
                  <h2>Search Results ({results.length})</h2>
                  <p>Found {results.length} results for "{query}"</p>
                </div>
                <div className="results-grid">
                  {results.map((result, index) => (
                    <EntityCard
                      key={result.id || index}
                      entity={result}
                      type={result.type}
                      showDetails={true}
                      clickable={false}
                    />
                  ))}
                </div>
              </>
            ) : (
              <div className="no-results">
                <div className="no-results-icon">🔍</div>
                <h3>No results found</h3>
                <p>Try adjusting your search terms or using different filters.</p>
                <div className="search-suggestions">
                  <h4>Suggestions:</h4>
                  <ul>
                    <li>Check spelling and try different keywords</li>
                    <li>Use broader search terms</li>
                    <li>Try searching by drug mechanism or disease category</li>
                  </ul>
                </div>
              </div>
            )
          ) : (
            <div className="search-placeholder">
              <div className="placeholder-icon">🧬</div>
              <h3>Discover New Therapeutic Opportunities</h3>
              <p>
                Search our comprehensive database of drugs, diseases, and clinical trials.
                Use our intelligent search to find connections and repurposing opportunities.
              </p>

              <div className="example-searches">
                <h4>Try searching for:</h4>
                <div className="example-tags">
                  {exampleSearches.map((example) => (
                    <span
                      key={example}
                      className="example-tag"
                      onClick={() => handleExampleClick(example)}
                    >
                      {example}
                    </span>
                  ))}
                </div>
              </div>
            </div>
          )}
        </div>
      </div>
    </div>
  );
};

export default Search;