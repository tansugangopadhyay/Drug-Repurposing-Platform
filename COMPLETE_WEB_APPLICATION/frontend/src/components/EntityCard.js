import React from 'react';
import { getEntityIcon, getEntityColor, formatConfidence } from '../utils/helpers';

const EntityCard = ({ 
  entity, 
  type, 
  showDetails = false, 
  clickable = false, 
  onClick = null 
}) => {
  const handleClick = () => {
    if (clickable && onClick) {
      onClick(entity);
    }
  };

  const cardClass = `entity-card ${clickable ? 'entity-card-clickable' : ''}`;

  return (
    <div className={cardClass} onClick={handleClick}>
      <div className="entity-header">
        <div 
          className="entity-icon" 
          style={{ color: getEntityColor(type) }}
        >
          {getEntityIcon(type)}
        </div>
        <div className="entity-title">
          <h3>{entity.name || entity.drug_name || entity.disease_name || entity.title}</h3>
          <span 
            className="entity-type"
            style={{ color: getEntityColor(type) }}
          >
            {type}
          </span>
        </div>
      </div>

      <div className="entity-details">
        {entity.description && (
          <p className="entity-description">{entity.description}</p>
        )}

        {showDetails && (
          <div className="entity-properties">
            {entity.molecular_weight && (
              <div className="entity-property">
                <strong>Molecular Weight:</strong> {entity.molecular_weight} g/mol
              </div>
            )}
            {entity.mechanism_of_action && (
              <div className="entity-property">
                <strong>Mechanism:</strong> {entity.mechanism_of_action}
              </div>
            )}
            {entity.prevalence_percent && (
              <div className="entity-property">
                <strong>Prevalence:</strong> {entity.prevalence_percent}%
              </div>
            )}
            {entity.icd_code && (
              <div className="entity-property">
                <strong>ICD Code:</strong> {entity.icd_code}
              </div>
            )}
            {entity.phase && (
              <div className="entity-property">
                <strong>Phase:</strong> {entity.phase}
              </div>
            )}
            {entity.participant_count && (
              <div className="entity-property">
                <strong>Participants:</strong> {entity.participant_count.toLocaleString()}
              </div>
            )}
          </div>
        )}

        {entity.confidence_score && (
          <div className="confidence-score">
            <span>Confidence: </span>
            <div className="confidence-bar">
              <div 
                className="confidence-fill"
                style={{ width: `${entity.confidence_score * 100}%` }}
              ></div>
            </div>
            <span>{formatConfidence(entity.confidence_score)}</span>
          </div>
        )}
      </div>
    </div>
  );
};

export default EntityCard;