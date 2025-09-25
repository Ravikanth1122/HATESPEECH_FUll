import React from "react";

function Footer() {
  const year = new Date().getFullYear();
  return (
    <footer className="footer-root">
      <div className="footer-container">
        <span>© {year} HateGuard</span>
        <nav className="footer-links">
          <a href="#about">About</a>
          <a href="#contact">Contact</a>
        </nav>
      </div>
    </footer>
  );
}

export default Footer;
