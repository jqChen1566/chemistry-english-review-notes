import re
import shutil
import subprocess
import sys
from pathlib import Path

from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[1]
PDF = ROOT / "化学化工专业英语复习提纲.pdf"
HTML = ROOT / "化学化工专业英语复习提纲.html"
problems = []


def check(cond, message):
    if not cond:
        problems.append(message)


# 1. 内容检查
r = subprocess.run([sys.executable, str(ROOT / "scripts" / "check_content.py")], capture_output=True, text=True, encoding="utf-8")
check(r.returncode == 0, "check_content failed: " + r.stdout + r.stderr)

# 2. 插图数量
svg = sorted((ROOT / "figures" / "svg").glob("*.svg"))
pdfs = sorted((ROOT / "figures" / "pdf").glob("*.pdf"))
check(len(svg) == 33, "figure svg count: %d" % len(svg))
check(len(pdfs) == 33, "figure pdf count: %d" % len(pdfs))

# 3. HTML 检查
html = HTML.read_text(encoding="utf-8")
check("<title>化学化工专业英语复习提纲</title>" in html, "html title missing")
check(html.count('<figure class="fig">') == 33, "html figure count: %d" % html.count('<figure class="fig">'))
check(html.count("katex-error") == 0, "katex errors present")
check(html.count('class="katex"') > 0, "no katex output")
check(html.count('<section class="doc" id="doc-') == 25, "html doc count: %d" % html.count('<section class="doc" id="doc-'))
check(html.count("data:image/svg+xml;base64,") == 33, "html embedded svg count: %d" % html.count("data:image/svg+xml;base64,"))
check(html.count('class="callout example"') > 0, "no example callouts")
for marker in ("科技英语翻译方法", "化学专业词汇与无机命名", "General Chemistry", "Food Additives", "科技论文英文摘要写作", "实验六", "附录"):
    check(marker in html, "html missing marker: " + marker)

# 4. PDF 检查
reader = PdfReader(str(PDF))
pages = len(reader.pages)
check(pages >= 50, "pdf too short: %d pages" % pages)
pdftotext = shutil.which("pdftotext")
check(pdftotext is not None, "pdftotext not found")
text = ""
if pdftotext:
    out = subprocess.run([pdftotext, "-layout", str(PDF), "-"], capture_output=True)
    text = out.stdout.decode("utf-8", errors="replace")
plain = re.sub(r"\s+", "", text)
order = [
    "概论", "科技英语构词法", "化学专业词汇与无机命名", "单词的译法", "词类转换的译法",
    "句子成分转换的译法", "词序转变的译法", "被动语态的译法", "后置定语的译法", "长句的译法",
    "GeneralChemistry", "UnitOperations", "SurfaceActiveAgentsandDetergents",
    "CosmeticsandToiletries", "FragranceandFlavor", "FoodAdditives", "科技论文英文摘要写作",
    "实验一二组分合金冷却曲线", "实验二最大气泡压力法测表面张力", "实验三电导法测乙酸乙酯皂化速率常数",
    "实验四电导法测表面活性剂临界胶束浓度", "实验五恒温水浴性能测试", "实验六粘度法测水溶性高分子相对分子质量",
    "附录A翻译方法速查",
]
pos = []
for name in order:
    idx = plain.find(name)
    if idx < 0:
        problems.append("pdf missing heading: " + name)
    pos.append(idx)
if any(i < 0 for i in pos) or pos != sorted(pos):
    problems.append("pdf heading order wrong")

# 5. LaTeX 日志
log = (ROOT / "latex" / "main.log").read_text(encoding="utf-8", errors="replace")
for prefix in ("!", "Overfull \\hbox", "Missing character", "Undefined control sequence"):
    hits = [ln for ln in log.splitlines() if ln.startswith(prefix) or prefix in ln]
    check(not hits, "latex log %s: %d" % (prefix, len(hits)))

# 6. 项目文件
for name in ("CLAUDE.md", "README.md", "SESSION_LOG.md", "scripts/build_figures.py", "scripts/build_latex.py", "scripts/build_html.py"):
    check((ROOT / name).is_file(), "missing file: " + name)

if problems:
    for p in problems:
        print("CHECK_FAILED:", p)
    sys.exit(1)

print("HTML: %.1f MB, docs=25, figures=33, formulas=%d" % (HTML.stat().st_size / 1024 / 1024, html.count('class="katex"')))
print("PDF: pages=%d, %.1f MB" % (pages, PDF.stat().st_size / 1024 / 1024))
print("LaTeX log: no errors, no overfull hbox, no missing chars")
print("ALL_CHECKS_PASSED")
