"""Generate EXP-001 assets with Pillow (python -m pip install Pillow)."""
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw

OUT = Path(__file__).resolve().parents[1] / "assets"
WIDTH, HEIGHT = 240, 144
CX, CY, ORBIT = 120, 72, 52
FRAMES, FRAME_MS = 60, 60
DURATION = f"{FRAMES * FRAME_MS / 1000:g}s"
BG, TRACK, INK, ACCENT = "#101623", "#36465C", "#EEF4FF", "#78F5D1"
MARKS = ((68, 70, 68, 74), (172, 70, 172, 74), (120, 18, 120, 22), (120, 122, 120, 126))

CSS = f"""  <style>
    .rotor, .orbit, .pulse {{ transform-origin: 0 0; }}
    .rotor, .orbit {{ animation: turn {DURATION} linear infinite; }}
    .pulse {{ animation: breathe {DURATION} ease-in-out infinite; }}
    @keyframes turn {{ to {{ transform: rotate(360deg); }} }}
    @keyframes breathe {{ 50% {{ transform: scale(1.35); }} }}
    @media (prefers-reduced-motion: reduce) {{
      .rotor, .orbit, .pulse {{ animation: none; }}
    }}
  </style>
"""
ROTATE = f'<animateTransform attributeName="transform" type="rotate" from="0" to="360" dur="{DURATION}" repeatCount="indefinite"/>'
SCALE = (
    f'<animateTransform attributeName="transform" type="scale" values="1;1.35;1" dur="{DURATION}"'
    ' repeatCount="indefinite" calcMode="spline" keyTimes="0;0.5;1" keySplines=".42 0 .58 1;.42 0 .58 1"/>'
)


def svg(variant):
    rotate, scale = (ROTATE, SCALE) if variant == "smil" else ("", "")
    styles = CSS if variant == "css" else ""
    marks = " ".join(f"M{x1} {y1} L{x2} {y2}" for x1, y1, x2, y2 in MARKS)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}" viewBox="0 0 {WIDTH} {HEIGHT}">
  <title>Orbit and rotation study</title>
{styles}  <rect width="{WIDTH}" height="{HEIGHT}" fill="{BG}"/>
  <g fill="none" stroke="{TRACK}" stroke-width="2">
    <circle cx="{CX}" cy="{CY}" r="{ORBIT}"/>
    <path d="{marks}"/>
  </g>
  <g transform="translate({CX} {CY})">
    <g class="rotor">{rotate}
      <g class="pulse">{scale}
        <path d="M0 -15 L15 0 L0 15 L-15 0 Z" fill="none" stroke="{INK}" stroke-width="2.5" stroke-linejoin="round"/>
        <circle cx="0" cy="-8" r="2.5" fill="{INK}"/>
      </g>
    </g>
    <g class="orbit">{rotate}
      <circle cx="{ORBIT}" cy="0" r="5" fill="{ACCENT}"/>
    </g>
  </g>
</svg>
"""


def gif_frame(index):
    zoom = 3
    frame = Image.new("RGB", (WIDTH * zoom, HEIGHT * zoom), BG)
    draw = ImageDraw.Draw(frame)

    def points(coords):
        return [(round(x * zoom), round(y * zoom)) for x, y in coords]

    def disk(x, y, radius, **style):
        draw.ellipse(points([(x - radius, y - radius), (x + radius, y + radius)]), **style)

    disk(CX, CY, ORBIT, outline=TRACK, width=2 * zoom)
    for x1, y1, x2, y2 in MARKS:
        draw.line(points([(x1, y1), (x2, y2)]), fill=TRACK, width=2 * zoom)

    angle = 2 * pi * index / FRAMES
    size = 1 + .35 * (.5 - .5 * cos(angle))

    def rotate(x, y):
        return CX + size * (x * cos(angle) - y * sin(angle)), CY + size * (x * sin(angle) + y * cos(angle))

    diamond = [(0, -15), (15, 0), (0, 15), (-15, 0), (0, -15)]
    draw.line(points([rotate(x, y) for x, y in diamond]), fill=INK, width=round(2.5 * size * zoom), joint="curve")
    disk(*rotate(0, -8), 2.5 * size, fill=INK)
    disk(CX + ORBIT * cos(angle), CY + ORBIT * sin(angle), 5, fill=ACCENT)
    return frame.resize((WIDTH, HEIGHT), Image.Resampling.LANCZOS)


def main():
    OUT.mkdir(exist_ok=True)
    for variant in ("smil", "css", "static"):
        (OUT / f"motion-{variant}.svg").write_text(svg(variant), encoding="utf-8", newline="\n")
    frames = [gif_frame(index) for index in range(FRAMES)]
    destination = OUT / "motion.gif"
    frames[0].save(destination, save_all=True, append_images=frames[1:], loop=0, duration=FRAME_MS, optimize=True)
    with Image.open(destination) as gif:
        assert gif.n_frames == FRAMES and gif.info["loop"] == 0 and gif.info["duration"] == FRAME_MS


if __name__ == "__main__":
    main()
