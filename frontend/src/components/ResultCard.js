import React, { useEffect } from 'react';

const ResultCard = ({ result, newsText, onReset }) => {
  const { prediction, confidence } = result;
  const isFake = prediction === 'FAKE';
  
  // Animate confidence bar when component mounts
  useEffect(() => {
    const fill = document.querySelector('.confidence-fill');
    if (fill) {
      fill.style.width = `${confidence}%`;
    }
  }, [confidence]);

  return (
    <div className="result-section show">
      <div className="result-header">
        <div className="result-title">Analysis Result</div>
        <div className={`result-badge ${isFake ? 'badge-fake' : 'badge-real'}`}>
          {isFake ? 'FAKE NEWS' : 'REAL NEWS'}
        </div>
      </div>
      
      <div className="confidence-meter">
        <div className="confidence-label">
          <span>Low Confidence</span>
          <span>High Confidence</span>
        </div>
        <div className="confidence-bar">
          <div 
            className={`confidence-fill ${isFake ? 'confidence-fake' : 'confidence-real'}`}
            style={{ width: '0%' }}
          ></div>
        </div>
        <div style={{ textAlign: 'center', marginTop: '0.5rem' }}>
          Confidence: <strong>{confidence}%</strong>
        </div>
      </div>
      
      <div className="result-text">
        <p>{newsText}</p>
      </div>
      
      <div style={{ textAlign: 'center', marginTop: '1.5rem' }}>
        <button className="btn" onClick={onReset}>
          Analyze Another Article
        </button>
      </div>
    </div>
  );
};

export default ResultCard;