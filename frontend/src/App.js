import React, { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [currentPage, setCurrentPage] = useState("home"); // home, text, audio
  const [text, setText] = useState("");
  const [audio, setAudio] = useState(null);
  const [result, setResult] = useState(null);
  const [audioResult, setAudioResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleTextSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    
    try {
      if (!text.trim()) {
        throw new Error("Please enter some text to analyze");
      }
      
      const res = await axios.post("http://localhost:8000/analyze_text", { text });
      setResult(res.data);
    } catch (err) {
      console.error("Error analyzing text:", err);
      setError(err.response?.data?.error || err.message || "Failed to analyze text");
    } finally {
      setLoading(false);
    }
  };

  const handleAudioChange = (e) => {
    setAudio(e.target.files[0]);
  };

  const handleAudioSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    
    try {
      if (!audio) {
        throw new Error("Please select an audio file");
      }
      
      const formData = new FormData();
      formData.append("file", audio);
      const res = await axios.post("http://localhost:8000/analyze_audio", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setAudioResult(res.data);
    } catch (err) {
      console.error("Error analyzing audio:", err);
      setError(err.response?.data?.error || err.message || "Failed to analyze audio");
    } finally {
      setLoading(false);
    }
  };

  const renderHomePage = () => (
    <div className="app-container">
      <div className="hero-section">
        <div className="hero-content">
          <h1 className="hero-title">Hate Guard</h1>
          <p className="hero-subtitle">Detect Toxicity in Text and Audio</p>
          <p className="hero-description">
            Fast, accurate, and privacy-conscious hate speech detection to keep your communities safe.
          </p>
          <div className="hero-buttons">
            <button 
              className="btn btn-primary" 
              onClick={() => setCurrentPage("text")}
            >
              Analyze Text
            </button>
            <button 
              className="btn btn-secondary" 
              onClick={() => setCurrentPage("audio")}
            >
              Analyze Audio
            </button>
          </div>
        </div>
      </div>

      <div className="features-section">
        <div className="container">
          <h2 className="section-title">Why HateGuard?</h2>
          <div className="features-grid">
            <div className="feature-card">
              <div className="feature-icon">⚡</div>
              <h3>Fast Analysis</h3>
              <p>Get instant results with our optimized detection algorithms</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🎯</div>
              <h3>Accurate Detection</h3>
              <p>Advanced AI models trained on diverse datasets for precise results</p>
            </div>
            <div className="feature-card">
              <div className="feature-icon">🔒</div>
              <h3>Privacy First</h3>
              <p>Your data is processed securely and never stored</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );

  const renderTextAnalysis = () => (
    <div className="analysis-page">
      <div className="page-header">
        <button className="back-btn" onClick={() => setCurrentPage("home")}>
          ← Back to Home
        </button>
        <h1>Text Analysis</h1>
      </div>

      <div className="analysis-container">
        {error && (
          <div className="error-message">
            <strong>Error:</strong> {error}
          </div>
        )}

        <div className="analysis-card">
          <h2>Enter Text to Analyze</h2>
          <form onSubmit={handleTextSubmit}>
            <textarea
              className="text-input"
              rows={6}
              value={text}
              onChange={(e) => setText(e.target.value)}
              placeholder="Enter text here to analyze for hate speech..."
            />
            <button 
              type="submit" 
              className="analyze-btn"
              disabled={loading}
            >
              {loading ? 'Analyzing...' : 'Analyze Text'}
            </button>
          </form>
        </div>

        {result && (
          <div className="result-card">
            <h3>Analysis Result</h3>
            <div className={`result-content ${result.is_hate_speech ? 'hate-detected' : 'no-hate'}`}>
              <div className="result-header">
                <span className={`result-label ${result.is_hate_speech ? 'hate' : 'clean'}`}>
                  {result.prediction}
                </span>
                <span className="confidence">
                  Confidence: {(result.confidence * 100).toFixed(1)}%
                </span>
              </div>
              <div className="result-details">
                <p><strong>Input:</strong> "{result.input}"</p>
                <p><strong>Language:</strong> {result.language}</p>
                <p><strong>Detection:</strong> {result.prediction}</p>
                <p><strong>Confidence:</strong> {(result.confidence * 100).toFixed(1)}%</p>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );

  const renderAudioAnalysis = () => (
    <div className="analysis-page">
      <div className="page-header">
        <button className="back-btn" onClick={() => setCurrentPage("home")}>
          ← Back to Home
        </button>
        <h1>Audio Analysis</h1>
      </div>

      <div className="analysis-container">
        {error && (
          <div className="error-message">
            <strong>Error:</strong> {error}
          </div>
        )}

        <div className="analysis-card">
          <h2>Upload Audio File</h2>
          <form onSubmit={handleAudioSubmit}>
            <div className="file-upload">
              <input 
                type="file" 
                accept="audio/*" 
                onChange={handleAudioChange}
                className="file-input"
                id="audio-file-input"
              />
              <div 
                className="file-info"
                onClick={() => document.getElementById('audio-file-input').click()}
                style={{ cursor: 'pointer' }}
              >
                {audio ? audio.name : "No file selected"}
              </div>
            </div>
            <button 
              type="submit" 
              className="analyze-btn"
              disabled={loading || !audio}
            >
              {loading ? 'Analyzing...' : 'Analyze Audio'}
            </button>
          </form>
        </div>

        {audioResult && (
          <div className="result-card">
            <h3>Analysis Result</h3>
            <div className={`result-content ${audioResult.is_hate_speech ? 'hate-detected' : 'no-hate'}`}>
              <div className="result-header">
                <span className={`result-label ${audioResult.is_hate_speech ? 'hate' : 'clean'}`}>
                  {audioResult.prediction}
                </span>
                <span className="confidence">
                  Confidence: {(audioResult.confidence * 100).toFixed(1)}%
                </span>
              </div>
              <div className="result-details">
                <p><strong>Transcript:</strong> "{audioResult.transcript}"</p>
                <p><strong>Language:</strong> {audioResult.language}</p>
                <p><strong>Detection:</strong> {audioResult.prediction}</p>
                <p><strong>Confidence:</strong> {(audioResult.confidence * 100).toFixed(1)}%</p>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );

  return (
    <div className="app">
      <nav className="navbar">
        <div className="nav-brand">
          <span className="nav-icon">🛡️</span>
          Hate Guard
        </div>
        <div className="nav-links">
          <button 
            className={`nav-link ${currentPage === 'text' ? 'active' : ''}`}
            onClick={() => setCurrentPage('text')}
          >
            Text Analysis
          </button>
          <button 
            className={`nav-link ${currentPage === 'audio' ? 'active' : ''}`}
            onClick={() => setCurrentPage('audio')}
          >
            Audio Analysis
          </button>
          <button 
            className="nav-link"
            onClick={() => setCurrentPage('home')}
          >
            Home
          </button>
        </div>
      </nav>

      <main>
        {currentPage === "home" && renderHomePage()}
        {currentPage === "text" && renderTextAnalysis()}
        {currentPage === "audio" && renderAudioAnalysis()}
      </main>
    </div>
  );
}

export default App;