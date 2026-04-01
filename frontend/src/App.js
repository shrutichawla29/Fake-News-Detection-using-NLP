import React, { useState, useEffect } from 'react';
import Header from './components/Header';
import NewsInput from './components/NewsInput';
import ResultCard from './components/ResultCard';
import Footer from './components/Footer';
import About from './components/About';
import './App.css';

const App = () => {
  const [result, setResult] = useState(null);
  const [newsText, setNewsText] = useState('');
  const [showAbout, setShowAbout] = useState(false);
  const [theme, setTheme] = useState(() => {
    const savedTheme = localStorage.getItem('theme');
    if (!savedTheme) {
      return window.matchMedia('(prefers-color-scheme: light)').matches ? 'light' : 'dark';
    }
    return savedTheme;
  });

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
  }, [theme]);

  const toggleTheme = () => {
    setTheme(prevTheme => prevTheme === 'dark' ? 'light' : 'dark');
  };

  const handleDetect = async (text) => {
    try {
      const response = await fetch('http://localhost:5001/predict', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ text }),
      });

      const data = await response.json();

      if (data.error) {
        alert(`Error: ${data.error}`);
        return;
      }

      setResult(data);
      setNewsText(text);
    } catch (error) {
      console.error('Error:', error);
      alert('An error occurred while analyzing the news. Please try again.');
    }
  };

  const handleReset = () => {
    setResult(null);
    setNewsText('');
  };

  const handleAboutClick = () => {
    setShowAbout(true);
  };

  const handleBackFromAbout = () => {
    setShowAbout(false);
  };

  const handleSampleClick = () => {
    setShowAbout(true);
    // Wait for render/animation
    setTimeout(() => {
      const element = document.getElementById('sample-queries-section');
      if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
      }
    }, 100);
  };

  return (
    <div className="App">
      <Header
        theme={theme}
        onThemeToggle={toggleTheme}
        onAboutClick={handleAboutClick}
        onSampleClick={handleSampleClick}
        showAbout={showAbout}
      />
      <div className="container">
        <div className="main-content">
          {showAbout ? (
            <About onBack={handleBackFromAbout} theme={theme} />
          ) : (
            <>
              <div className="app-title">
                <h1>Fake News Detection System</h1>
                <p>Enter a news article to determine if it's real or fake using NLP techniques</p>
              </div>

              {!result ? (
                <NewsInput onDetect={handleDetect} />
              ) : (
                <ResultCard
                  result={result}
                  newsText={newsText}
                  onReset={handleReset}
                />
              )}
            </>
          )}
        </div>
      </div>
      <Footer />
    </div>
  );
};

export default App;