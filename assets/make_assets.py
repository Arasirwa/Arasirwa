"""Builds the SVG header and project-card banners used in the profile README.

To add a project: append an entry to PROJECTS, run `python3 assets/make_assets.py`,
then copy a card cell in README.md and point it at the new banner.
"""
import random
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent
FONT = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, 'SF Mono', Menlo, Consolas, monospace"

NAME = "Arasirwa William"
ROLE = "Data Scientist · Machine Learning"
TAGLINE = "Turning messy data into models and decisions"

# (file id, title, tag, metric, metric label, gradient start, gradient end)
PROJECTS = [
    ("tweet-sentiment", "Tweet Sentiment", "NLP · TRANSFORMERS",
     "0.82", "recall on negative tweets", "#6D28D9", "#A855F7"),
    ("digital-distraction", "Digital Distraction", "STATISTICS · CLASSIFICATION",
     "0.969", "ROC AUC, early-warning model", "#0F766E", "#14B8A6"),
    ("heart-disease", "Heart Disease", "KAGGLE · ENSEMBLES",
     "0.9537", "public leaderboard ROC AUC", "#BE123C", "#F43F5E"),
    ("chicago-crashes", "Chicago Crash Causes", "MULTI-CLASS · 8 CAUSES",
     "0.466", "macro-F1, about 4× random", "#C2410C", "#F59E0B"),
    ("nyc-taxi", "NYC Taxi Trip Duration", "REGRESSION · LIGHTGBM",
     "~2 min", "median error on unseen trips", "#1D4ED8", "#3B82F6"),
    ("aviation-risk", "Aviation Accident Risk", "EDA · TABLEAU",
     "82k+", "NTSB accident records analysed", "#0E7490", "#06B6D4"),
]


def header():
    w, h = 1200, 260
    rnd = random.Random(7)
    # a small scatter with a fitted trend line, as a data motif on the right
    dots = []
    for i in range(46):
        x = 760 + i * 8.6
        y = 200 - (x - 760) * 0.33 + rnd.gauss(0, 16)
        r = rnd.choice([3, 3.5, 4, 5])
        op = rnd.choice([0.35, 0.5, 0.7])
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#A5B4FC" opacity="{op}"/>')
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#0F172A"/>
      <stop offset="1" stop-color="#312E81"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" rx="20" fill="url(#bg)"/>
  {''.join(dots)}
  <line x1="750" y1="204" x2="1160" y2="66" stroke="#F472B6" stroke-width="3" stroke-linecap="round"/>
  <text x="64" y="112" font-family="{FONT}" font-size="54" font-weight="700" fill="#FFFFFF">{escape(NAME)}</text>
  <text x="66" y="156" font-family="{MONO}" font-size="22" fill="#A5B4FC">{escape(ROLE)}</text>
  <text x="66" y="200" font-family="{FONT}" font-size="20" fill="#CBD5E1">{escape(TAGLINE)}</text>
</svg>
"""


def card(fid, title, tag, metric, label, c1, c2):
    w, h = 800, 240
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
  <defs>
    <linearGradient id="g-{fid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{c1}"/>
      <stop offset="1" stop-color="{c2}"/>
    </linearGradient>
  </defs>
  <rect width="{w}" height="{h}" rx="18" fill="url(#g-{fid})"/>
  <circle cx="{w - 40}" cy="30" r="120" fill="#FFFFFF" opacity="0.07"/>
  <circle cx="{w - 10}" cy="{h}" r="90" fill="#FFFFFF" opacity="0.06"/>
  <text x="40" y="58" font-family="{MONO}" font-size="18" letter-spacing="2" fill="#FFFFFF" opacity="0.85">{escape(tag)}</text>
  <text x="40" y="112" font-family="{FONT}" font-size="44" font-weight="700" fill="#FFFFFF">{escape(title)}</text>
  <text x="40" y="196" font-family="{FONT}" font-size="48" font-weight="800" fill="#FFFFFF">{escape(metric)}</text>
  <text x="{40 + len(metric) * 28 + 22}" y="194" font-family="{FONT}" font-size="20" fill="#FFFFFF" opacity="0.9">{escape(label)}</text>
</svg>
"""


if __name__ == "__main__":
    (OUT / "header.svg").write_text(header())
    for p in PROJECTS:
        (OUT / f"card-{p[0]}.svg").write_text(card(*p))
    print("wrote", 1 + len(PROJECTS), "SVGs to", OUT)
