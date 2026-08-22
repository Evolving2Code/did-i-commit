#!/usr/bin/env python3
"""Generate terminal demo card SVGs for the README."""

from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

FONT = "ui-monospace, 'SF Mono', Menlo, Monaco, Consolas, monospace"
HEADER_BG = "#2b2b2b"
BODY_BG = "#0a0a0a"
FRAME_STROKE = "#404040"
TITLE_COLOR = "#9a9a9a"
ARROW_COLOR = "#3fb950"
FOLDER_COLOR = "#56d4dd"
CMD_COLOR = "#e6e6e6"
DIM_COLOR = "#6e7681"

DEMOS = [
    {
        "file": "demo-clean",
        "title": "dev@macbook:~/my-app",
        "folder": "my-app",
        "output": "Fully committed. Suspiciously responsible of you.",
        "color": "#3fb950",
        "hint": "exit 0",
        "label": "clean",
    },
    {
        "file": "demo-day",
        "title": "dev@macbook:~/my-app",
        "folder": "my-app",
        "output": "It's been a day. Your laptop could die right now.",
        "color": "#d29922",
        "hint": "exit 1 · 12 hours dirty",
        "label": "12h dirty",
    },
    {
        "file": "demo-friday",
        "title": "dev@macbook:~/my-app",
        "folder": "my-app",
        "output": "It's Friday. Sir. Commit.",
        "color": "#f85149",
        "hint": "exit 1 · Friday override",
        "label": "friday",
    },
]

WIDTH = 560
HEIGHT = 210
HEADER = 38
RADIUS = 10


def escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace('"', "&quot;")
    )


def render_demo(demo: dict) -> str:
    title = escape(demo["title"])
    folder = escape(demo["folder"])
    output = escape(demo["output"])
    color = demo["color"]
    hint = escape(demo["hint"])
    label = escape(demo["label"])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}" role="img" aria-label="did-i-commit demo: {label}">
  <defs>
    <clipPath id="clip">
      <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="{RADIUS}"/>
    </clipPath>
    <filter id="shadow" x="-8%" y="-8%" width="116%" height="120%">
      <feDropShadow dx="0" dy="6" stdDeviation="10" flood-color="#000000" flood-opacity="0.45"/>
    </filter>
  </defs>

  <g filter="url(#shadow)">
    <rect x="1" y="1" width="{WIDTH - 2}" height="{HEIGHT - 2}" rx="{RADIUS}" fill="{BODY_BG}" stroke="{FRAME_STROKE}" stroke-width="1.5"/>
    <g clip-path="url(#clip)">
      <rect x="0" y="0" width="{WIDTH}" height="{HEADER}" fill="{HEADER_BG}"/>
      <circle cx="20" cy="19" r="6" fill="#ff5f57"/>
      <circle cx="40" cy="19" r="6" fill="#febc2e"/>
      <circle cx="60" cy="19" r="6" fill="#28c840"/>
      <text x="{WIDTH // 2}" y="24" text-anchor="middle" font-family="{FONT}" font-size="11" fill="{TITLE_COLOR}">{title}</text>

      <rect x="0" y="{HEADER}" width="{WIDTH}" height="{HEIGHT - HEADER}" fill="{BODY_BG}"/>

      <!-- prompt arrow -->
      <polygon points="14,70 26,78 14,86" fill="{ARROW_COLOR}"/>
      <text y="83" font-family="{FONT}" font-size="15" font-weight="700">
        <tspan x="34" fill="{FOLDER_COLOR}">{folder}</tspan>
        <tspan dx="12" fill="{CMD_COLOR}" font-weight="400">did-i-commit</tspan>
      </text>

      <!-- output -->
      <text x="22" y="118" font-family="{FONT}" font-size="14" fill="{color}" font-weight="600">{output}</text>

      <!-- meta -->
      <text x="22" y="148" font-family="{FONT}" font-size="11" fill="{DIM_COLOR}"># {hint}</text>

      <!-- cursor -->
      <rect x="22" y="168" width="10" height="16" rx="1" fill="#bc8cff" opacity="0.85"/>
    </g>
  </g>
</svg>
"""


def main() -> None:
    ASSETS.mkdir(parents=True, exist_ok=True)
    for demo in DEMOS:
        svg = render_demo(demo)
        svg_path = ASSETS / f"{demo['file']}.svg"
        svg_path.write_text(svg, encoding="utf-8")
        print(f"wrote {svg_path}")

    try:
        import cairosvg

        for demo in DEMOS:
            cairosvg.svg2png(
                url=str(ASSETS / f"{demo['file']}.svg"),
                write_to=str(ASSETS / f"{demo['file']}.png"),
                output_width=1120,
            )
            print(f"wrote {ASSETS / demo['file']}.png")
    except ImportError:
        print("cairosvg not installed; PNGs skipped")


if __name__ == "__main__":
    main()
