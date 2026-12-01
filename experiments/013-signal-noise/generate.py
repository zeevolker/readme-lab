"""Generate SIGNAL / NOISE plates and a closed signal surface."""
from argparse import ArgumentParser
from math import cos, pi, sin, sqrt, tau
from pathlib import Path
from random import Random

ROOT = Path(__file__).resolve().parent
CARBON, CHALK, ACID, STATIC = "#111111", "#EDEDE5", "#C9FA35", "#686868"
rng = Random(13013)
PHASES = tuple(rng.uniform(0, tau) for _ in range(23))
GLYPHS = {
    "A": "M.6 7V2.2L2.7 .5 4.8 2.2V7M.6 4.65H4.8",
    "E": "M4.7 .5H.6V7H4.7M.6 3.7H4.1",
    "G": "M4.7 1.45L3.8 .5H1.65L.6 1.55V5.95L1.65 7H3.8L4.8 6V4.05H3",
    "I": "M2.7 .5V7",
    "L": "M.6 .5V7H4.8",
    "N": "M.6 7V.5H1L4.4 7H4.8V.5",
    "O": "M1.65 .5H3.75L4.8 1.55V5.95L3.75 7H1.65L.6 5.95V1.55Z",
    "S": "M4.75 1.35L3.8 .5H1.6L.6 1.45V2.7L1.65 3.7H3.8L4.8 4.7V6L3.8 7H1.6L.6 6.05",
}


def signal(x, phase):
    return .68*sin(tau*3*x-phase) + .25*sin(tau*5*x-2*phase+.55) + .12*cos(tau*9*x+phase)


def disturbance(x, phase, footprint=0):
    total = 0
    for i, offset in enumerate(PHASES):
        frequency = 17 + 7*i
        # The surface samples the average over a narrow spatial footprint.
        extent = pi * frequency * footprint
        weight = sin(extent) / extent if footprint else 1
        total += weight * sin(tau*frequency*x + offset + (1+i%3)*phase)
    return total / 5.8


def mixed(x, phase, amplitude, footprint=0):
    return signal(x, phase) + 2.6*amplitude*disturbance(x, phase, footprint)


def svg(w, h, title, bg, marks):
    return "\n".join([f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-labelledby="title">',
                      f'<title id="title">{title}</title>', f'<rect width="{w}" height="{h}" fill="{bg}"/>', *marks, "</svg>", ""])


def text(x, y, message, ink, size=16):
    return f'<text x="{x}" y="{y}" fill="{ink}" font-family="monospace" font-size="{size}" font-weight="bold">{message}</text>'


def word(title, y, ink, scale):
    marks = []
    for i, letter in enumerate(title):
        x = 27 + 7.1*i*scale
        marks.append(f'<path d="{GLYPHS[letter]}" transform="translate({x:g} {y}) scale({scale})" fill="none" stroke="{ink}" stroke-width="1.85" stroke-linejoin="bevel"/>')
    marks.append(f'<rect x="{27+7.1*len(title)*scale:g}" y="{y+6*scale:g}" width="{scale}" height="{scale}" rx="2" fill="{ink}"/>')
    return marks


def line(points, color, width=1, attrs=""):
    data = " ".join(f"{x:.2f},{y:.2f}" for x, y in points)
    return f'<polyline points="{data}" fill="none" stroke="{color}" stroke-width="{width}" {attrs}/>'


def typography(theme):
    bg, ink = (CARBON, CHALK) if theme == "dark" else (CHALK, CARBON)
    header = [text(23, 24, "README LAB / EXP.013", ACID if theme=="dark" else ink, 18),
              text(735, 24, "TRANSMISSION STUDY", ink, 18),
              f'<path d="M22 38H938" stroke="{ink}" opacity=".65"/>',
              *word("SIGNAL", 56, ink, 19)]
    footer = [*word("NOISE", 21, ACID if theme=="dark" else ink, 18),
              f'<path d="M735 66v65M22 177H938" stroke="{ink}" opacity=".65"/>',
              text(757, 79, "ORDER IS A", ink, 18), text(757, 101, "TEMPORARY", ink, 18),
              text(757, 123, "CONDITION.", ink, 18)]
    return svg(960, 214, "SIGNAL.", bg, header), svg(960, 181, "NOISE. Order is a temporary condition.", bg, footer)


def chart(transmission=False, amplitude=0, animated=False):
    baseline_height = 184 if transmission else 154
    h = 272 if transmission else 244
    vertical_scale = h / baseline_height
    title = "01 / TRANSMISSION" if transmission else f"{amplitude*100:g}% noise amplitude"
    marks = [f'<rect x=".5" y=".5" width="959" height="{h-1}" fill="none" stroke="{STATIC}"/>',
             *[f'<path d="M{x} 44V{h-1}" stroke="{STATIC}" opacity=".53"/>' for x in range(48, 960, 48)],
             f'<path d="M0 {h*.58:.1f}H960" stroke="{STATIC}" stroke-dasharray="2 5"/>',
             text(20, 33, title.upper(), CHALK, 26)]
    if transmission:
        for i in range(-7, 8):
            points = [(960*x/180, vertical_scale * (103 + 6*i - 25*signal(x/180, i*.18))) for x in range(181)]
            marks.append(line(points, STATIC, .9, f'opacity="{.43+.03*(7-abs(i)):.2f}"'))
    height_scale = vertical_scale * (38 if transmission else 10)
    count = 180 if transmission else 640
    def path(phase):
        coords = [(960*i/count, h*.59-height_scale*mixed(i/count, phase, amplitude)) for i in range(count+1)]
        return "M" + " L".join(f"{x:.2f},{y:.2f}" for x, y in coords)
    base = path(0)
    motion = ""
    if animated:
        frames = [path(tau*i/32) for i in range(32)] + [base]
        motion = f'<animate attributeName="d" values="{";".join(frames)}" dur="8s" repeatCount="indefinite"/>'
    marks.append(f'<path d="{base}" fill="none" stroke="{ACID}" stroke-width="{4.5 if transmission else 2.7}">{motion}</path>')
    return svg(960, h, title, CARBON, marks)


def archive(theme):
    bg, ink = (CARBON, CHALK) if theme=="dark" else (CHALK, CARBON)
    border = f'<rect x=".5" y=".5" width="305" height="119" fill="none" stroke="{STATIC}"/>'
    noise = [border, text(12, 22, "02 / NOISE", ink)]
    for row in range(8):
        for col in range(47):
            x = (col+.5)/47
            n = disturbance(x, row*.41)
            if abs(n) > .26:
                noise.append(f'<circle cx="{8+289*x:.2f}" cy="{38+row*10+3*n:.2f}" r="{min(2.2,.7+abs(n)):.2f}" fill="{ACID if n>0 else ink}" opacity="{.60 if n>0 else .70}"/>')
    interference = [border, text(12, 22, "03 / INTERFERENCE", ink)]
    for layer in range(13):
        offset = layer*.105
        points = []
        for i in range(129):
            angle = tau*i/128
            u = i/128
            r = 1 + .16*(signal(u, offset) + signal(u, offset+1.2))
            points.append((151+(44+6*layer)*r*cos(angle), 73+(8+1.6*layer)*r*sin(angle)-8*cos(angle)))
        interference.append(line(points, ink, .75, 'opacity=".69"'))
    return svg(306,120,"02 / Noise",bg,noise), svg(306,120,"03 / Interference",bg,interference)


NX, NY = 37, 19


def vertices():
    return [[(round(96*u,5), round(46*v,5),
              round(10 + 3.1*mixed(u, tau*v, .10+.12*v, footprint=.021),5))
             for u in (i/(NX-1) for i in range(NX))]
            for v in (j/(NY-1) for j in range(NY))]


def mesh(grid):
    triangles = []
    for j in range(NY-1):
        for i in range(NX-1):
            a,b,c,d = grid[j][i],grid[j][i+1],grid[j+1][i+1],grid[j+1][i]
            triangles.extend(((a,b,c),(a,c,d)))
    rim = grid[0] + [row[-1] for row in grid[1:]] + grid[-1][-2::-1] + [row[0] for row in grid[-2:0:-1]]
    for a, b in zip(rim, rim[1:]+rim[:1]):
        low_a, low_b = (a[0],a[1],0), (b[0],b[1],0)
        triangles.extend(((a,low_a,low_b),(a,low_b,b),((48,23,0),low_b,low_a)))
    return triangles


def stl(triangles):
    lines = ["solid signal_surface"]
    for a,b,c in triangles:
        u,v = [tuple(p-q for p,q in zip(point,a)) for point in (b,c)]
        n = (u[1]*v[2]-u[2]*v[1],u[2]*v[0]-u[0]*v[2],u[0]*v[1]-u[1]*v[0])
        length = sqrt(sum(x*x for x in n))
        lines += ["  facet normal "+" ".join(f"{x/length:.6f}" for x in n), "    outer loop"]
        lines.extend("      vertex "+" ".join(f"{x:.5f}" for x in p) for p in (a,b,c))
        lines += ["    endloop","  endfacet"]
    return "\n".join([*lines,"endsolid signal_surface",""])


def section_heading(number, title):
    return svg(960, 92, f"{number} / {title}", CARBON, [
        f'<rect x="24" y="19" width="4" height="49" fill="{ACID}"/>',
        text(45, 58, f"{number} /", ACID, 40),
        text(166, 58, title, CHALK, 40),
        f'<path d="M24 79H936" stroke="{STATIC}"/>',
    ])


def wireframe(grid):
    def project(p):
        x,y,z = p
        return 38+4.6*x+2.15*y, 168+1.11*x-1.54*y-6.2*z
    marks = []
    for row in reversed(grid):
        marks.append(line(map(project,row),CHALK,1.4))
    for column in zip(*grid):
        marks.append(line(map(project,column),STATIC,.7))
    for edge in (grid[0], [row[-1] for row in grid]):
        base = [(x,y,0) for x,y,z in edge]
        marks.append(line(map(project,base),CHALK,1))
        for top, low in (list(zip(edge,base))[0],list(zip(edge,base))[-1]):
            marks.append(line(map(project,(top,low)),CHALK,1))
    return svg(630,300,"Signal surface wireframe",CARBON,marks)


def main():
    parser=ArgumentParser(description=__doc__)
    parser.add_argument("--output",type=Path,default=ROOT)
    out=parser.parse_args().output
    (out/"assets").mkdir(parents=True,exist_ok=True)
    assets={}
    for theme in ("dark","light"):
        assets[f"signal-{theme}.svg"],assets[f"noise-type-{theme}.svg"]=typography(theme)
        assets[f"noise-{theme}.svg"],assets[f"interference-{theme}.svg"]=archive(theme)
    assets.update({"transmission.svg":chart(transmission=True,animated=True),
                   "transmission-static.svg":chart(transmission=True),
                   "decode-heading.svg":section_heading("04", "DECODE THE TRANSMISSION"),
                   "surface-heading.svg":section_heading("05", "SIGNAL SURFACE"),
                   "decode-link.svg":svg(306,120,"04 / Decode the transmission",ACID,[
                       text(15,39,"04 / DECODE",CARBON,19), text(15,68,"THE TRANSMISSION",CARBON,19),
                       f'<path d="M260 32h28m-9-9 9 9-9 9" fill="none" stroke="{CARBON}" stroke-width="2"/>'])})
    for percent in (100,75,50,25,0):
        assets[f"decode-{percent:03}.svg"]=chart(amplitude=percent/100)
    grid=vertices()
    assets["signal-surface.svg"]=wireframe(grid)
    for name,content in assets.items():
        (out/"assets"/name).write_bytes(content.encode("utf-8"))
    surface=stl(mesh(grid))
    (out/"signal-surface.stl").write_bytes(surface.encode("ascii"))
    template=(ROOT/"README.source.md").read_text(encoding="utf-8")
    (out/"README.md").write_bytes(template.replace("{{SIGNAL_SURFACE_STL}}",surface.rstrip("\n")).encode("utf-8"))


if __name__ == "__main__":
    main()
