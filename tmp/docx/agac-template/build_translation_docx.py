from __future__ import annotations

import re
import shutil
import zipfile
from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory

from docx import Document
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(r"C:\Users\bhsn5\Projects\앱인토스")
REFERENCE = ROOT / "tmp" / "docx" / "agac-template" / "reference.docx"
SOURCE_TEXT = ROOT / "2026_Aug_Cognitive_impairment_Report_of_IE_국문번역.txt"
INTERMEDIATE = ROOT / "tmp" / "docx" / "agac-template" / "translation-intermediate.docx"
OUTPUT = ROOT / "인지장애와_노인의_지속적인_인권_행사_국문번역본.docx"

W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
R_NS = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
CT_NS = "http://schemas.openxmlformats.org/package/2006/content-types"
PR_NS = "http://schemas.openxmlformats.org/package/2006/relationships"


def set_run_font(run, size=12, bold=None, italic=None, color="000000"):
    run.font.name = "맑은 고딕"
    run.font.size = Pt(size)
    run.font.color.rgb = RGBColor.from_string(color)
    if bold is not None:
        run.bold = bold
    if italic is not None:
        run.italic = italic
    rpr = run._element.get_or_add_rPr()
    rfonts = rpr.rFonts
    if rfonts is None:
        rfonts = OxmlElement("w:rFonts")
        rpr.insert(0, rfonts)
    for attr in ("ascii", "hAnsi", "eastAsia", "cs"):
        rfonts.set(qn(f"w:{attr}"), "맑은 고딕")


def set_spacing(paragraph, before=0, after=0, line=1.5):
    fmt = paragraph.paragraph_format
    fmt.space_before = Pt(before)
    fmt.space_after = Pt(after)
    fmt.line_spacing = line


def shade_paragraph(paragraph):
    ppr = paragraph._p.get_or_add_pPr()
    shd = ppr.find(qn("w:shd"))
    if shd is None:
        shd = OxmlElement("w:shd")
        ppr.append(shd)
    shd.set(qn("w:val"), "pct15")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "FFFFFF")


def add_text_paragraph(doc, text="", *, align=None, size=12, bold=False,
                       italic=False, before=0, after=0, line=1.5,
                       style=None, left_indent=None, keep=False):
    p = doc.add_paragraph()
    if style:
        try:
            p.style = style
        except (KeyError, ValueError):
            pass
    if align is not None:
        p.alignment = align
    set_spacing(p, before, after, line)
    if left_indent is not None:
        p.paragraph_format.left_indent = Inches(left_indent)
    p.paragraph_format.keep_with_next = keep
    if text:
        r = p.add_run(text)
        set_run_font(r, size=size, bold=bold, italic=italic)
    return p


def ensure_title_style(doc):
    try:
        style = doc.styles["Title"]
    except KeyError:
        style = doc.styles.add_style("Title", WD_STYLE_TYPE.PARAGRAPH)
    style.font.name = "맑은 고딕"
    style.font.size = Pt(14)
    style.font.bold = True
    style.font.color.rgb = RGBColor(0, 0, 0)
    style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
    style.paragraph_format.space_before = Pt(0)
    style.paragraph_format.space_after = Pt(6)
    style.paragraph_format.line_spacing = 1.5
    return style


def clear_body_keep_sectpr(doc):
    body = doc._element.body
    sectpr = body.sectPr
    for child in list(body):
        if child is not sectpr:
            body.remove(child)


def split_source(text):
    lines = [line.rstrip() for line in text.replace("\r\n", "\n").split("\n")]
    start = next(i for i, line in enumerate(lines) if line.startswith("I. 서론"))
    body = [line.strip() for line in lines[start:] if line.strip()]
    footnotes = {}
    clean_body = []
    for line in body:
        m = re.match(r"^([¹²³])\s*(.+)$", line)
        if m:
            footnotes[m.group(1)] = m.group(2)
        else:
            clean_body.append(line)
    return clean_body, footnotes


def add_body_paragraph(doc, text, body_style):
    p = doc.add_paragraph()
    if body_style:
        p.style = body_style
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    set_spacing(p, 0, 0, 1.5)
    p.paragraph_format.widow_control = True

    parts = re.split(r"([¹²³])", text)
    marker_map = {"¹": "[[FN1]]", "²": "[[FN2]]", "³": "[[FN3]]"}
    for part in parts:
        if not part:
            continue
        run = p.add_run(marker_map.get(part, part))
        set_run_font(run, size=12)
    return p


def add_heading(doc, text, level):
    if level == 1:
        p = add_text_paragraph(
            doc, text, size=12, bold=True, before=12, after=6,
            line=1.5, keep=True
        )
    else:
        p = add_text_paragraph(
            doc, text, size=12, bold=True, before=12, after=6,
            line=1.5, left_indent=0.25, keep=True
        )
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    return p


def build_document():
    doc = Document(str(REFERENCE))
    ensure_title_style(doc)
    line_paragraph = deepcopy(doc.paragraphs[8]._p)
    clear_body_keep_sectpr(doc)

    section = doc.sections[0]
    section.page_width = Inches(8.268)
    section.page_height = Inches(11.693)
    section.left_margin = Inches(1.0)
    section.right_margin = Inches(1.0)
    section.top_margin = Inches(1.18125)
    section.bottom_margin = Inches(1.0)
    section.header_distance = Inches(0.59097)
    section.footer_distance = Inches(0.68889)

    add_text_paragraph(doc, "A/HRC/63/35", size=12, line=1.5)
    add_text_paragraph(doc, "", line=1.0)

    title = add_text_paragraph(
        doc, "인지장애와 노인의 지속적인 인권 행사",
        align=WD_ALIGN_PARAGRAPH.CENTER, size=14, bold=True,
        after=4, line=1.5, style="Title"
    )
    shade_paragraph(title)
    add_text_paragraph(
        doc,
        "Cognitive impairment and the continuing exercise of human rights by older persons",
        align=WD_ALIGN_PARAGRAPH.CENTER, size=12, after=2, line=1.5
    )
    add_text_paragraph(
        doc, "(August 5, 2026)", align=WD_ALIGN_PARAGRAPH.CENTER,
        size=12, after=12, line=1.5
    )
    add_text_paragraph(
        doc, "즈베즈단 피르토셰크, 노인의 모든 인권 향유에 관한 독립 전문가",
        size=12, after=0, line=1.5
    )
    add_text_paragraph(
        doc,
        "(Zvezdan Pirtošek, Independent Expert on the enjoyment of all human rights by older persons)",
        size=12, after=4, line=1.5
    )
    doc._element.body.insert(len(doc._element.body) - 1, line_paragraph)

    add_text_paragraph(doc, "문서 정보(Document information)", size=12, bold=True, before=6, after=2)
    add_text_paragraph(doc, "인권이사회 제63차 회기(2026년 9월 7일-10월 9일)", size=12)
    add_text_paragraph(doc, "의제 3: 개발권을 포함한 모든 인권, 즉 시민적·정치적·경제적·사회적·문화적 권리의 증진과 보호", size=12)
    add_text_paragraph(doc, "배포: 일반 | 2026년 8월 5일 | 원문: 영어", size=12, after=5)
    add_text_paragraph(
        doc,
        "* 제출자의 통제 범위를 벗어난 사정으로 인해 본 문서를 표준 발행일 이후에 발행하기로 합의하였다.",
        size=9, italic=True, after=8, line=1.25
    )
    add_text_paragraph(doc, "요약(Summary)", size=12, bold=True, italic=True, after=2)
    add_text_paragraph(
        doc,
        "현 보고서는 인권이사회 결의안 60/11에 따라 제출된 것으로, 노인의 모든 인권 향유에 관한 독립 전문가 즈베즈단 피르토셰크가 인지장애의 맥락에서 노인의 인권 행사를 검토한다.",
        size=12, line=1.5
    ).alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    page_break = doc.add_paragraph()
    page_break.add_run().add_break(WD_BREAK.PAGE)

    body_lines, _ = split_source(SOURCE_TEXT.read_text(encoding="utf-8"))
    contents = [line for line in body_lines if re.match(r"^(?:[IVX]+\.|[A-J]\.)\s", line)]
    add_text_paragraph(doc, "목차(Contents)", size=12, bold=True, after=6, keep=True)
    for item in contents:
        is_sub = bool(re.match(r"^[A-J]\.\s", item))
        p = add_text_paragraph(
            doc, item, size=12, bold=not is_sub, line=1.35,
            after=0, left_indent=0.35 if is_sub else 0.0
        )
        p.paragraph_format.keep_together = True

    page_break = doc.add_paragraph()
    page_break.add_run().add_break(WD_BREAK.PAGE)

    try:
        body_style = doc.styles["본문(아셈)"]
    except KeyError:
        body_style = None

    for line in body_lines:
        if re.match(r"^[IVX]+\.\s", line):
            add_heading(doc, line, 1)
        elif re.match(r"^[A-J]\.\s", line):
            add_heading(doc, line, 2)
        elif re.match(r"^\d+\.\s", line):
            add_body_paragraph(doc, line, body_style)
        else:
            add_body_paragraph(doc, line, body_style)

    INTERMEDIATE.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(INTERMEDIATE))


def xml_parse(path):
    from lxml import etree
    return etree.parse(str(path))


def xml_write(tree, path):
    tree.write(str(path), xml_declaration=True, encoding="UTF-8", standalone="yes")


def patch_footnotes():
    from lxml import etree

    with TemporaryDirectory(prefix="agac-docx-") as temp:
        temp_path = Path(temp)
        with zipfile.ZipFile(INTERMEDIATE, "r") as zf:
            zf.extractall(temp_path)

        document_path = temp_path / "word" / "document.xml"
        tree = xml_parse(document_path)
        root = tree.getroot()
        ns = {"w": W_NS}
        for idx in (1, 2, 3):
            marker = f"[[FN{idx}]]"
            matches = root.xpath(f'.//w:t[text()="{marker}"]', namespaces=ns)
            if len(matches) != 1:
                raise RuntimeError(f"Expected one marker {marker}, found {len(matches)}")
            old_r = matches[0].getparent()
            new_r = etree.Element(f"{{{W_NS}}}r")
            rpr = etree.SubElement(new_r, f"{{{W_NS}}}rPr")
            rstyle = etree.SubElement(rpr, f"{{{W_NS}}}rStyle")
            rstyle.set(f"{{{W_NS}}}val", "aa")
            ref = etree.SubElement(new_r, f"{{{W_NS}}}footnoteReference")
            ref.set(f"{{{W_NS}}}id", str(idx))
            old_r.getparent().replace(old_r, new_r)
        xml_write(tree, document_path)

        footnotes_path = temp_path / "word" / "footnotes.xml"
        ftree = xml_parse(footnotes_path)
        froot = ftree.getroot()
        for node in list(froot):
            note_id = node.get(f"{{{W_NS}}}id")
            if note_id not in ("-1", "0"):
                froot.remove(node)

        note_texts = {
            1: "A/72/55, 부록.",
            2: "A/HRC/51/27, 제33-37항 및 제62-68항.",
            3: "A/81/177.",
        }
        for idx, note_text in note_texts.items():
            fn = etree.SubElement(froot, f"{{{W_NS}}}footnote")
            fn.set(f"{{{W_NS}}}id", str(idx))
            p = etree.SubElement(fn, f"{{{W_NS}}}p")
            ppr = etree.SubElement(p, f"{{{W_NS}}}pPr")
            pstyle = etree.SubElement(ppr, f"{{{W_NS}}}pStyle")
            pstyle.set(f"{{{W_NS}}}val", "a9")
            r = etree.SubElement(p, f"{{{W_NS}}}r")
            rpr = etree.SubElement(r, f"{{{W_NS}}}rPr")
            rstyle = etree.SubElement(rpr, f"{{{W_NS}}}rStyle")
            rstyle.set(f"{{{W_NS}}}val", "aa")
            ref = etree.SubElement(r, f"{{{W_NS}}}footnoteRef")
            r2 = etree.SubElement(p, f"{{{W_NS}}}r")
            t = etree.SubElement(r2, f"{{{W_NS}}}t")
            t.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
            t.text = " " + note_text
        xml_write(ftree, footnotes_path)

        settings_path = temp_path / "word" / "settings.xml"
        stree = xml_parse(settings_path)
        sroot = stree.getroot()
        update = sroot.find(f"{{{W_NS}}}updateFields")
        if update is None:
            update = etree.SubElement(sroot, f"{{{W_NS}}}updateFields")
        update.set(f"{{{W_NS}}}val", "true")
        xml_write(stree, settings_path)

        if OUTPUT.exists():
            OUTPUT.unlink()
        with zipfile.ZipFile(OUTPUT, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for path in sorted(temp_path.rglob("*")):
                if path.is_file():
                    zf.write(path, path.relative_to(temp_path).as_posix())


if __name__ == "__main__":
    build_document()
    shutil.copyfile(INTERMEDIATE, OUTPUT)
    print(OUTPUT)
