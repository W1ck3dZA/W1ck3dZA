#!/usr/bin/env python3
"""Build the profile README images in assets/, in a light and a dark version.

Text is drawn as outlines (Plus Jakarta Sans, shaped with HarfBuzz), because
GitHub shows SVGs as images and an image can't load a web font.

    pip install fonttools uharfbuzz
    python3 scripts/build.py            # star and fork counts from data.json
    python3 scripts/build.py --fetch    # refresh the counts from the GitHub API first
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.request
from pathlib import Path

import uharfbuzz as hb
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
HERE = ROOT / "scripts"
OUT = ROOT / "assets"
DATA = HERE / "data.json"

# Design tokens (shipped default accent), light and dark.
THEMES = {
    "light": {
        "card": "#ffffff", "soft": "#f3f5f7", "line": "#e6e9ed", "line2": "#d5dae0",
        "fg": "#0b1118", "mute": "#5b6573",
        "accent": "#1142a8", "accent_ink": "#0d3486", "accent_bg": "#e2eafb",
        "mub": "#eef0f3", "muf": "#3a4452",
    },
    "dark": {
        "card": "#121920", "soft": "#1a232c", "line": "#1f2a34", "line2": "#2b3844",
        "fg": "#f2f5f7", "mute": "#9aa6b2",
        "accent": "#4f86f0", "accent_ink": "#a9c4ff", "accent_bg": "#142a52",
        "mub": "#1f2a34", "muf": "#b8c2cc",
    },
}

WEIGHTS = {"medium": "Medium", "semibold": "SemiBold", "bold": "Bold", "extrabold": "ExtraBold"}


# ---------------------------------------------------------------- text

class Face:
    def __init__(self, path: Path):
        blob = path.read_bytes()
        self.hb_font = hb.Font(hb.Face(blob))
        self.tt = TTFont(path)
        self.glyphs = self.tt.getGlyphSet()
        self.order = self.tt.getGlyphOrder()
        self.upem = self.tt["head"].unitsPerEm

    def shape(self, text: str):
        buf = hb.Buffer()
        buf.add_str(text)
        buf.guess_segment_properties()
        hb.shape(self.hb_font, buf, {"kern": True, "liga": True})
        return buf.glyph_infos, buf.glyph_positions


FACES = {k: Face(HERE / "fonts" / f"PlusJakartaSans-{v}.ttf") for k, v in WEIGHTS.items()}


def text_width(s: str, size: float, weight: str = "medium") -> float:
    face = FACES[weight]
    _, pos = face.shape(s)
    return sum(p.x_advance for p in pos) * size / face.upem


def text(s: str, x: float, y: float, size: float, fill: str, weight: str = "medium",
         anchor: str = "start") -> str:
    """Return a <path> with the outlines of s, baseline at y."""
    face = FACES[weight]
    infos, pos = face.shape(s)
    scale = size / face.upem
    if anchor == "end":
        x -= text_width(s, size, weight)
    elif anchor == "middle":
        x -= text_width(s, size, weight) / 2
    pen = SVGPathPen(face.glyphs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    cx = 0.0
    for info, p in zip(infos, pos):
        name = face.order[info.codepoint]
        gx = x + (cx + p.x_offset) * scale
        gy = y - p.y_offset * scale
        face.glyphs[name].draw(TransformPen(pen, (scale, 0, 0, -scale, gx, gy)))
        cx += p.x_advance
    d = pen.getCommands()
    return f'<path fill="{fill}" d="{d}"/>' if d else ""


# ---------------------------------------------------------------- icons

def icon(name: str, x: float, y: float, size: float, stroke: str) -> str:
    """A Lucide icon at (x, y), drawn at the 1.8px stroke the design system uses."""
    src = (HERE / "icons" / f"{name}.svg").read_text()
    src = re.sub(r"<!--.*?-->", "", src, flags=re.S)
    body = re.search(r"<svg[^>]*>(.*)</svg>", src, re.S).group(1).strip()
    s = size / 24
    return (f'<g transform="translate({x:.1f} {y:.1f}) scale({s:.4f})" fill="none" '
            f'stroke="{stroke}" stroke-width="1.8" stroke-linecap="round" '
            f'stroke-linejoin="round">{body}</g>')


# ---------------------------------------------------------------- parts

def svg(w: int, h: int, label: str, body: list[str]) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" role="img" aria-label="{label}">'
            f"<title>{label}</title>" + "".join(body) + "</svg>\n")


def card(x: float, y: float, w: float, h: float, t: dict, r: int = 18) -> str:
    return (f'<rect x="{x + .5}" y="{y + .5}" width="{w - 1}" height="{h - 1}" rx="{r}" '
            f'fill="{t["card"]}" stroke="{t["line"]}"/>')


def pill(label: str, x: float, y: float, t: dict, size: float = 12) -> tuple[str, float]:
    """A muted pill with its top-left at (x, y). Returns markup and width."""
    pad, h = 10, 24
    w = text_width(label, size, "semibold") + pad * 2
    out = (f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{h}" rx="{h / 2}" fill="{t["mub"]}"/>'
           + text(label, x + pad, y + 16.2, size, t["muf"], "semibold"))
    return out, w


# ---------------------------------------------------------------- images

def header(t: dict, d: dict) -> str:
    W, H = 880, 236
    o = [card(0, 0, W, H, t, 22)]
    x = 40
    name = d["name"]
    o.append(text(name, x, 86, 46, t["fg"], "extrabold"))
    o.append(f'<circle cx="{x + text_width(name, 46, "extrabold") + 7:.1f}" cy="80" r="5.5" '
             f'fill="{t["accent"]}"/>')
    o.append(text(d["role"], x, 124, 19, t["fg"], "semibold"))
    o.append(text(d["summary"], x, 152, 15, t["mute"], "medium"))

    # Facts row: icon and words, no boxes.
    cx = x
    for ic, label in d["facts"]:
        o.append(icon(ic, cx, 180, 18, t["accent"]))
        o.append(text(label, cx + 26, 194, 14, t["fg"], "semibold"))
        cx += 26 + text_width(label, 14, "semibold") + 28

    # A quiet level meter on the right: the voice motif.
    bars = [10, 18, 30, 22, 44, 64, 52, 80, 60, 38, 70, 46, 26, 34, 16, 24, 12]
    bx, mid = 632, 118
    for i, b in enumerate(bars):
        colour = t["accent"] if i in (5, 7, 10) else t["line2"]
        o.append(f'<rect x="{bx + i * 13}" y="{mid - b / 2}" width="5" height="{b}" rx="2.5" '
                 f'fill="{colour}"/>')
    return svg(W, H, f"{name}: {d['role']}", o)


def focus(t: dict, d: dict) -> str:
    W, gap, cw, ch = 880, 16, 432, 172
    rows = (len(d["focus"]) + 1) // 2
    H = rows * ch + (rows - 1) * gap
    o = []
    for i, f in enumerate(d["focus"]):
        x = (i % 2) * (cw + gap)
        y = (i // 2) * (ch + gap)
        o.append(card(x, y, cw, ch, t))
        o.append(icon(f["icon"], x + 24, y + 24, 22, t["accent"]))
        o.append(text(f["title"], x + 56, y + 41, 17, t["fg"], "bold"))
        for j, line in enumerate(f["lines"]):
            o.append(text(line, x + 24, y + 78 + j * 21, 14, t["mute"], "medium"))
        px = x + 24
        for tag in f["tags"]:
            m, w = pill(tag, px, y + ch - 46, t)
            o.append(m)
            px += w + 6
    return svg(W, H, "What I work on: " + ", ".join(f["title"] for f in d["focus"]), o)


def project(t: dict, p: dict) -> str:
    W, H = 432, 160
    o = [card(0, 0, W, H, t)]
    o.append(text(p["name"], 24, 42, 17, t["fg"], "bold"))
    for j, line in enumerate(p["lines"]):
        o.append(text(line, 24, 72 + j * 21, 14, t["mute"], "medium"))
    y = H - 26
    o.append(f'<circle cx="29" cy="{y - 5}" r="5" fill="{t["accent"]}"/>')
    o.append(text(p["language"], 42, y, 13, t["fg"], "semibold"))
    x = 42 + text_width(p["language"], 13, "semibold") + 22
    for ic, key in (("star", "stars"), ("git-fork", "forks")):
        n = p.get(key, 0)
        if n:
            o.append(icon(ic, x, y - 13, 16, t["mute"]))
            o.append(text(str(n), x + 22, y, 13, t["mute"], "semibold"))
            x += 22 + text_width(str(n), 13, "semibold") + 18
    if p.get("note"):
        o.append(text(p["note"], W - 24, y, 13, t["mute"], "medium", anchor="end"))
    return svg(W, H, f"{p['name']}: {' '.join(p['lines'])}", o)


# ---------------------------------------------------------------- run

def fetch_counts(d: dict) -> None:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    for p in d["projects"]:
        req = urllib.request.Request(f"https://api.github.com/repos/{p['repo']}")
        req.add_header("Accept", "application/vnd.github+json")
        if token:
            req.add_header("Authorization", f"Bearer {token}")
        with urllib.request.urlopen(req, timeout=20) as r:
            info = json.load(r)
        p["stars"] = info["stargazers_count"]
        p["forks"] = info["forks_count"]
    DATA.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n")


def main() -> None:
    d = json.loads(DATA.read_text())
    if "--fetch" in sys.argv:
        fetch_counts(d)
    OUT.mkdir(exist_ok=True)
    for mode, t in THEMES.items():
        (OUT / f"header-{mode}.svg").write_text(header(t, d))
        (OUT / f"focus-{mode}.svg").write_text(focus(t, d))
        for p in d["projects"]:
            slug = p["repo"].split("/")[1].lower()
            (OUT / f"project-{slug}-{mode}.svg").write_text(project(t, p))
    print(f"wrote {len(list(OUT.glob('*.svg')))} images to {OUT.relative_to(ROOT)}/")


if __name__ == "__main__":
    main()
