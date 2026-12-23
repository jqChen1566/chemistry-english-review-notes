import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
CHECK_UNUSED = True
if len(sys.argv) > 1:
    CONTENT = ROOT / sys.argv[1]
    CHECK_UNUSED = False
FIG_SVG = ROOT / "figures" / "svg"
FIG_PDF = ROOT / "figures" / "pdf"

problems = []
for path in sorted(CONTENT.glob("*.md")):
    text = path.read_text(encoding="utf-8")
    math_spans = re.findall(r"\$\$(.+?)\$\$|\$([^$\n]+?)\$", text, flags=re.S)
    for a, b in math_spans:
        expr = a or b
        if re.search(r"[\u4e00-\u9fff\u2160-\u217f]", expr):
            problems.append(f"{path.name}: CJK inside math: {expr.strip()[:80]}")
    for pat in ("而不是", "综上所述", "一句话总结", "简而言之"):
        if pat in text:
            problems.append(f"{path.name}: banned phrase: {pat}")
    for m in re.findall(r"\]\(figures/svg/([^)]+\.svg)\)", text):
        if not (FIG_SVG / m).is_file():
            problems.append(f"{path.name}: missing svg {m}")
        if not (FIG_PDF / m.replace(".svg", ".pdf")).is_file():
            problems.append(f"{path.name}: missing pdf {m}")
    for m in re.findall(r"\]\(figures/svg/[^)]+\)", text):
        pass
all_svg = sorted(p.stem for p in FIG_SVG.glob("*.svg"))
if CHECK_UNUSED:
    unused = [n for n in all_svg if not any(n in p.read_text(encoding="utf-8") for p in CONTENT.glob("*.md"))]
    if unused:
        problems.append("figures not referenced: " + ", ".join(unused))
if problems:
    for p in problems:
        print("PROBLEM:", p)
    sys.exit(1)
print("content checks passed: figures=%d" % len(all_svg))
