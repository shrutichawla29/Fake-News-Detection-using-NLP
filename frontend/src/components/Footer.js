import React from 'react';

const Footer = () => {
  const currentYear = new Date().getFullYear();

  return (
    <footer className="footer">
      <div className="container">
        <div className="footer-content">
          <div className="footer-brand">
            <span className="footer-logo">🔍</span>
            <span className="footer-title">Fake News Detector</span>
          </div>
          <div className="footer-tech">
            <span className="tech-badge">React</span>
            <span className="tech-badge">Flask</span>
            <span className="tech-badge">ML</span>
            <span className="tech-badge">NLP</span>
          </div>
          <div className="footer-credits">
            <p className="designed-by">
              Designed & Developed by <strong>Shruti Chawla</strong>
            </p>
            <p className="copyright">
              © {currentYear} All Rights Reserved
            </p>
          </div>
        </div>
      </div>
    </footer>
  );
};

export default Footer;