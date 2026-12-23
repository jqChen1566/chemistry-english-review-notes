# -*- coding: utf-8 -*-
import base64
import html as htmlmod
import json
import os
import re
import subprocess
import sys

import markdown

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
CONTENT = os.path.join(ROOT, "content")
WORK = os.path.join(ROOT, "work")
TOOLS = os.path.join(ROOT, "tools")
OUT = os.path.join(ROOT, "化学化工专业英语复习提纲.html")
os.makedirs(WORK, exist_ok=True)

CHAPTER_TITLES = {
    1: ("01_ch01.md", "第1章 概论"),
    2: ("02_ch02.md", "第2章 科技英语构词法"),
    3: ("03_ch03_chem_vocab.md", "第3章 化学专业词汇与无机命名"),
    4: ("04_ch04_words.md", "第4章 单词的译法"),
    5: ("05_ch05_pos.md", "第5章 词类转换的译法"),
    6: ("06_ch06_components.md", "第6章 句子成分转换的译法"),
    7: ("07_ch07_order.md", "第7章 词序转变的译法"),
    8: ("08_ch08_passive.md", "第8章 被动语态的译法"),
    9: ("09_ch09_postmod.md", "第9章 后置定语的译法"),
    10: ("10_ch10_long.md", "第10章 长句的译法"),
    11: ("11_unit1.md", "第11章 General Chemistry（Unit 1）"),
    12: ("12_unit2.md", "第12章 Unit Operations（Unit 2）"),
    13: ("13_unit3.md", "第13章 Surface Active Agents and Detergents（Unit 3）"),
    14: ("14_unit4.md", "第14章 Cosmetics and Toiletries（Unit 4）"),
    15: ("15_unit5.md", "第15章 Fragrance and Flavor（Unit 5）"),
    16: ("16_unit6.md", "第16章 Food Additives（Unit 6）"),
    17: ("17_writing.md", "第17章 科技论文英文摘要写作"),
    18: ("18_exp1_cooling.md", "第18章 实验一 二组分合金冷却曲线"),
    19: ("19_exp2_surface.md", "第19章 实验二 最大气泡压力法测表面张力"),
    20: ("20_exp3_saponification.md", "第20章 实验三 电导法测乙酸乙酯皂化速率常数"),
    21: ("21_exp4_cmc.md", "第21章 实验四 电导法测表面活性剂临界胶束浓度"),
    22: ("22_exp5_waterbath.md", "第22章 实验五 恒温水浴性能测试"),
    23: ("23_exp6_viscosity.md", "第23章 实验六 粘度法测水溶性高分子相对分子质量"),
}

INPUTS = [
    ("00_frontmatter.md", "front"),
] + [
    (CHAPTER_TITLES[i][0], "ch%02d" % i) for i in range(1, 24)
] + [
    ("24_appendix.md", "appendix"),
]

BOX_CLASSES = {"keypoints", "formula", "method", "example", "caution", "note"}


def fenced_div_to_html(text):
    out = []
    for line in text.splitlines():
        m = re.match(r'^:::\s*\{\.([A-Za-z]+)\s+title="([^"]*)"\}\s*$', line)
        if m:
            cls, title = m.group(1), m.group(2)
            if cls not in BOX_CLASSES:
                raise ValueError("unknown box class: " + cls)
            out.append('<div class="callout %s" markdown="1">' % cls)
            out.append('<div class="callout-title">%s</div>' % htmlmod.escape(title))
            out.append("")
        elif line.strip() == ":::":
            out.append("</div>")
            out.append("")
        else:
            out.append(line)
    return "\n".join(out)


def protect_figures(text, figs):
    out = []
    for line in text.splitlines():
        m = re.match(r"^!\[([^\]]+)\]\((figures/svg/[^)]+\.svg)\)\s*$", line.strip())
        if m:
            idx = len(figs)
            figs.append({"caption": m.group(1), "src": m.group(2)})
            out.append("@@FIG%04d@@" % idx)
        else:
            out.append(line)
    return "\n".join(out)


def restore_figures(html, figs):
    for i, fig in enumerate(figs):
        with open(os.path.join(ROOT, fig["src"]), "rb") as f:
            data = base64.b64encode(f.read()).decode("ascii")
        caption = htmlmod.escape(fig["caption"])
        block = ('<figure class="fig"><img alt="%s" src="data:image/svg+xml;base64,%s">'
                 '<figcaption>%s</figcaption></figure>') % (caption, data, caption)
        html = html.replace("<p>@@FIG%04d@@</p>" % i, block)
        html = html.replace("@@FIG%04d@@" % i, block)
    return html


def protect_math(text, store):
    def repl_display(m):
        idx = len(store)
        store.append({"tex": m.group(1).strip(), "d": True})
        return "\n\n@@MATHBLOCK%04d@@\n\n" % idx

    text = re.sub(r"\$\$(.+?)\$\$", repl_display, text, flags=re.S)

    def repl_inline(m):
        idx = len(store)
        store.append({"tex": m.group(1).strip(), "d": False})
        return "@@MATHINLINE%04d@@" % idx

    text = re.sub(r"(?<!\\)\$(?!\$)([^$\n]+?)(?<!\\)\$", repl_inline, text)
    return text


def render_math(items, tag):
    in_path = os.path.join(WORK, "math_%s.json" % tag)
    out_path = os.path.join(WORK, "math_%s_out.json" % tag)
    with open(in_path, "w", encoding="utf-8") as f:
        json.dump(items, f, ensure_ascii=False)
    script = os.path.join(TOOLS, "katex_render.js")
    r = subprocess.run(["node", script, in_path, out_path], capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        raise RuntimeError("KaTeX render failed: " + r.stderr)
    print("  " + r.stdout.strip())
    return json.loads(open(out_path, encoding="utf-8").read())


def mm_to_html(text, store, figs):
    text = protect_figures(text, figs)
    text = fenced_div_to_html(text)
    text = protect_math(text, store)
    md = markdown.Markdown(extensions=["tables", "md_in_html", "sane_lists"], output_format="html5")
    return md.convert(text)


def restore_math(html, store, rendered, start_index):
    for i, item in enumerate(store):
        res = rendered[start_index + i]
        if not res.get("ok"):
            raise RuntimeError("KaTeX error: %s | %s" % (res.get("err"), item["tex"]))
        if item["d"]:
            token = "@@MATHBLOCK%04d@@" % i
            block = '<div class="math-block">%s</div>' % res["html"]
            html = html.replace("<p>" + token + "</p>", block)
            html = html.replace(token, block)
        else:
            token = "@@MATHINLINE%04d@@" % i
            html = html.replace(token, '<span class="math-inline">%s</span>' % res["html"])
    return html


def strip_tags(s):
    s = re.sub(r"<[^>]+>", "", s)
    return htmlmod.unescape(s).strip()


def assign_ids_and_wrap(html, file_base, doc_counter):
    # split before every h1 so each top-level section becomes a doc
    parts = re.split(r"(?=<h1>)", html)
    result = []
    docs = []
    for part in parts:
        if not part.strip():
            continue
        m = re.match(r"<h1>(.*?)</h1>", part, flags=re.S)
        if not m:
            result.append(part)
            continue
        if file_base == "front":
            doc_id = "front-%d" % doc_counter[0]
            doc_counter[0] += 1
        else:
            doc_id = file_base
        title = strip_tags(m.group(1))
        part = part.replace(m.group(0), '<h1 id="%s">%s</h1>' % (doc_id, m.group(1)), 1)

        s_counter = [0, 0]
        sections = []

        def repl_h23(mm):
            level = int(mm.group(1))
            body = mm.group(2)
            if level == 2:
                s_counter[0] += 1
                s_counter[1] = 0
                sid = "%s-s%d" % (doc_id, s_counter[0])
                sections.append({"id": sid, "title": strip_tags(body), "level": 2})
            else:
                s_counter[1] += 1
                sid = "%s-ss%d-%d" % (doc_id, s_counter[0], s_counter[1])
            return '<h%d id="%s">%s</h%d>' % (level, sid, body, level)

        part = re.sub(r"<h([23])>(.*?)</h\1>", repl_h23, part, flags=re.S)
        part = part.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
        result.append('<section class="doc" id="doc-%s">\n%s\n</section>' % (doc_id, part))
        docs.append({"id": doc_id, "title": title, "sections": sections})
    return "\n".join(result), docs


def build_katex_css():
    dist = os.path.join(TOOLS, "node_modules", "katex", "dist")
    css = open(os.path.join(dist, "katex.min.css"), encoding="utf-8").read()

    def repl_face(m):
        block = m.group(0)
        fam = re.search(r"font-family:([^;]+);", block)
        style = re.search(r"font-style:([^;]+);", block)
        weight = re.search(r"font-weight:([^;]+);", block)
        woff2 = re.search(r"url\(fonts/(KaTeX_[^)]+\.woff2)\)", block)
        if not (fam and woff2):
            return block
        font_path = os.path.join(dist, "fonts", woff2.group(1))
        data = base64.b64encode(open(font_path, "rb").read()).decode("ascii")
        out = "@font-face{font-display:block;font-family:%s;" % fam.group(1)
        if style:
            out += "font-style:%s;" % style.group(1)
        if weight:
            out += "font-weight:%s;" % weight.group(1)
        out += 'src:url(data:font/woff2;base64,%s) format("woff2")}' % data
        return out

    return re.sub(r"@font-face\{[^}]*\}", repl_face, css)


SITE_CSS = r"""
:root{
  --teal:#0F766E; --blue:#1D4ED8; --purple:#6D28D9; --amber:#B45309; --red:#B91C1C; --gray:#4B5563;
  --ink:#1F2937; --muted:#64748B; --bg:#F3F6F5; --card:#FFFFFF; --rule:#DDE5E2;
  --teal-soft:#E7F4F1; --blue-soft:#EAF1FF; --purple-soft:#F1ECFF; --amber-soft:#FDF3E4; --red-soft:#FDECEC; --gray-soft:#F1F3F5;
  --shadow:0 10px 30px rgba(15,60,55,.08);
  --ui:"Segoe UI","Noto Sans SC","Microsoft YaHei","PingFang SC",sans-serif;
  --serif:"Noto Serif SC","Source Han Serif SC","Songti SC","SimSun",serif;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:78px}
body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--ui);line-height:1.75;-webkit-font-smoothing:antialiased}
.progress{position:fixed;top:0;left:0;height:3px;width:0;background:linear-gradient(90deg,#14B8A6,#0F766E);z-index:120;transition:width .08s linear}
.topbar{position:fixed;top:0;left:0;right:0;height:58px;display:flex;align-items:center;justify-content:space-between;padding:0 22px 0 18px;background:rgba(255,255,255,.92);backdrop-filter:blur(10px);border-bottom:1px solid var(--rule);z-index:100}
.brand{display:flex;align-items:center;gap:10px;font-weight:700;color:var(--teal);letter-spacing:.3px}
.brand-mark{width:30px;height:30px;border-radius:8px;background:var(--teal);color:#fff;display:grid;place-items:center;font-family:Georgia,serif;font-size:17px}
.top-actions{display:flex;align-items:center;gap:10px;min-width:0}
.search-box{position:relative}
.search-box input{width:min(360px,42vw);padding:8px 12px 8px 34px;border:1px solid var(--rule);border-radius:10px;background:#fff;color:var(--ink);font-size:14px;outline:none}
.search-box input:focus{border-color:var(--teal);box-shadow:0 0 0 3px rgba(15,118,110,.12)}
.search-box::before{content:"⌕";position:absolute;left:11px;top:6px;color:var(--muted);font-size:18px}
kbd{border:1px solid var(--rule);border-bottom-width:2px;border-radius:5px;padding:1px 6px;font-size:12px;color:var(--muted);background:#fff}
.icon-btn{border:1px solid var(--rule);background:#fff;color:var(--ink);border-radius:10px;height:36px;min-width:36px;padding:0 10px;cursor:pointer;font-size:14px}
.icon-btn:hover{border-color:var(--teal);color:var(--teal)}
#menuBtn{display:none}
.search-results{position:absolute;right:0;top:46px;width:min(440px,86vw);max-height:60vh;overflow:auto;background:#fff;border:1px solid var(--rule);border-radius:12px;box-shadow:var(--shadow);padding:6px;display:none;z-index:110}
.search-results.open{display:block}
.search-item{padding:9px 10px;border-radius:8px;cursor:pointer}
.search-item:hover,.search-item.active{background:var(--teal-soft)}
.search-item small{display:block;color:var(--muted);font-size:12px}
.search-empty{padding:12px;color:var(--muted)}
.sidebar{position:fixed;top:58px;bottom:0;left:0;width:292px;background:#fff;border-right:1px solid var(--rule);overflow-y:auto;padding:18px 14px 28px;z-index:90}
.side-group{margin-bottom:18px}
.side-label{font-size:12px;font-weight:700;color:var(--muted);letter-spacing:1.5px;padding:6px 10px;text-transform:uppercase}
.side-link{display:block;padding:7px 10px;border-radius:8px;color:var(--ink);text-decoration:none;font-size:14px;line-height:1.5}
.side-link:hover{background:var(--teal-soft);color:var(--teal)}
.side-link.active{background:var(--teal);color:#fff;font-weight:600}
.chap-group{margin:3px 0}
.chap-group summary{list-style:none;cursor:pointer;padding:7px 26px 7px 10px;border-radius:8px;font-size:14px;line-height:1.45;position:relative;color:var(--ink)}
.chap-group summary::-webkit-details-marker{display:none}
.chap-group summary::after{content:"+";position:absolute;right:9px;top:7px;color:var(--muted);font-weight:700}
.chap-group[open] summary::after{content:"−"}
.chap-group summary:hover{background:var(--teal-soft);color:var(--teal)}
.chap-group[open] summary{color:var(--teal);font-weight:600;background:var(--teal-soft)}
.chap-group .subs{display:none;margin:3px 0 7px 9px;padding-left:8px;border-left:2px solid var(--teal-soft)}
.chap-group[open] .subs{display:block}
.sub{display:block;padding:4px 9px;border-radius:6px;font-size:12.5px;line-height:1.45;color:var(--muted);text-decoration:none}
.sub:hover{color:var(--teal);background:var(--teal-soft)}
.sub.active{color:var(--teal);font-weight:600;background:var(--teal-soft)}
.overlay{display:none;position:fixed;inset:58px 0 0 0;background:rgba(15,23,42,.38);z-index:80}
.overlay.open{display:block}
.main{margin-left:292px;padding:0 0 60px}
.hero{background:linear-gradient(135deg,#0B5F59 0%,#0F766E 45%,#149D92 100%);color:#fff;padding:76px 52px 58px;position:relative;overflow:hidden}
.hero::before{content:"En";position:absolute;right:42px;top:-40px;font:700 280px/1 Georgia,serif;color:rgba(255,255,255,.06)}
.hero::after{content:"EST · Reading · Abstract";position:absolute;right:58px;bottom:28px;font:italic 700 24px Georgia,serif;color:rgba(255,255,255,.16)}
.hero-kicker{font-size:13px;letter-spacing:3px;text-transform:uppercase;opacity:.82;margin-bottom:12px;font-weight:600}
.hero h1{font-size:clamp(34px,5vw,62px);line-height:1.12;margin:0 0 14px;letter-spacing:-1px}
.hero h1 span{display:block;font-size:.45em;letter-spacing:2px;font-weight:500;opacity:.9;margin-top:10px}
.hero p{max-width:700px;margin:0;font-size:16px;opacity:.9}
.hero-chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:24px}
.hero-chips span{padding:5px 12px;border:1px solid rgba(255,255,255,.3);border-radius:999px;font-size:12.5px;background:rgba(255,255,255,.08)}
.hero-stats{display:flex;gap:26px;margin-top:26px;flex-wrap:wrap}
.hero-stats b{display:block;font-size:24px;line-height:1.2}
.hero-stats small{font-size:12px;opacity:.8}
.content-wrap{padding:28px 30px 0}
.doc{max-width:1040px;margin:0 auto 26px;background:var(--card);border:1px solid var(--rule);border-radius:16px;padding:38px 48px 42px;box-shadow:var(--shadow)}
.doc>h1{font-size:29px;line-height:1.3;margin:0 0 18px;padding-bottom:14px;border-bottom:2px solid var(--teal-soft);color:#123C38;letter-spacing:.2px}
.doc>blockquote{margin:0 0 22px;padding:13px 16px;border-left:4px solid var(--teal);background:var(--teal-soft);border-radius:0 10px 10px 0;color:#285651;font-size:14px}
.doc>blockquote p{margin:0}
.doc h2{font-size:21px;line-height:1.45;margin:34px 0 14px;padding-left:13px;border-left:5px solid var(--teal);color:#153E3A}
.doc h3{font-size:17px;line-height:1.5;margin:24px 0 10px;color:#234E4A}
.doc p{margin:10px 0;font-family:var(--serif);font-size:16.5px;line-height:1.95;text-align:justify}
.doc li{font-family:var(--serif);font-size:16.5px;line-height:1.9;margin:5px 0}
.doc ul,.doc ol{padding-left:1.6em;margin:10px 0}
.doc strong{color:#0B4F49}
.callout{border:1px solid;border-radius:12px;margin:18px 0;overflow:hidden;background:#fff}
.callout-title{font-weight:700;font-size:14.5px;letter-spacing:.3px;padding:9px 15px;color:#fff}
.callout>p,.callout>ul,.callout>ol{padding-left:17px;padding-right:17px}
.callout>p:first-of-type{margin-top:12px}
.callout>ul,.callout>ol{margin:10px 0 12px}
.callout>p{padding-bottom:8px;margin:8px 0}
.callout.keypoints{border-color:#BCE3DC;background:var(--teal-soft)} .callout.keypoints .callout-title{background:var(--teal)}
.callout.formula{border-color:#C7D7FF;background:var(--blue-soft)} .callout.formula .callout-title{background:var(--blue)}
.callout.method{border-color:#D7CCFF;background:var(--purple-soft)} .callout.method .callout-title{background:var(--purple)}
.callout.example{border-color:#F3D4A5;background:var(--amber-soft)} .callout.example .callout-title{background:var(--amber)}
.callout.caution{border-color:#F4CACA;background:var(--red-soft)} .callout.caution .callout-title{background:var(--red)}
.callout.note{border-color:#D7DDE2;background:var(--gray-soft)} .callout.note .callout-title{background:var(--gray)}
.callout .math-block{margin:13px 0;padding:8px 6px;overflow-x:auto}
.math-block{margin:14px 0;overflow-x:auto;overflow-y:hidden;padding:4px 0;text-align:center}
.math-inline .katex{font-size:1.03em}
.katex-display{margin:.55em 0!important}
.fig{margin:20px auto;text-align:center}
.fig img{display:block;max-width:100%;height:auto;margin:0 auto}
.fig figcaption{font-size:13.5px;color:var(--muted);margin-top:8px;line-height:1.6}
.table-wrap{overflow-x:auto;margin:16px 0;border:1px solid var(--rule);border-radius:10px}
.doc table{width:100%;border-collapse:collapse;margin:0;font-size:14.5px;line-height:1.65;min-width:520px}
.doc th{background:var(--teal-soft);color:#123C38;font-weight:700;text-align:left;padding:10px 12px;border-bottom:2px solid #BCE3DC;white-space:nowrap}
.doc td{padding:9px 12px;border-bottom:1px solid var(--rule);vertical-align:top}
.doc tr:last-child td{border-bottom:0}
.doc tbody tr:nth-child(even){background:#FAFCFB}
.answer-box{margin:14px 0 6px;border:1px dashed #B8D8D3;border-radius:12px;background:#F8FCFB}
.answer-box summary{cursor:pointer;padding:11px 14px;font-weight:700;color:var(--teal);list-style:none}
.answer-box summary::-webkit-details-marker{display:none}
.answer-box summary::before{content:"＋";margin-right:8px}
.answer-box[open] summary::before{content:"－"}
.answer-box>ol,.answer-box>p{padding:0 18px 12px;margin:0}
.back-top{position:fixed;right:24px;bottom:24px;width:42px;height:42px;border-radius:50%;border:1px solid var(--rule);background:#fff;color:var(--teal);font-size:18px;cursor:pointer;box-shadow:var(--shadow);opacity:0;pointer-events:none;transition:.2s;z-index:70}
.back-top.show{opacity:1;pointer-events:auto}
.site-foot{max-width:1040px;margin:14px auto 0;padding:0 20px;color:var(--muted);font-size:12.5px;text-align:center}
body.dark{--bg:#111827;--card:#18212E;--ink:#E5EDEB;--muted:#9CA9B8;--rule:#2B3A4A;--teal-soft:#123B37;--blue-soft:#172A55;--purple-soft:#2B2050;--amber-soft:#3D2B15;--red-soft:#441C1C;--gray-soft:#263140;--shadow:0 10px 30px rgba(0,0,0,.25)}
body.dark .topbar{background:rgba(16,24,36,.92)}
body.dark .sidebar,body.dark .icon-btn,body.dark .search-box input,body.dark .search-results,body.dark .back-top{background:#18212E;color:var(--ink)}
body.dark .doc>h1,body.dark .doc h2,body.dark .doc h3,body.dark .doc strong{color:#BDEBE4}
body.dark .doc>blockquote{color:#BBD8D4}
body.dark .doc tbody tr:nth-child(even){background:#1C2837}
body.dark .doc th{color:#D6F3EE}
body.dark .math-block,body.dark .search-item:hover,body.dark .search-item.active{color:var(--ink)}
body.dark .answer-box{background:#172522}
@media (max-width:1020px){
  .sidebar{transform:translateX(-100%);transition:transform .22s ease;box-shadow:var(--shadow)}
  .sidebar.open{transform:none}
  .main{margin-left:0}
  #menuBtn{display:inline-block}
  .topbar{padding:0 12px}
  .brand span.full{display:none}
  .content-wrap{padding:20px 16px 0}
  .doc{padding:28px 24px 32px;border-radius:14px}
  .hero{padding:54px 28px 42px}
}
@media (max-width:620px){
  .search-box input{width:42vw;padding-left:32px;font-size:13px}
  .doc{padding:22px 17px 26px}
  .doc>h1{font-size:24px}
  .doc h2{font-size:19px}
  .doc p,.doc li{font-size:15.5px;line-height:1.85}
  .hero{padding:42px 20px 34px}
  .hero-stats{gap:18px}
  .hero-stats b{font-size:20px}
  .content-wrap{padding:14px 8px 0}
  .doc{margin-bottom:16px}
}
@media print{
  .topbar,.sidebar,.overlay,.hero,.back-top,.progress,.site-foot{display:none!important}
  body{background:#fff!important;color:#111!important}
  .main{margin:0}
  .content-wrap{padding:0}
  .doc{box-shadow:none;border:0;padding:0;margin:0 0 24px;max-width:none}
  .doc h1{page-break-before:always}
  .doc:first-child h1{page-break-before:auto}
  .callout,.answer-box,.fig{break-inside:avoid}
  a{color:inherit;text-decoration:none}
}
"""

SITE_JS = r"""
(function(){
  const sidebar=document.getElementById('sidebar');
  const overlay=document.getElementById('overlay');
  const menuBtn=document.getElementById('menuBtn');
  function closeSidebar(){sidebar.classList.remove('open');overlay.classList.remove('open');}
  menuBtn.addEventListener('click',()=>{sidebar.classList.toggle('open');overlay.classList.toggle('open');});
  overlay.addEventListener('click',closeSidebar);

  /* 折叠参考答案 */
  document.querySelectorAll('.doc h2').forEach(h=>{
    if(h.textContent.trim()!=='参考答案与提示') return;
    const details=document.createElement('details');
    details.className='answer-box';
    const summary=document.createElement('summary');
    summary.textContent='展开 / 收起参考答案与提示';
    details.appendChild(summary);
    let n=h.nextElementSibling;
    const move=[];
    while(n && !/^H[123]$/.test(n.tagName)){move.push(n); n=n.nextElementSibling;}
    move.forEach(el=>details.appendChild(el));
    h.after(details);
  });

  /* 搜索索引 */
  const searchData=Array.from(document.querySelectorAll('.doc h1[id], .doc h2[id], .doc h3[id]')).map(el=>{
    const doc=el.closest('.doc'); const dh=doc?doc.querySelector('h1'):null;
    return {id:el.id, title:el.textContent.trim(), chapter:dh?dh.textContent.trim():'', level:el.tagName};
  });
  const input=document.getElementById('searchInput');
  const results=document.getElementById('searchResults');
  let active=-1, current=[];
  function renderResults(list){
    results.innerHTML='';
    if(!list.length){results.innerHTML='<div class="search-empty">没有匹配的标题</div>';results.classList.add('open');return;}
    list.forEach((it,idx)=>{
      const d=document.createElement('div'); d.className='search-item'+(idx===active?' active':'');
      const t=document.createElement('div'); t.textContent=it.title;
      const s=document.createElement('small'); s.textContent=it.chapter;
      d.appendChild(t); d.appendChild(s);
      d.addEventListener('click',()=>{location.hash='#'+it.id;results.classList.remove('open');input.blur();});
      results.appendChild(d);
    });
    results.classList.add('open');
  }
  function search(){
    const q=input.value.trim().toLowerCase();
    if(!q){results.classList.remove('open');current=[];return;}
    current=searchData.filter(it=>(it.title+' '+it.chapter).toLowerCase().includes(q)).slice(0,18);
    active=0; renderResults(current);
  }
  input.addEventListener('input',search);
  input.addEventListener('focus',()=>{if(input.value.trim()) search();});
  input.addEventListener('keydown',e=>{
    if(e.key==='Escape'){results.classList.remove('open');input.blur();return;}
    if(!current.length) return;
    if(e.key==='ArrowDown'){e.preventDefault();active=(active+1)%current.length;renderResults(current);}
    if(e.key==='ArrowUp'){e.preventDefault();active=(active-1+current.length)%current.length;renderResults(current);}
    if(e.key==='Enter'){e.preventDefault();location.hash='#'+current[active].id;results.classList.remove('open');input.blur();}
  });
  document.addEventListener('click',e=>{if(!e.target.closest('.search-box'))results.classList.remove('open');});
  document.addEventListener('keydown',e=>{
    if(e.key==='/' && !/INPUT|TEXTAREA/.test(document.activeElement.tagName)){e.preventDefault();input.focus();}
  });

  /* 主题切换 */
  const themeBtn=document.getElementById('themeBtn');
  const saved=localStorage.getItem('ces-theme');
  if(saved==='dark') document.body.classList.add('dark');
  themeBtn.addEventListener('click',()=>{
    document.body.classList.toggle('dark');
    localStorage.setItem('ces-theme',document.body.classList.contains('dark')?'dark':'light');
  });

  /* 滚动进度、返回顶部、导航高亮 */
  const progress=document.getElementById('progress');
  const backTop=document.getElementById('backTop');
  function onScroll(){
    const h=document.documentElement.scrollHeight-window.innerHeight;
    progress.style.width=(h>0?Math.min(100,window.scrollY/h*100):0)+'%';
    backTop.classList.toggle('show',window.scrollY>600);
  }
  window.addEventListener('scroll',onScroll,{passive:true}); onScroll();
  backTop.addEventListener('click',()=>window.scrollTo({top:0,behavior:'smooth'}));
  const links=Array.from(document.querySelectorAll('.side-link,.sub'));
  const targets=links.map(a=>document.getElementById(a.getAttribute('href').slice(1))).filter(Boolean);
  function openGroupForDoc(docId){
    document.querySelectorAll('.chap-group').forEach(g=>{if(g.dataset.doc===docId) g.open=true;});
  }
  const obs=new IntersectionObserver(entries=>{
    entries.forEach(en=>{
      if(!en.isIntersecting) return;
      const doc=en.target.closest('.doc');
      const docId=doc?doc.id.replace(/^doc-/,''):'';
      if(docId) openGroupForDoc(docId);
      links.forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+en.target.id));
    });
  },{rootMargin:'-15% 0px -68% 0px',threshold:0});
  targets.forEach(t=>obs.observe(t));
  document.querySelectorAll('.chap-group summary').forEach(s=>{
    s.addEventListener('click',()=>{
      const g=s.parentElement;
      setTimeout(()=>{
        g.open=true;
        const id=s.dataset.href.slice(1); const el=document.getElementById(id);
        if(el) el.scrollIntoView({behavior:'smooth',block:'start'});
        history.replaceState(null,'','#'+id);
        if(window.innerWidth<=1020) closeSidebar();
      },0);
    });
  });
  links.forEach(a=>a.addEventListener('click',()=>{if(window.innerWidth<=1020) closeSidebar();}));

  /* 打印前展开答案 */
  let opened=[];
  window.addEventListener('beforeprint',()=>{
    opened=Array.from(document.querySelectorAll('details.answer-box:not([open])'));
    opened.forEach(d=>d.open=true);
  });
  window.addEventListener('afterprint',()=>{opened.forEach(d=>d.open=false);opened=[];});
})();
"""


def build():
    all_store = []
    fragments = []
    for src_name, base in INPUTS:
        path = os.path.join(CONTENT, src_name)
        if not os.path.exists(path):
            print("skip missing:", src_name)
            continue
        text = open(path, encoding="utf-8").read().strip() + "\n"
        if base.startswith("ch"):
            num = int(base[2:])
            title = CHAPTER_TITLES[num][1]
            text = re.sub(r"^#\s+.*$", "# " + title, text, count=1, flags=re.M)
        store = []
        figs = []
        html = mm_to_html(text, store, figs)
        start = len(all_store)
        all_store.extend(store)
        fragments.append((html, base, store, start, figs))

    rendered = render_math(all_store, "all")
    body_sections = []
    docs = []
    doc_counter = [0]
    for html, base, store, start, figs in fragments:
        frag = restore_math(html, store, rendered, start)
        frag = restore_figures(frag, figs)
        wrapped, ds = assign_ids_and_wrap(frag, base, doc_counter)
        body_sections.append(wrapped)
        docs.extend(ds)
    content = "\n".join(body_sections)

    top_docs = [d for d in docs if d["id"].startswith("front")]
    lec_docs = [d for d in docs if d["id"].startswith("ch")]
    app_docs = [d for d in docs if d["id"].startswith("appendix")]

    side = ['<div class="side-group"><div class="side-label">总览</div>']
    for d in top_docs:
        side.append('<a class="side-link" href="#%s">%s</a>' % (d["id"], htmlmod.escape(d["title"])))
    side.append('</div><div class="side-group side-chapters"><div class="side-label">课程正文</div>')
    for d in lec_docs:
        side.append('<details class="chap-group" data-doc="%s"><summary data-href="#%s">%s</summary><div class="subs">' % (
            d["id"], d["id"], htmlmod.escape(d["title"])))
        for s in d["sections"]:
            side.append('<a class="sub" href="#%s">%s</a>' % (s["id"], htmlmod.escape(s["title"])))
        side.append('</div></details>')
    side.append('</div><div class="side-group"><div class="side-label">附录</div>')
    for d in app_docs:
        side.append('<a class="side-link" href="#%s">%s</a>' % (d["id"], htmlmod.escape(d["title"])))
        for s in d["sections"]:
            side.append('<a class="sub" href="#%s">%s</a>' % (s["id"], htmlmod.escape(s["title"])))
    side.append('</div>')
    sidebar_html = "\n".join(side)

    callout_count = content.count('class="callout ')
    lec_count = len(lec_docs)
    formula_count = len(all_store)
    figure_count = content.count('<figure class="fig">')
    toc_data = [{"id": d["id"], "title": d["title"], "sections": d["sections"]} for d in docs]

    katex_css = build_katex_css()
    html_out = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>化学化工专业英语复习提纲</title>
<meta name="description" content="按六份课程 PPT 顺序整理的化学化工专业英语复习提纲，含科技英语翻译方法、化学专业词汇、专业文献阅读、英文摘要写作与六个实验。">
<style>%s</style>
<style>%s</style>
</head>
<body>
<div class="progress" id="progress"></div>
<header class="topbar">
  <button class="icon-btn" id="menuBtn" aria-label="打开目录">☰</button>
  <div class="brand"><span class="brand-mark">E</span><span>化学化工专业英语复习提纲</span><span class="full" style="color:var(--muted);font-weight:400;font-size:12px">· 三编二十三章</span></div>
  <div class="top-actions">
    <div class="search-box">
      <input id="searchInput" type="search" placeholder="搜索知识点 / 标题（按 / 聚焦）" autocomplete="off">
      <div class="search-results" id="searchResults"></div>
    </div>
    <button class="icon-btn" id="themeBtn" title="切换明暗主题">◐</button>
  </div>
</header>
<aside class="sidebar" id="sidebar">%s</aside>
<div class="overlay" id="overlay"></div>
<main class="main">
  <section class="hero">
    <div class="hero-kicker">Chemistry &amp; Chemical Engineering English · Review Notes</div>
    <h1>化学化工专业英语复习提纲<span>按六份课程 PPT 顺序整理</span></h1>
    <p>覆盖科技英语翻译方法九章、化学专业词汇与无机命名、六单元五十七课专业文献、英文摘要写作与六个物理化学实验，附术语、句型、公式与自测索引。</p>
    <div class="hero-chips"><span>翻译方法</span><span>化学构词与命名</span><span>文献阅读</span><span>英文摘要</span><span>实验英语</span><span>术语速查</span></div>
    <div class="hero-stats">
      <div><b>%d</b><small>章正文</small></div>
      <div><b>%d</b><small>处公式</small></div>
      <div><b>%d</b><small>幅插图</small></div>
      <div><b>%d</b><small>个提示框</small></div>
      <div><b>%d</b><small>个实验</small></div>
    </div>
  </section>
  <div class="content-wrap">
%s
  </div>
  <footer class="site-foot">化学化工专业英语复习提纲 · 依据六份课程 PPT 整理 · 公式由 KaTeX 静态渲染，插图内嵌，可离线阅读</footer>
</main>
<button class="back-top" id="backTop" aria-label="返回顶部">↑</button>
<script>window.__SEARCH_DATA__=%s;</script>
<script>%s</script>
</body>
</html>
""" % (katex_css, SITE_CSS, sidebar_html, lec_count, formula_count, figure_count, callout_count, 6, content, json.dumps(toc_data, ensure_ascii=False), SITE_JS)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html_out)
    print("HTML saved: %s (%.0f KB), docs=%d, formulas=%d" % (OUT, len(html_out.encode("utf-8")) / 1024, len(docs), formula_count))
    # 保存目录结构供核验
    with open(os.path.join(WORK, "html_toc.json"), "w", encoding="utf-8") as f:
        json.dump(toc_data, f, ensure_ascii=False, indent=2)


if __name__ == "__main__":
    build()
