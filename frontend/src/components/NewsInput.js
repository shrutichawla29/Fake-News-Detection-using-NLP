import React, { useState } from 'react';

const NewsInput = ({ onDetect }) => {
  const [newsText, setNewsText] = useState('');
  const [isLoading, setIsLoading] = useState(false);

  const handleSubmit = (e) => {
    e.preventDefault();
    if (newsText.trim() && !isLoading) {
      setIsLoading(true);
      onDetect(newsText);
    }
  };

  const handleKeyDown = (e) => {
    // Submit on Enter (without Shift)
    // Shift+Enter will add a new line (default behavior)
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      if (newsText.trim() && !isLoading) {
        setIsLoading(true);
        onDetect(newsText);
      }
    }
  };

  return (
    <div className="input-section">
      <h2>Analyze News Article</h2>
      <form onSubmit={handleSubmit}>
        <div className="textarea-container">
          <label htmlFor="news-text">Paste the news article text here:</label>
          <textarea
            id="news-text"
            className="textarea"
            value={newsText}
            onChange={(e) => setNewsText(e.target.value)}
            onKeyDown={handleKeyDown}
            placeholder="Enter the full text of the news article you want to verify... (Press Enter to analyze, Shift+Enter for new line)"
          />
        </div>
        <button
          type="submit"
          className="btn"
          disabled={isLoading || !newsText.trim()}
        >
          {isLoading ? (
            <>
              <span className="loading"></span>
              Analyzing...
            </>
          ) : (
            'Detect Fake News'
          )}
        </button>
      </form>
    </div>
  );
};

export default NewsInput;