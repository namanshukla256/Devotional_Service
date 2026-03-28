from __future__ import annotations

from collections.abc import Sequence
from html import escape

APP_STYLE = """
<style>
:root {
  --bg: #f7efde;
  --panel: #fffaf1;
  --panel-strong: #fff3dc;
  --line: #e2c793;
  --text: #24170d;
  --muted: #6d5a47;
  --accent: #c96f16;
  --accent-strong: #8b0000;
  --ok: #2d6a4f;
  --warn: #995d00;
  --danger: #8f1d1d;
  --shadow: 0 18px 44px rgba(85, 47, 0, 0.09);
}
* { box-sizing: border-box; }
body {
  margin: 0;
  font-family: ui-sans-serif, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  background:
    radial-gradient(circle at top right, rgba(255, 153, 51, 0.16), transparent 30%),
    radial-gradient(circle at top left, rgba(139, 0, 0, 0.08), transparent 22%),
    var(--bg);
  color: var(--text);
}
a { color: inherit; text-decoration: none; }
.shell { max-width: 1240px; margin: 0 auto; padding: 32px 20px 56px; }
.masthead {
  display: flex;
  justify-content: space-between;
  gap: 16px;
  align-items: flex-end;
  margin-bottom: 24px;
}
.eyebrow {
  margin: 0 0 6px;
  text-transform: uppercase;
  letter-spacing: 0.12em;
  font-size: 12px;
  color: var(--accent);
  font-weight: 700;
}
h1, h2, h3 {
  margin: 0;
  font-family: ui-serif, Georgia, serif;
  letter-spacing: -0.02em;
}
h1 { font-size: clamp(2rem, 5vw, 3.2rem); }
h2 { font-size: 1.35rem; margin-bottom: 12px; }
h3 { font-size: 1rem; margin-bottom: 8px; }
p { margin: 0; color: var(--muted); line-height: 1.5; }
.nav {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin: 0 0 26px;
}
.nav a {
  padding: 10px 14px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: rgba(255, 255, 255, 0.62);
  color: var(--muted);
  font-weight: 600;
}
.nav a.active {
  background: linear-gradient(135deg, #ffedd2, #ffe0b3);
  color: var(--accent-strong);
  border-color: rgba(201, 111, 22, 0.4);
}
.hero {
  background: linear-gradient(135deg, rgba(255, 250, 241, 0.96), rgba(255, 239, 214, 0.96));
  border: 1px solid rgba(201, 111, 22, 0.18);
  border-radius: 24px;
  padding: 22px 22px 20px;
  box-shadow: var(--shadow);
  margin-bottom: 20px;
}
.hero-copy {
  display: flex;
  justify-content: space-between;
  gap: 18px;
  align-items: flex-start;
}
.hero-note {
  min-width: 220px;
  padding: 14px;
  border-radius: 18px;
  background: rgba(255, 255, 255, 0.72);
  border: 1px solid rgba(201, 111, 22, 0.18);
}
.grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 16px;
  margin-bottom: 20px;
}
.panel-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
  gap: 16px;
}
.card, .panel {
  background: rgba(255, 250, 241, 0.88);
  border: 1px solid rgba(201, 111, 22, 0.16);
  border-radius: 22px;
  padding: 18px;
  box-shadow: var(--shadow);
}
.metric-value {
  margin: 8px 0 4px;
  font-size: 2rem;
  line-height: 1;
  font-weight: 800;
  color: var(--accent-strong);
}
.meta {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 10px 0 0;
}
.badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 10px;
  border-radius: 999px;
  font-size: 12px;
  font-weight: 700;
  border: 1px solid transparent;
}
.badge.default { background: #f3e4c4; color: #6e4918; }
.badge.ok { background: #dcefe3; color: var(--ok); }
.badge.warn { background: #f8e6c3; color: var(--warn); }
.badge.danger { background: #f7d7d7; color: var(--danger); }
.filters {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 12px;
  margin: 14px 0 18px;
}
.filters label {
  display: flex;
  flex-direction: column;
  gap: 6px;
  font-size: 13px;
  color: var(--muted);
  font-weight: 700;
}
.filters input,
.filters select {
  width: 100%;
  border: 1px solid var(--line);
  border-radius: 14px;
  padding: 10px 12px;
  font: inherit;
  color: var(--text);
  background: #fffdf9;
}
.filters button {
  margin-top: auto;
  border: none;
  border-radius: 14px;
  padding: 11px 14px;
  background: linear-gradient(135deg, #c96f16, #8b0000);
  color: white;
  font: inherit;
  font-weight: 700;
  cursor: pointer;
}
.stack { display: grid; gap: 12px; }
.list-card {
  border: 1px solid rgba(201, 111, 22, 0.16);
  border-radius: 18px;
  padding: 14px;
  background: rgba(255, 255, 255, 0.62);
}
.list-card h3 { margin-bottom: 6px; }
.list-card p.body {
  color: var(--text);
  white-space: pre-wrap;
}
.list-card details {
  margin-top: 10px;
  border-top: 1px dashed rgba(201, 111, 22, 0.28);
  padding-top: 10px;
}
.list-card summary {
  cursor: pointer;
  color: var(--accent-strong);
  font-weight: 700;
}
.split {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 16px;
}
.muted { color: var(--muted); }
.small { font-size: 13px; }
.actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 10px;
}
.action-chip {
  padding: 6px 10px;
  border-radius: 999px;
  border: 1px solid rgba(201, 111, 22, 0.22);
  background: rgba(255, 243, 220, 0.85);
  color: var(--accent-strong);
  font-size: 12px;
  font-weight: 700;
}
.link-list {
  display: grid;
  gap: 10px;
  margin-top: 14px;
}
.link-list a {
  display: flex;
  justify-content: space-between;
  gap: 12px;
  padding: 12px 14px;
  border-radius: 16px;
  border: 1px solid rgba(201, 111, 22, 0.16);
  background: rgba(255, 255, 255, 0.72);
}
.empty {
  padding: 22px;
  border-radius: 18px;
  border: 1px dashed rgba(201, 111, 22, 0.3);
  background: rgba(255, 255, 255, 0.55);
  color: var(--muted);
}
code {
  padding: 2px 6px;
  border-radius: 8px;
  background: #f3e6cf;
  color: var(--accent-strong);
}
@media (max-width: 760px) {
  .masthead, .hero-copy {
    flex-direction: column;
    align-items: flex-start;
  }
  .shell { padding: 24px 16px 44px; }
}
</style>
"""


def render_page(*, title: str, subtitle: str, active_nav: str, content: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{escape(title)}</title>
  {APP_STYLE}
</head>
<body>
  <div class="shell">
    <header class="masthead">
      <div>
        <p class="eyebrow">Devotional Internal Ops</p>
        <h1>{escape(title)}</h1>
        <p>{escape(subtitle)}</p>
      </div>
      <div class="hero-note">
        <h3>Purpose</h3>
        <p class="small">Review grounded answers, inspect delivery issues, and keep channel copy aligned across WhatsApp and phone.</p>
      </div>
    </header>
    {render_nav(active_nav)}
    {content}
  </div>
</body>
</html>"""


def render_nav(active_nav: str) -> str:
    items = (
        ("dashboard", "/internal/ui", "Dashboard"),
        ("review", "/internal/ui/review", "Guru Review"),
        ("failures", "/internal/ui/failures", "Reminder Failures"),
        ("content", "/internal/ui/content", "Content Sources"),
        ("channels", "/internal/ui/channels", "Channel Library"),
    )
    links = []
    for nav_id, href, label in items:
        class_name = "active" if active_nav == nav_id else ""
        links.append(f"<a class='{class_name}' href='{href}'>{escape(label)}</a>")
    return f"<nav class='nav'>{''.join(links)}</nav>"


def badge(label: str, tone: str = "default") -> str:
    return f"<span class='badge {escape(tone)}'>{escape(label)}</span>"


def metric_card(*, title: str, value: str, hint: str, href: str, tone: str = "default") -> str:
    return f"""
    <a class="card" href="{escape(href)}">
      {badge(title, tone)}
      <div class="metric-value">{escape(value)}</div>
      <p>{escape(hint)}</p>
    </a>
    """


def panel(title: str, body: str, description: str | None = None) -> str:
    description_html = f"<p>{escape(description)}</p>" if description else ""
    return f"""
    <section class="panel">
      <h2>{escape(title)}</h2>
      {description_html}
      {body}
    </section>
    """


def detail_row(label: str, value: str) -> str:
    return f"<p class='small'><strong>{escape(label)}:</strong> {escape(value)}</p>"


def action_chips(labels: Sequence[str]) -> str:
    if not labels:
        return ""
    chips = "".join(f"<span class='action-chip'>{escape(label)}</span>" for label in labels)
    return f"<div class='actions'>{chips}</div>"


def empty_state(message: str) -> str:
    return f"<div class='empty'>{escape(message)}</div>"


def join_html(items: Sequence[str]) -> str:
    return "".join(items)
