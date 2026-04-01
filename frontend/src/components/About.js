import React from 'react';

const About = ({ onBack, theme }) => {
    return (
        <div className="about-page">
            <div className="about-hero">
                <h1>About This Project</h1>
                <p className="hero-subtitle">Fake News Detection using Natural Language Processing</p>
            </div>

            <div className="about-content">
                {/* Project Overview */}
                <section className="about-section">
                    <div className="section-icon">🎯</div>
                    <h2>Project Overview</h2>
                    <p>
                        This project is a <strong>Fake News Detection System</strong> that uses
                        <strong> Machine Learning (ML)</strong> and <strong>Natural Language Processing (NLP)</strong>
                        techniques to automatically classify news articles as either <em>Real</em> or <em>Fake</em>.
                        In today's digital age, misinformation spreads rapidly through social media and online platforms.
                        This application aims to help users identify potentially fake news before sharing it.
                    </p>
                </section>

                {/* How It Works */}
                <section className="about-section">
                    <div className="section-icon">⚙️</div>
                    <h2>How It Works</h2>
                    <div className="steps-container">
                        <div className="step">
                            <div className="step-number">1</div>
                            <h3>Text Input</h3>
                            <p>User enters or pastes a news article text into the input field.</p>
                        </div>
                        <div className="step">
                            <div className="step-number">2</div>
                            <h3>Text Preprocessing</h3>
                            <p>The text is cleaned by removing special characters, converting to lowercase, removing stopwords, and applying stemming using NLTK library.</p>
                        </div>
                        <div className="step">
                            <div className="step-number">3</div>
                            <h3>Feature Extraction</h3>
                            <p>TF-IDF (Term Frequency-Inverse Document Frequency) Vectorizer converts the processed text into numerical features that the ML model can understand.</p>
                        </div>
                        <div className="step">
                            <div className="step-number">4</div>
                            <h3>Classification</h3>
                            <p>The Passive Aggressive Classifier analyzes the features and predicts whether the news is Real or Fake with a confidence score.</p>
                        </div>
                    </div>
                </section>

                {/* Technologies Used */}
                <section className="about-section">
                    <div className="section-icon">💻</div>
                    <h2>Technologies Used</h2>
                    <div className="tech-grid">
                        <div className="tech-category">
                            <h3>Frontend</h3>
                            <ul>
                                <li><strong>React.js</strong> - JavaScript library for building user interfaces</li>
                                <li><strong>CSS3</strong> - Modern styling with glassmorphism effects</li>
                                <li><strong>Responsive Design</strong> - Works on all screen sizes</li>
                            </ul>
                        </div>
                        <div className="tech-category">
                            <h3>Backend</h3>
                            <ul>
                                <li><strong>Python</strong> - Primary programming language</li>
                                <li><strong>Flask</strong> - Lightweight web framework for REST API</li>
                                <li><strong>Flask-CORS</strong> - Handling cross-origin requests</li>
                            </ul>
                        </div>
                        <div className="tech-category">
                            <h3>Machine Learning & NLP</h3>
                            <ul>
                                <li><strong>Scikit-learn</strong> - ML library for classification</li>
                                <li><strong>NLTK</strong> - Natural Language Toolkit for text processing</li>
                                <li><strong>TF-IDF Vectorizer</strong> - Text to numerical features</li>
                                <li><strong>Passive Aggressive Classifier</strong> - Classification algorithm</li>
                            </ul>
                        </div>
                        <div className="tech-category">
                            <h3>Data Processing</h3>
                            <ul>
                                <li><strong>Pandas</strong> - Data manipulation</li>
                                <li><strong>NumPy</strong> - Numerical computations</li>
                                <li><strong>Joblib</strong> - Model persistence</li>
                            </ul>
                        </div>
                    </div>
                </section>

                {/* Key Features */}
                <section className="about-section">
                    <div className="section-icon">✨</div>
                    <h2>Key Features</h2>
                    <div className="features-grid">
                        <div className="feature-card">
                            <span className="feature-icon">🔍</span>
                            <h3>Real-time Detection</h3>
                            <p>Instantly analyze news articles and get results in seconds</p>
                        </div>
                        <div className="feature-card">
                            <span className="feature-icon">📊</span>
                            <h3>Confidence Score</h3>
                            <p>See how confident the model is in its prediction</p>
                        </div>
                        <div className="feature-card">
                            <span className="feature-icon">🎨</span>
                            <h3>Modern UI</h3>
                            <p>Beautiful dark/light mode with glassmorphism design</p>
                        </div>
                        <div className="feature-card">
                            <span className="feature-icon">📚</span>
                            <h3>Training Dashboard</h3>
                            <p>Admin panel to add training data and retrain the model</p>
                        </div>
                        <div className="feature-card">
                            <span className="feature-icon">🔄</span>
                            <h3>Continuous Learning</h3>
                            <p>Model can be retrained with new examples to improve accuracy</p>
                        </div>
                        <div className="feature-card">
                            <span className="feature-icon">📱</span>
                            <h3>Responsive</h3>
                            <p>Works seamlessly on desktop, tablet, and mobile devices</p>
                        </div>
                    </div>
                </section>

                {/* ML Algorithm Explanation */}
                <section className="about-section">
                    <div className="section-icon">🧠</div>
                    <h2>Understanding the Algorithm</h2>
                    <div className="algorithm-explanation">
                        <h3>Passive Aggressive Classifier</h3>
                        <p>
                            The Passive Aggressive Classifier is an online learning algorithm that is particularly
                            effective for large-scale text classification. It works by:
                        </p>
                        <ul>
                            <li><strong>Passive:</strong> If the prediction is correct, the model doesn't change</li>
                            <li><strong>Aggressive:</strong> If the prediction is wrong, the model aggressively updates to correct the mistake</li>
                        </ul>
                        <p>
                            This makes it efficient for scenarios where new data comes in continuously,
                            allowing the model to adapt and improve over time.
                        </p>

                        <h3>TF-IDF Vectorization</h3>
                        <p>
                            TF-IDF stands for <em>Term Frequency - Inverse Document Frequency</em>. It converts text into
                            numerical vectors by:
                        </p>
                        <ul>
                            <li><strong>Term Frequency (TF):</strong> How often a word appears in a document</li>
                            <li><strong>Inverse Document Frequency (IDF):</strong> How unique or rare a word is across all documents</li>
                        </ul>
                        <p>
                            This helps identify important words that distinguish fake news from real news.
                        </p>
                    </div>
                </section>

                {/* Sample Queries */}
                <section id="sample-queries-section" className="about-section">
                    <div className="section-icon">🧪</div>
                    <h2>Try These Sample Queries</h2>
                    <p>Test the model with these sample news statements:</p>

                    <div className="sample-queries">
                        <div className="query-category real">
                            <h3>✅ Real News Examples</h3>
                            <ul>
                                <li>Scientists develop new cancer treatment showing promising results</li>
                                <li>Stock market reaches new high amid economic growth</li>
                                <li>NASA launches satellite to study climate patterns</li>
                                <li>Electric vehicle sales increase significantly this year</li>
                                <li>Researchers find link between exercise and mental health</li>
                            </ul>
                        </div>

                        <div className="query-category fake">
                            <h3>⚠️ Fake News Examples</h3>
                            <ul>
                                <li>Aliens have landed and are meeting with government officials</li>
                                <li>Drinking bleach can cure diseases</li>
                                <li>Scientists prove Earth is flat</li>
                                <li>Vaccines contain microchips for mind control</li>
                                <li>5G towers cause birds to explode</li>
                                <li>Moon landing was faked in Hollywood</li>
                                <li>Eating only candy improves health</li>
                            </ul>
                        </div>
                    </div>
                </section>

                {/* Project Credits */}
                <section className="about-section credits-section">
                    <div className="section-icon">👩‍💻</div>
                    <h2>Project Credits</h2>
                    <div className="credits-card">
                        <div className="credits-avatar">SC</div>
                        <div className="credits-info">
                            <h3>Shruti Chawla</h3>
                            <p className="roll-number">Roll Number: 23BCA10625</p>
                            <p className="course-info">
                                Bachelor of Computer Applications (BCA)<br />
                                Chandigarh University
                            </p>
                            <div className="project-badge">
                                <span>🎓 Major Project</span>
                            </div>
                            <p className="credits-note">
                                This project has been developed as a Major Project for the Bachelor of Computer Applications
                                (BCA) program, demonstrating the practical application of Machine Learning and Natural
                                Language Processing concepts in solving real-world problems.
                            </p>
                        </div>
                    </div>
                </section>
            </div>

            <div className="about-footer">
                <button className="btn" onClick={onBack}>
                    ← Back to Detector
                </button>
            </div>
        </div>
    );
};

export default About;
