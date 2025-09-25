import React from "react";

function Hero() {
  return (
    <section className="hero-root">
      <div className="hero-content">
        <h1 className="hero-title">Detect Toxicity in Text and Audio</h1>
        <p className="hero-subtitle">Fast, accurate, and privacy-conscious hate speech detection to keep your communities safe.</p>
        <a href="#text" className="btn btn-primary">Analyze Now</a>
      </div>
      <div className="hero-glow" aria-hidden="true" />
    </section>
  );
}

export default Hero;
