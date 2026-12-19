"""Builds the vintage-paper SVGs used in the profile README.

Edit the text in CONTENT below, then run:  python3 assets/make_assets.py
"""
import random
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).parent

# ── content ────────────────────────────────────────────────────────────────
NAME = "Arasirwa William"
ROLE = "DATA SCIENTIST · MACHINE LEARNING"
TAGLINE = "Finding the signal, then explaining it plainly."

ABOUT = (
    "Data scientist working across the full analysis workflow: cleaning messy data, "
    "engineering features, building and tuning models, and explaining the results to the "
    "people who need them. Lately that has meant classification on large, imbalanced "
    "datasets and predictive modelling for sports performance."
)

PROJECTS = [  # (file id, title, stamp, description, tools)
    ("01", "Athlete360", "PREDICTION",
     "Performance and injury-risk prediction for athletes, with K-Means profiling to group similar players.",
     "LightGBM · Optuna · K-Means"),
    ("02", "Chicago Crash Causes", "CLASSIFICATION",
     "Multi-class classifier on 1.7M+ crash records. SMOTE for class imbalance, 89% accuracy.",
     "Random Forest · SMOTE · pandas"),
    ("03", "NYC Taxi Trip Duration", "REGRESSION",
     "Predicting ride duration from trip and location features.",
     "scikit-learn · pandas"),
    ("04", "Aviation Risk Analysis", "ANALYSIS",
     "Risk analysis of aviation data, turned into business-facing recommendations.",
     "pandas · Matplotlib"),
    ("05", "Movie Studio Analysis", "SQL",
     "SQL analysis of film data to guide a movie studio's decisions.",
     "SQL · pandas"),
]

TOOLKIT = [
    ("analysis", "Python · SQL · pandas · NumPy · Jupyter"),
    ("modelling", "scikit-learn · LightGBM · Optuna · K-Means · SMOTE"),
    ("visuals", "Matplotlib"),
]

ALSO = ("P.S.  I also build full-stack apps (React, Next.js, Django, Node), so a model "
        "can leave the notebook and become a working product when needed.")

TERMINAL = [  # (text, colour key)
    ("ARASIRWA-OS 1.0    MEMORY OK    READY.", "dim"),
    ("", ""),
    ("> run chicago_crash.train(model='random_forest')", "cmd"),
    ("    records loaded ........ 1,700,000+", "out"),
    ("    imbalance fix ......... SMOTE", "out"),
    ("    accuracy .............. 0.89", "hi"),
    ("", ""),
    ("> run athlete360.tune(model='lightgbm', search='optuna')", "cmd"),
    ("    athlete segments ...... k-means", "out"),
    ("    status ................ complete", "hi"),
]

# ── palette & fonts ─────────────────────────────────────────────────────────
PAPER = "#EEE1C1"
INK = "#2A231B"
FADED = "#6A5C48"
RED = "#9E3424"
SERIF = "Georgia, 'Times New Roman', serif"
MONO = "'Courier New', Courier, monospace"


def defs(seed):
    return f"""
  <defs>
    <filter id="grain" x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="3" seed="{seed}" result="n"/>
      <feColorMatrix in="n" type="matrix" values="0 0 0 0 0.42  0 0 0 0 0.33  0 0 0 0 0.2  0 0 0 0.16 0" result="g"/>
      <feBlend in="SourceGraphic" in2="g" mode="multiply"/>
    </filter>
    <filter id="ink" x="-2%" y="-10%" width="104%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.7" numOctaves="2" seed="{seed + 3}" result="t"/>
      <feDisplacementMap in="SourceGraphic" in2="t" scale="1.6" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
    <filter id="blur6"><feGaussianBlur stdDeviation="6"/></filter>
    <radialGradient id="age" cx="50%" cy="45%" r="80%">
      <stop offset="55%" stop-color="#5a3d18" stop-opacity="0"/>
      <stop offset="100%" stop-color="#5a3d18" stop-opacity="0.32"/>
    </radialGradient>
  </defs>"""


def foxing(w, h, seed, n=7):
    rnd = random.Random(seed)
    spots = []
    for _ in range(n):
        x, y = rnd.uniform(20, w - 20), rnd.uniform(10, h - 10)
        r, o = rnd.uniform(3, 14), rnd.uniform(0.08, 0.2)
        spots.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="#8a5a22" opacity="{o:.2f}" filter="url(#blur6)"/>')
    return "\n  ".join(spots)


def sheet(w, h, seed, body, label, frame=True, paper=PAPER):
    frame_svg = (f'<rect x="10" y="10" width="{w-20}" height="{h-20}" fill="none" stroke="{INK}" stroke-width="1.8"/>\n'
                 f'  <rect x="16" y="16" width="{w-32}" height="{h-32}" fill="none" stroke="{INK}" stroke-width="0.7"/>') if frame else ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">{defs(seed)}
  <rect width="{w}" height="{h}" fill="{paper}" filter="url(#grain)"/>
  {foxing(w, h, seed)}
  <rect width="{w}" height="{h}" fill="url(#age)"/>
  {frame_svg}
  <g filter="url(#ink)">
{body}
  </g>
</svg>
"""


def text(x, y, s, size, font=SERIF, fill=INK, extra=""):
    return f'    <text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{fill}" {extra}>{escape(s)}</text>'


def ornament(cx, y, half):
    """A rule with a small diamond in the middle."""
    return (f'    <line x1="{cx-half}" y1="{y}" x2="{cx-12}" y2="{y}" stroke="{INK}" stroke-width="1"/>\n'
            f'    <path d="M{cx-8} {y} L{cx} {y-6} L{cx+8} {y} L{cx} {y+6} Z" fill="{INK}"/>\n'
            f'    <line x1="{cx+12}" y1="{y}" x2="{cx+half}" y2="{y}" stroke="{INK}" stroke-width="1"/>')


def write(name, svg):
    (OUT / name).write_text(svg)
    print("wrote", name)


# ── pieces ─────────────────────────────────────────────────────────────────
def header():
    pts = [(22, 168), (40, 150), (58, 160), (78, 138), (95, 146), (112, 122), (130, 130), (148, 104),
           (166, 112), (184, 92), (204, 98), (222, 74), (240, 82), (258, 58), (278, 66), (298, 40)]
    circles = "".join(f'<circle cx="{x}" cy="{y}" r="4"/>' for x, y in pts)
    ticks = "".join(f'<line x1="{x}" y1="190" x2="{x}" y2="196"/>' for x in (66, 132, 198, 264))
    ticks += "".join(f'<line x1="-6" y1="{y}" x2="0" y2="{y}"/>' for y in (152, 114, 76, 38))
    body = "\n".join([
        text(64, 74, "FIELD NOTES  ·  VOL. 01", 15, MONO, FADED, 'letter-spacing="3"'),
        text(62, 158, NAME, 70),
        f'    <line x1="64" y1="186" x2="650" y2="186" stroke="{INK}" stroke-width="1.2"/>',
        text(64, 222, ROLE, 20, MONO, INK, 'letter-spacing="2"'),
        text(64, 254, TAGLINE, 18, SERIF, FADED, 'font-style="italic"'),
        f'''    <g transform="translate(800,62)" stroke="{INK}">
      <line x1="0" y1="190" x2="330" y2="190" stroke-width="1.4"/>
      <line x1="0" y1="190" x2="0" y2="0" stroke-width="1.4"/>
      <g stroke-width="1">{ticks}</g>
      <g fill="none" stroke-width="1.3">{circles}</g>
      <line x1="10" y1="172" x2="312" y2="36" stroke="{RED}" stroke-width="2"/>
    </g>''',
        text(1050, 86, "ŷ = βx + ε", 13, MONO, RED),
        text(800, 278, "FIG. 1", 12, MONO, FADED, 'letter-spacing="1"'),
    ])
    write("header.svg", sheet(1200, 320, 7, body, f"{NAME}, data scientist"))


def section(slug, numeral, title):
    body = "\n".join([
        ornament(600, 30, 300),
        text(600, 70, f"{numeral}.  {title.upper()}", 24, SERIF, INK, 'text-anchor="middle" letter-spacing="6"'),
    ])
    write(f"section-{slug}.svg", sheet(1200, 96, sum(map(ord, slug)) % 50 + 11, body, title, frame=False))


def about():
    first, rest = ABOUT[0], ABOUT[1:]
    lines = textwrap.wrap(rest, 94)[:3]
    used = " ".join(lines)
    lines += textwrap.wrap(rest[len(used):].strip(), 110)
    out = [text(56, 118, first, 92, SERIF, RED)]
    y = 64
    for i, ln in enumerate(lines):
        x = 124 if i < 3 else 56
        out.append(text(x, y, ln, 22))
        y += 34
    h = y + 24
    write("about.svg", sheet(1200, h, 21, "\n".join(out), "About"))


def terminal():
    w, h = 1200, 420
    colours = {"dim": "#C98A1A", "cmd": "#FFC14D", "out": "#E8A53A", "hi": "#FFE29A"}
    rows, y, t = [], 90, 0.3
    for s, key in TERMINAL:
        if s:
            rows.append(f'<text xml:space="preserve" x="112" y="{y}" font-family="{MONO}" font-size="21" fill="{colours[key]}">{escape(s)}</text>')
            t += 0.45
        y += 25
    cursor_y = y
    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Terminal showing model results">{defs(31)}
  <defs>
    <pattern id="scan" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="2" fill="#000" opacity="0.28"/></pattern>
    <radialGradient id="glass" cx="50%" cy="45%" r="70%"><stop offset="0%" stop-color="#2a1a08"/><stop offset="100%" stop-color="#0d0804"/></radialGradient>
    <radialGradient id="glare" cx="30%" cy="20%" r="60%"><stop offset="0%" stop-color="#fff" stop-opacity="0.07"/><stop offset="100%" stop-color="#fff" stop-opacity="0"/></radialGradient>
    <filter id="glow" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="2.2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  </defs>
  <rect width="{w}" height="{h}" fill="{PAPER}" filter="url(#grain)"/>
  {foxing(w, h, 31, 5)}
  <rect width="{w}" height="{h}" fill="url(#age)"/>
  <!-- monitor bezel -->
  <rect x="40" y="22" width="1120" height="376" rx="26" fill="#CDBB94" stroke="{INK}" stroke-width="1.6"/>
  <rect x="40" y="22" width="1120" height="376" rx="26" fill="#000" opacity="0.04" filter="url(#grain)"/>
  <rect x="70" y="44" width="1060" height="316" rx="34" fill="url(#glass)" stroke="#3a2c18" stroke-width="4"/>
  <g filter="url(#glow)">
    {chr(10).join('    ' + r for r in rows)}
    <rect x="112" y="{cursor_y - 18}" width="12" height="22" fill="#FFC14D"><animate attributeName="visibility" values="visible;hidden" dur="1s" repeatCount="indefinite"/></rect>
  </g>
  <rect x="70" y="44" width="1060" height="316" rx="34" fill="url(#scan)"/>
  <rect x="70" y="44" width="1060" height="316" rx="34" fill="url(#glare)"/>
  <circle cx="1118" cy="379" r="5" fill="#9E3424"/>
  <text x="80" y="384" font-family="{MONO}" font-size="12" letter-spacing="3" fill="{FADED}">MODEL-80 DISPLAY</text>
</svg>
"""
    write("terminal.svg", svg)


def card(pid, title, stamp, desc, tools):
    w, h = 580, 300
    seed = int(pid) * 5 + 40
    lines = textwrap.wrap(desc, 56)
    out = [
        text(40, 62, f"No. {pid}", 15, MONO, FADED, 'letter-spacing="2"'),
        text(40, 110, title, 32),
        f'    <line x1="40" y1="130" x2="{w-40}" y2="130" stroke="{INK}" stroke-width="1"/>',
    ]
    y = 166
    for ln in lines[:3]:
        out.append(text(40, y, ln, 19))
        y += 28
    out.append(text(40, h - 46, tools, 15, MONO, FADED))
    out.append(text(w - 40, h - 46, "READ →", 15, MONO, RED, 'text-anchor="end" letter-spacing="2"'))
    sw = len(stamp) * 11 + 28
    out.append(f'''    <g transform="translate({w-48-sw},40) rotate(-5 {sw/2} 16)" opacity="0.85">
      <rect width="{sw}" height="32" fill="none" stroke="{RED}" stroke-width="2"/>
      <text x="{sw/2}" y="22" text-anchor="middle" font-family="{MONO}" font-size="15" font-weight="bold" letter-spacing="1" fill="{RED}">{stamp}</text>
    </g>''')
    write(f"card-{pid}.svg", sheet(w, h, seed, "\n".join(out), title))


def toolkit():
    w, h = 1200, 70 + 46 * len(TOOLKIT) + 6
    rules = "\n".join(f'    <line x1="20" y1="{y}" x2="{w-20}" y2="{y}" stroke="#7f9bb5" stroke-width="0.8" opacity="0.55"/>'
                      for y in range(78, h - 10, 46))
    out = [rules,
           f'    <line x1="20" y1="44" x2="{w-20}" y2="44" stroke="{RED}" stroke-width="1" opacity="0.6"/>',
           f'    <line x1="230" y1="20" x2="230" y2="{h-20}" stroke="{RED}" stroke-width="1" opacity="0.6"/>',
           text(48, 36, "INDEX CARD", 13, MONO, FADED, 'letter-spacing="3"')]
    y = 70
    for k, v in TOOLKIT:
        out.append(text(48, y, k, 20, MONO, FADED))
        out.append(text(256, y, v, 21, MONO))
        y += 46
    write("toolkit.svg", sheet(w, h, 61, "\n".join(out), "Toolkit", frame=False, paper="#F3EAD3"))


def also():
    lines = textwrap.wrap(ALSO, 88)
    out, y = [], 56
    for ln in lines:
        out.append(text(48, y, ln, 19, MONO))
        y += 30
    write("also.svg", sheet(1200, y + 14, 71, "\n".join(out), "Also", frame=False, paper="#F1E6CB"))


def footer():
    body = "\n".join([ornament(600, 34, 220),
                      text(600, 74, "— FIN —", 18, SERIF, FADED, 'text-anchor="middle" letter-spacing="8" font-style="italic"')])
    write("footer.svg", sheet(1200, 96, 81, body, "End", frame=False))


if __name__ == "__main__":
    header()
    about()
    terminal()
    for numeral, (slug, title) in zip(["I", "II", "III", "IV"],
                                      [("about", "About"), ("work", "Selected Work"),
                                       ("toolkit", "Toolkit"), ("also", "Also")]):
        section(slug, numeral, title)
    for p in PROJECTS:
        card(*p)
    toolkit()
    also()
    footer()
