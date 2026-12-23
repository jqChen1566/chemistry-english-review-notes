from pathlib import Path
import json
import re
import sys

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "source_ppt"
OUT = ROOT / "source"
WORK = ROOT / "work"

FILES = [
    ("main_translation.pptx", "main_translation", "Specialized English-zhuyi2025.pptx"),
    ("part2_reading_2025.pptx", "part2_reading_2025", "化学化工专业英语第二、三部分-2025.pptx"),
    ("part2_reading_early.pptx", "part2_reading_early", "化学化工专业英语第二、三部分-3.pptx"),
    ("lab_cooling.pptx", "lab_cooling", "Cooling curve of two components alloy system-1.pptx"),
    ("lab_saponification.pptx", "lab_saponification", "Determination of Rate Constant of Saponification of Ethyl.pptx"),
    ("lab_waterbath.pptx", "lab_waterbath", "Evaluation of Thermostatically-Controlled Water Bath.pptx"),
]
MATH_NS = "{http://schemas.openxmlformats.org/officeDocument/2006/math}"


def math_texts(shape):
    root = shape.element
    parts = []
    for node in root.iter(MATH_NS + "t"):
        value = (node.text or "").strip()
        if value:
            parts.append(value)
    return " ".join(parts)


def shape_content(shape):
    blocks = []
    if shape.has_text_frame:
        paras = []
        for p in shape.text_frame.paragraphs:
            value = "".join(run.text for run in p.runs).strip()
            if value:
                paras.append(value)
        text = "\n".join(paras).strip()
        if text:
            blocks.append({"kind": "text", "text": text})
        mt = math_texts(shape)
        if mt:
            blocks.append({"kind": "math", "text": mt})
    if getattr(shape, "has_table", False) and shape.has_table:
        rows = []
        for row in shape.table.rows:
            rows.append(" | ".join(cell.text.replace("\n", " ").strip() for cell in row.cells))
        blocks.append({"kind": "table", "text": "\n".join(rows)})
    if getattr(shape, "has_chart", False) and shape.has_chart:
        blocks.append({"kind": "chart", "text": "[chart]"})
    if shape.shape_type == MSO_SHAPE_TYPE.GROUP:
        for child in shape.shapes:
            blocks.extend(shape_content(child))
    return blocks


def extract(path, slug):
    prs = Presentation(str(path))
    img_dir = OUT / slug / "images"
    img_dir.mkdir(parents=True, exist_ok=True)
    slides = []
    for idx, slide in enumerate(prs.slides, 1):
        blocks = []
        pictures = []
        for shape in slide.shapes:
            blocks.extend(shape_content(shape))
            if shape.shape_type == MSO_SHAPE_TYPE.PICTURE:
                try:
                    image = shape.image
                except Exception:
                    continue
                ext = image.ext
                name = f"slide{idx:03d}_img{len(pictures) + 1}.{ext}"
                (img_dir / name).write_bytes(image.blob)
                pictures.append({"file": name, "ext": ext, "width": image.size[0], "height": image.size[1]})
        notes = ""
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame is not None:
            notes = slide.notes_slide.notes_text_frame.text.strip()
        slides.append({
            "index": idx,
            "blocks": blocks,
            "pictures": pictures,
            "notes": notes,
        })
    record = {
        "slug": slug,
        "source": FILES_BY_SLUG[slug],
        "slide_width": prs.slide_width,
        "slide_height": prs.slide_height,
        "count": len(slides),
        "slides": slides,
    }
    (OUT / slug).mkdir(parents=True, exist_ok=True)
    (OUT / slug / "slides.json").write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding="utf-8")
    lines = [f"# {slug}", "", f"原文件：{FILES_BY_SLUG[slug]}", f"页数：{len(slides)}", ""]
    for s in slides:
        lines.append(f"## Slide {s['index']}")
        lines.append("")
        for b in s["blocks"]:
            tag = {"text": "", "math": "[MATH] ", "table": "[TABLE] ", "chart": "[CHART] "}[b["kind"]]
            lines.append(tag + b["text"])
            lines.append("")
        if s["pictures"]:
            lines.append("图片：" + "、".join(p["file"] for p in s["pictures"]))
            lines.append("")
        if s["notes"]:
            lines.append("备注：" + s["notes"])
            lines.append("")
    (OUT / slug / "slides.md").write_text("\n".join(lines), encoding="utf-8")
    return record


def norm(record):
    out = []
    for s in record["slides"]:
        text = "\n".join(b["text"] for b in s["blocks"] if b["kind"] in ("text", "math", "table"))
        out.append(re.sub(r"\s+", " ", text).strip())
    return out


def main():
    global FILES_BY_SLUG
    FILES_BY_SLUG = {slug: source for _, slug, source in FILES}
    OUT.mkdir(parents=True, exist_ok=True)
    WORK.mkdir(parents=True, exist_ok=True)
    records = []
    for filename, slug, _ in FILES:
        record = extract(SRC / filename, slug)
        records.append(record)
        print(f"{slug}: {record['count']} slides")
    (OUT / "slides_all.json").write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")

    early = next(r for r in records if r["slug"] == "part2_reading_early")
    revised = next(r for r in records if r["slug"] == "part2_reading_2025")
    a = norm(early)
    b = norm(revised)
    diff = ["# part2_reading_early vs part2_reading_2025", ""]
    for i in range(max(len(a), len(b))):
        ta = a[i] if i < len(a) else ""
        tb = b[i] if i < len(b) else ""
        if ta != tb:
            diff.append(f"## Slide {i + 1}")
            diff.append("早期版：")
            diff.append(ta)
            diff.append("")
            diff.append("2025版：")
            diff.append(tb)
            diff.append("")
    (WORK / "part2_diff.txt").write_text("\n".join(diff), encoding="utf-8")
    print("diff slides:", sum(1 for i in range(max(len(a), len(b))) if (a[i] if i < len(a) else "") != (b[i] if i < len(b) else "")))


if __name__ == "__main__":
    main()
