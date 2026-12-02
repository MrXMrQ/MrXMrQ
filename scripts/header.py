#!/usr/bin/env python3
"""Erzeugt assets/header-light.svg (Tag) und assets/header-dark.svg (Nacht) im Stil von mrxmrq.de:
Minecraft-Himmel mit eckiger Sonne und Wolken am Tag, Mond und Pixel-Sternen in der Nacht, Grasblock-Streifen
unten, Schrift Monocraft (als Datei eingebettet, SIL OFL, siehe assets/fonts/Monocraft-LICENSE.txt)."""
import base64, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "assets"
FONT = base64.b64encode((ROOT / "assets/fonts/Monocraft.woff2").read_bytes()).decode()
W, H = 900, 234  # Grasstreifen unten: 36 px

# Farben aus app/src/routes/layout.css von mrxmrq.de (hell und dunkel)
GRASS, DIRT, DIRT_DARK = "#67e45b", "#8e5b36", "#6f4527"
THEMES = {
    "light": dict(sky="#cbe5f0", title="#16120f", sub="#6b6058", ink="#16120f", night=False),
    "dark": dict(sky="#1b1f42", title="#f1e8d6", sub="#a89c8c", ink="#f1e8d6", night=True),
}
# [x, y, Größe, Funkel-Dauer]
STARS = [(40, 30, 4, 2), (96, 170, 4, 3), (150, 22, 6, 4), (230, 172, 4, 5), (300, 34, 4, 2), (382, 16, 6, 3),
         (430, 168, 4, 4), (500, 40, 4, 5), (560, 18, 4, 2), (600, 132, 6, 3), (650, 60, 4, 4), (700, 160, 4, 2),
         (760, 140, 4, 5), (812, 166, 6, 3), (864, 40, 4, 4), (520, 96, 4, 2), (20, 120, 4, 3), (850, 108, 4, 5)]


def grass(ink):
    """Grasblock-Streifen mit Pixel-Kante."""
    y = H - 36
    parts = [f'<rect x="0" y="{y}" width="{W}" height="36" fill="{DIRT}"/>',
             f'<rect x="0" y="{y}" width="{W}" height="14" fill="{GRASS}"/>']
    for i, x in enumerate(range(0, W, 18)):
        h = 4 + (i * 7 % 3) * 4
        parts.append(f'<rect x="{x}" y="{y + 14}" width="9" height="{h}" fill="{GRASS}"/>')
        if i % 3 == 0:
            parts.append(f'<rect x="{x + 9}" y="{y + 24}" width="6" height="6" fill="{DIRT_DARK}"/>')
    parts.append(f'<rect x="0" y="{y - 4}" width="{W}" height="4" fill="{ink}"/>')
    return "".join(parts)


def sky_day():
    sun = ('<g transform="translate(756 34)">'
           '<rect x="-22" y="-22" width="100" height="100" fill="#ffe26e" opacity=".18"/>'
           '<rect x="-8" y="-8" width="72" height="72" fill="#ffe26e" opacity=".34"/>'
           '<rect width="56" height="56" fill="#fff4b8"/>'
           '<rect x="3.5" y="3.5" width="49" height="49" fill="none" stroke="#ffd83f" stroke-width="7"/></g>')

    def cloud(x, y, w, tw, tx, cls):
        return (f'<g class="{cls}"><rect x="{x}" y="{y}" width="{w}" height="16" fill="#fff" opacity=".85"/>'
                f'<rect x="{x + tx}" y="{y - 16}" width="{tw}" height="16" fill="#fff" opacity=".85"/></g>')
    return sun + cloud(560, 120, 128, 64, 24, "c1") + cloud(380, 52, 96, 40, 40, "c2")


def sky_night():
    stars = "".join(f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="#fff6e0" class="st" '
                    f'style="animation-duration:{d}s;animation-delay:-{(i % 5) * 0.7:.1f}s"/>'
                    for i, (x, y, s, d) in enumerate(STARS))
    moon = ('<g transform="translate(760 38)">'
            '<rect x="-22" y="-22" width="92" height="92" fill="#c4d0ff" opacity=".06"/>'
            '<rect x="-8" y="-8" width="64" height="64" fill="#c4d0ff" opacity=".12"/>'
            '<rect width="48" height="48" fill="#e6eaf3"/>'
            '<rect x="8" y="8" width="12" height="12" fill="#b9c1d3"/>'
            '<rect x="28" y="24" width="8" height="8" fill="#b9c1d3"/>'
            '<rect x="12" y="32" width="6" height="6" fill="#b9c1d3"/></g>')
    return stars + moon


def build(t):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="MrXMrQ">
<style>
@font-face{{font-family:'Monocraft';src:url(data:font/woff2;base64,{FONT}) format('woff2')}}
.title{{font-family:'Monocraft',monospace;font-size:72px;fill:{t['title']};opacity:0;animation:in .9s steps(6) .2s forwards}}
.sub{{font-family:'Monocraft',monospace;font-size:18px;fill:{t['sub']};opacity:0;animation:in .9s steps(6) .8s forwards}}
@keyframes in{{from{{opacity:0;transform:translateY(9px)}}to{{opacity:1;transform:none}}}}
.st{{animation:tw 3s steps(2,jump-none) infinite}}
@keyframes tw{{50%{{opacity:.2}}}}
.c1{{animation:drift 46s ease-in-out infinite alternate}}
.c2{{animation:drift 60s ease-in-out -20s infinite alternate}}
@keyframes drift{{to{{transform:translateX(56px)}}}}
@media (prefers-reduced-motion:reduce){{.st,.c1,.c2{{animation:none}}.title,.sub{{animation:none;opacity:1}}}}
</style>
<rect width="{W}" height="{H}" fill="{t['sky']}"/>
{sky_night() if t['night'] else sky_day()}
<text x="54" y="112" class="title">MrXMrQ</text>
<text x="58" y="150" class="sub">Game dev · homelab · side projects</text>
{grass(t['ink'])}
<rect x="2" y="2" width="{W - 4}" height="{H - 4}" fill="none" stroke="{t['ink']}" stroke-width="4"/>
</svg>'''


for name, t in THEMES.items():
    (OUT / f"header-{name}.svg").write_text(build(t), encoding="utf-8")
print("ok")
