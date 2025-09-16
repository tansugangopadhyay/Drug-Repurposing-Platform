import React from 'react';

const LoadingSpinner = ({ 
  size = 'medium', 
  text = 'Loading...', 
  className = '' 
}) => {
  const sizeClass = `loading-spinner-${size}`;

  return (
    <div className={`loading-container ${className}`}>
      <div className={`loading-spinner ${sizeClass}`} role="status" aria-label="Loading">
        <span className="visually-hidden">Loading...</span>
      </div>
      {text && <div className="loading-text">{text}</div>}
    </div>
  );
};

export default LoadingSpinner;