import React from "react";

const cards = [
  {
    title: "Real-time Analysis",
    desc: "Submit text or audio and get instant insights.",
    emoji: "⚡"
  },
  {
    title: "Actionable Results",
    desc: "Clear labels and scores help you decide next steps.",
    emoji: "📊"
  },
  {
    title: "Secure & Private",
    desc: "Your data stays private and is never shared.",
    emoji: "🔐"
  }
];

function CardGrid() {
  return (
    <section className="cards-root" id="about">
      <h2 className="section-title">Why HateGuard?</h2>
      <div className="cards-grid">
        {cards.map((c) => (
          <article key={c.title} className="card">
            <div className="card-emoji" aria-hidden>{c.emoji}</div>
            <h3 className="card-title">{c.title}</h3>
            <p className="card-desc">{c.desc}</p>
          </article>
        ))}
      </div>
    </section>
  );
}

export default CardGrid;
