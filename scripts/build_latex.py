import os
import shutil
import subprocess
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CONTENT = os.path.join(ROOT, "content")
LATEX = os.path.join(ROOT, "latex")
CHAPTERS = os.path.join(LATEX, "chapters")
WORK = os.path.join(ROOT, "work")
FILTER = os.path.join(ROOT, "scripts", "divs.lua")
os.makedirs(CHAPTERS, exist_ok=True)
os.makedirs(WORK, exist_ok=True)

PARTS = [
    ("00_frontmatter.md", "frontmatter.tex", "front"),
    ("01_ch01.md", "ch01.tex", "chapter"),
    ("02_ch02.md", "ch02.tex", "chapter"),
    ("03_ch03_chem_vocab.md", "ch03.tex", "chapter"),
    ("04_ch04_words.md", "ch04.tex", "chapter"),
    ("05_ch05_pos.md", "ch05.tex", "chapter"),
    ("06_ch06_components.md", "ch06.tex", "chapter"),
    ("07_ch07_order.md", "ch07.tex", "chapter"),
    ("08_ch08_passive.md", "ch08.tex", "chapter"),
    ("09_ch09_postmod.md", "ch09.tex", "chapter"),
    ("10_ch10_long.md", "ch10.tex", "chapter"),
    ("11_unit1.md", "ch11.tex", "chapter"),
    ("12_unit2.md", "ch12.tex", "chapter"),
    ("13_unit3.md", "ch13.tex", "chapter"),
    ("14_unit4.md", "ch14.tex", "chapter"),
    ("15_unit5.md", "ch15.tex", "chapter"),
    ("16_unit6.md", "ch16.tex", "chapter"),
    ("17_writing.md", "ch17.tex", "chapter"),
    ("18_exp1_cooling.md", "ch18.tex", "chapter"),
    ("19_exp2_surface.md", "ch19.tex", "chapter"),
    ("20_exp3_saponification.md", "ch20.tex", "chapter"),
    ("21_exp4_cmc.md", "ch21.tex", "chapter"),
    ("22_exp5_waterbath.md", "ch22.tex", "chapter"),
    ("23_exp6_viscosity.md", "ch23.tex", "chapter"),
    ("24_appendix.md", "appendix.tex", "appendix"),
]


def convert_part(src_name, out_name, mode):
    src = os.path.join(CONTENT, src_name)
    out = os.path.join(CHAPTERS, out_name)
    env = os.environ.copy()
    env["CHEM_DOCMODE"] = mode
    cmd = [
        "pandoc", src,
        "-f", "markdown-auto_identifiers+implicit_figures",
        "-t", "latex",
        "--lua-filter=" + FILTER,
        "-o", out,
    ]
    r = subprocess.run(cmd, env=env, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError("pandoc failed for %s:\n%s" % (src_name, r.stderr))
    if r.stderr.strip():
        sys.stderr.write(r.stderr[:800] + "\n")
    return out


def run_xelatex(pass_no):
    log_path = os.path.join(WORK, "xelatex_pass%d.log" % pass_no)
    cmd = ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "main.tex"]
    r = subprocess.run(cmd, cwd=LATEX, capture_output=True, text=True, encoding="utf-8", errors="replace")
    with open(log_path, "w", encoding="utf-8") as f:
        f.write(r.stdout)
        if r.stderr:
            f.write("\n[stderr]\n" + r.stderr)
    if r.returncode != 0:
        print("xelatex pass %d failed with code %d" % (pass_no, r.returncode))
        print(r.stdout[-4000:])
        raise SystemExit(1)


def main():
    for src, out, mode in PARTS:
        convert_part(src, out, mode)
    print("Pandoc: converted %d parts to LaTeX fragments" % len(PARTS))
    i = 0
    for i in range(1, 4):
        run_xelatex(i)
        log_text = open(os.path.join(LATEX, "main.log"), encoding="utf-8", errors="replace").read()
        if i >= 2 and "Rerun to get" not in log_text and "Label(s) may have changed" not in log_text:
            break
    log_text = open(os.path.join(LATEX, "main.log"), encoding="utf-8", errors="replace").read()
    errors = [ln for ln in log_text.splitlines() if ln.startswith("!")]
    overfull = [ln for ln in log_text.splitlines() if ln.startswith("Overfull \\hbox")]
    undefined = [ln for ln in log_text.splitlines() if "Undefined control sequence" in ln or "LaTeX Warning: Reference" in ln]
    missing = [ln for ln in log_text.splitlines() if "Missing character" in ln]
    rerun = [ln for ln in log_text.splitlines() if "Rerun to get" in ln or "Label(s) may have changed" in ln]
    print("xelatex: passes=%d errors=%d overfull_hbox=%d undefined=%d missing_chars=%d rerun=%d" % (
        i, len(errors), len(overfull), len(undefined), len(missing), len(rerun)))
    for ln in (errors + undefined + missing + rerun)[:15]:
        print("  " + ln)
    for ln in overfull[:15]:
        print("  " + ln)
    out_pdf = os.path.join(ROOT, "化学化工专业英语复习提纲.pdf")
    shutil.copy2(os.path.join(LATEX, "main.pdf"), out_pdf)
    print("PDF saved: %s" % out_pdf)


if __name__ == "__main__":
    main()
