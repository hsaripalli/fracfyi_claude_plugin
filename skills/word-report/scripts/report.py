from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

INK, SOFT, LINE = RGBColor(0x1A, 0x1A, 0x1A), RGBColor(0x52, 0x52, 0x5B), "E5E5E5"
FONT = "Arial"


def _font(fonts):
    for key in ("asciiTheme", "hAnsiTheme", "eastAsiaTheme", "cstheme"):
        fonts.attrib.pop(qn(f"w:{key}"), None)
    for key in ("ascii", "hAnsi", "eastAsia", "cs"):
        fonts.set(qn(f"w:{key}"), FONT)


def _style(doc, name, size, bold=False, color=INK, before=0, after=6):
    style = doc.styles[name]
    style.font.name, style.font.size, style.font.bold, style.font.italic = FONT, Pt(size), bold, False
    style.font.color.rgb = color
    link = style.element.find(qn("w:link"))
    if link is not None:
        style.element.remove(link)
    _font(style.element.get_or_add_rPr().get_or_add_rFonts())
    style.paragraph_format.space_before, style.paragraph_format.space_after = Pt(before), Pt(after)


def _page_number(paragraph):
    for kind, text in (("begin", None), (None, "PAGE"), ("end", None)):
        run = paragraph.add_run()
        run.font.size, run.font.color.rgb = Pt(9), SOFT
        item = OxmlElement("w:fldChar" if kind else "w:instrText")
        if kind:
            item.set(qn("w:fldCharType"), kind)
        else:
            item.text = text
        run._r.append(item)


def new_report(title, subtitle):
    doc = Document()
    section = doc.sections[0]
    section.page_width, section.page_height = Inches(8.5), Inches(11)
    section.left_margin = section.right_margin = section.top_margin = section.bottom_margin = Inches(1)
    _font(next(doc.styles.element.iter(qn("w:docDefaults"))).find(f".//{qn('w:rFonts')}"))
    _style(doc, "Normal", 11)
    _style(doc, "Title", 22, bold=True, after=2)
    _style(doc, "Subtitle", 11, color=SOFT, after=16)
    _style(doc, "Heading 1", 14, bold=True, before=18)
    _style(doc, "Heading 2", 12, bold=True, before=12, after=4)
    _style(doc, "Caption", 9, color=SOFT, after=12)
    border = doc.styles["Title"].element.get_or_add_pPr().find(qn("w:pBdr"))
    if border is not None:
        border.getparent().remove(border)
    doc.core_properties.title, doc.core_properties.author = title, "frac.fyi"
    doc.add_paragraph(title, style="Title")
    doc.add_paragraph(subtitle, style="Subtitle")
    footer = section.footer.paragraphs[0]
    footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    _page_number(footer)
    return doc


def heading(doc, text, level=1):
    doc.add_heading(text, level)


def text(doc, value):
    doc.add_paragraph(value)


def summary(doc, sentences):
    heading(doc, "Summary")
    text(doc, " ".join(sentences))


def figure(doc, path, caption):
    doc.add_picture(path, width=Inches(6.5))
    doc.paragraphs[-1].paragraph_format.keep_with_next = True
    doc.add_paragraph(caption, style="Caption")


def _rule(cell, edge, color, size="6"):
    borders = cell._tc.get_or_add_tcPr().find(qn("w:tcBorders"))
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        cell._tc.get_or_add_tcPr().append(borders)
    line = OxmlElement(f"w:{edge}")
    for key, value in (("val", "single"), ("sz", size), ("space", "0"), ("color", color)):
        line.set(qn(f"w:{key}"), value)
    borders.append(line)


def table(doc, columns, rows, decimals=1):
    """Numbers are right-aligned. Pass licences and other ids as text."""
    made = doc.add_table(rows=0, cols=len(columns))
    made.alignment = WD_TABLE_ALIGNMENT.CENTER
    numeric = [bool(rows) and all(isinstance(row[i], (int, float)) for row in rows) for i in range(len(columns))]
    for index, row in enumerate([columns, *rows]):
        cells = made.add_row().cells
        for i, value in enumerate(row):
            shown = f"{value:,.{decimals}f}" if isinstance(value, float) else f"{value:,}" if isinstance(value, int) else str(value)
            paragraph = cells[i].paragraphs[0]
            paragraph.paragraph_format.space_before = paragraph.paragraph_format.space_after = Pt(3)
            paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT if numeric[i] else WD_ALIGN_PARAGRAPH.LEFT
            run = paragraph.add_run(shown)
            run.font.size, run.font.bold = Pt(10), index == 0
            run.font.color.rgb = SOFT if index == 0 else INK
            _rule(cells[i], "bottom", "1A1A1A" if index == 0 else LINE)
    header = made.rows[0]._tr.get_or_add_trPr()
    header.append(OxmlElement("w:tblHeader"))
    for made_row in made.rows:
        made_row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    doc.add_paragraph().paragraph_format.space_after = Pt(6)


def notes(doc, items):
    heading(doc, "Notes")
    for item in items:
        doc.add_paragraph(item, style="List Bullet")
