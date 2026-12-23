import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "figures" / "src"
SVG = ROOT / "figures" / "svg"
PDF = ROOT / "figures" / "pdf"
WORK = ROOT / "work" / "figures"

PREAMBLE = r"""\documentclass[border=4pt,10pt]{standalone}
\usepackage[fontset=fandol]{ctex}
\usepackage{amsmath,amssymb,bm}
\usepackage{tikz}
\usepackage{pgfplots}
\pgfplotsset{compat=1.18}
\usetikzlibrary{calc,arrows.meta,positioning,patterns,decorations.pathreplacing,backgrounds,shapes.geometric,shadings,shapes.misc}
\begin{document}
\input{%s}
\end{document}
"""


def build(name):
    WORK.mkdir(parents=True, exist_ok=True)
    SVG.mkdir(parents=True, exist_ok=True)
    PDF.mkdir(parents=True, exist_ok=True)
    src = SRC / (name + ".tex")
    wrapper = WORK / (name + ".tex")
    wrapper.write_text(PREAMBLE % ("../../figures/src/" + name + ".tex"), encoding="utf-8")
    r = subprocess.run(
        ["xelatex", "-interaction=nonstopmode", "-halt-on-error", name + ".tex"],
        cwd=WORK,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    (WORK / (name + ".build.log")).write_text(r.stdout + "\n" + r.stderr, encoding="utf-8")
    if r.returncode != 0:
        print("FAILED", name)
        print(r.stdout[-2500:])
        raise SystemExit(1)
    pdf_work = WORK / (name + ".pdf")
    svg_path = SVG / (name + ".svg")
    r2 = subprocess.run(
        ["pdftocairo", "-svg", str(pdf_work), str(svg_path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if r2.returncode != 0:
        print("SVG FAILED", name, r2.stderr)
        raise SystemExit(1)
    shutil.copy2(pdf_work, PDF / (name + ".pdf"))
    print("OK", name)


if __name__ == "__main__":
    names = sys.argv[1:]
    if not names:
        names = sorted(p.stem for p in SRC.glob("*.tex"))
    for n in names:
        build(n)
