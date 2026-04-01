import React from 'react';
import ThemeToggle from './ThemeToggle';

const Header = ({ theme, onThemeToggle, onAboutClick, onSampleClick, showAbout }) => {
  return (
    <header>
      <div className="container">
        <div className="header-content">
          <div className="logo">
            <div className="logo-icon">🔍</div>
            <div className="logo-text">Fake News Detector</div>
          </div>
          <div className="header-right">
            <nav className="header-nav">
              <button className="nav-link" onClick={onSampleClick}>
                Sample Data
              </button>
              {!showAbout && (
                <button className="nav-link" onClick={onAboutClick}>
                  About
                </button>
              )}
            </nav>
            <ThemeToggle theme={theme} onToggle={onThemeToggle} />
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;