import React from "react";

function Navbar() {
  return (
    <header className="nav-root">
      <div className="nav-container">
        <div className="brand">
          <span className="brand-logo">🛡️</span>
          <span className="brand-text">HateGuard</span>
        </div>
        <nav className="nav-links">
          <a href="#text" className="nav-link">Text</a>
          <a href="#audio" className="nav-link">Audio</a>
          <a href="#about" className="nav-link">About</a>
          <a href="#contact" className="nav-cta">Get Started</a>
        </nav>
      </div>
    </header>
  );
}

export default Navbar;
