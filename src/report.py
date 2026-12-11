"""Export two structured A4 academic PDF reports (report-zh-en.pdf and
report-en.pdf) from the single source report_content.py with mixed SimSun /
Times New Roman typography and 300 DPI scientific figures.
"""
from pathlib import Path
import os
import re
from xml.sax.saxutils import escape

from PIL import Image as PILImage
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    HRFlowable,
    Image,
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from report_content import META, SECTIONS, SOURCES

ROOT = Path(__file__).resolve().parents[1]
FONT = Path(os.getenv("ELECTRODE_FONT_DIR", r"C:\Windows\Fonts"))

# Font glyph-safe replacements and structured math markup for ReportLab XML
MATH_SUB_TOKENS = [
    ("F_E,mean", '<font name="LatinItalic">F</font><sub>E,mean</sub>'),
    ("F_B,z", '<font name="LatinItalic">F</font><sub>B,z</sub>'),
    ("F_pair", '<font name="LatinItalic">F</font><sub>pair</sub>'),
    ("F_mean", '<font name="LatinItalic">F</font><sub>mean</sub>'),
    ("E_total", '<font name="LatinItalic">E</font><sub>total</sub>'),
    ("F_B", '<font name="LatinItalic">F</font><sub>B</sub>'),
    ("F_E", '<font name="LatinItalic">F</font><sub>E</sub>'),
    ("E_z", '<font name="LatinItalic">E</font><sub>z</sub>'),
    ("B_z", '<font name="LatinItalic">B</font><sub>z</sub>'),
    ("B_∥", '<font name="LatinItalic">B</font><sub><font name="Song">∥</font></sub>'),
    ("v_⊥", '<font name="LatinItalic">v</font><sub><font name="Song">⊥</font></sub>'),
    ("v_∥", '<font name="LatinItalic">v</font><sub><font name="Song">∥</font></sub>'),
    ("v_z", '<font name="LatinItalic">v</font><sub>z</sub>'),
    ("v_y", '<font name="LatinItalic">v</font><sub>y</sub>'),
    ("λ_D", '<font name="LatinItalic">λ</font><sub>D</sub>'),
    ("ψ_d", '<font name="LatinItalic">ψ</font><sub>d</sub>'),
    ("r_c", '<font name="LatinItalic">r</font><sub>c</sub>'),
    ("T_c", '<font name="LatinItalic">T</font><sub>c</sub>'),
    ("ω_c", '<font name="LatinItalic">ω</font><sub>c</sub>'),
    ("a_B", '<font name="LatinItalic">a</font><sub>B</sub>'),
    ("k_B", '<font name="LatinItalic">k</font><sub>B</sub>'),
    ("ε_r", '<font name="LatinItalic">ε</font><sub>r</sub>'),
    ("ρ_ion", '<font name="LatinItalic">ρ</font><sub>ion</sub>'),
]

SUP_MAP = str.maketrans("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻", "0123456789+-")
SUB_MAP = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")

# Characters present in SimSun but absent in Times New Roman
SONG_RUN_RE = re.compile(r"([\u2e80-\u9fff\u3000-\u303f\uff00-\uffef\u2460-\u2473∈∥⊥]+)")
SUP_RUN_RE = re.compile(r"([⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻]+)")
SUB_RUN_RE = re.compile(r"([₀₁₂₃₄₅₆₇₈₉]+)")


def setup_font():
    pdfmetrics.registerFont(TTFont("Latin", FONT / "times.ttf"))
    pdfmetrics.registerFont(TTFont("LatinBold", FONT / "timesbd.ttf"))
    pdfmetrics.registerFont(TTFont("LatinItalic", FONT / "timesi.ttf"))
    pdfmetrics.registerFont(TTFont("Song", FONT / "simsun.ttc", subfontIndex=0))


def to_rl_markup(text):
    """Convert plain Unicode scientific prose into glyph-safe ReportLab XML."""
    clean = (
        text.replace("≪", "<<")
        .replace("∓", "-/+")
        .replace("ẑ", "z_hat_tok")
    )
    # Protect math tokens before XML-escaping and font-splitting
    placeholders = {}
    for idx, (tok, xml) in enumerate(MATH_SUB_TOKENS):
        if tok in clean:
            key = f"@@M{idx}@@"
            clean = clean.replace(tok, key)
            placeholders[key] = xml
    if "z_hat_tok" in clean:
        key = "@@ZHAT@@"
        clean = clean.replace("z_hat_tok", key)
        placeholders[key] = '<font name="LatinBold">z</font>'

    # Split into CJK/SimSun runs vs Latin runs
    parts = SONG_RUN_RE.split(clean)
    out = []
    for idx, part in enumerate(parts):
        if not part:
            continue
        if idx % 2 == 1:
            out.append(f'<font name="Song">{escape(part)}</font>')
        else:
            seg = escape(part)
            seg = SUP_RUN_RE.sub(
                lambda m: f"<super>{m.group(1).translate(SUP_MAP)}</super>", seg
            )
            seg = SUB_RUN_RE.sub(
                lambda m: f"<sub>{m.group(1).translate(SUB_MAP)}</sub>", seg
            )
            out.append(seg)
    markup = "".join(out)
    for key, xml in placeholders.items():
        markup = markup.replace(key, xml)
    return markup


def styled(
    text,
    size=10.5,
    leading=15.5,
    space_before=0,
    space_after=6,
    bold=False,
    color=colors.black,
    align=TA_LEFT,
    left_indent=0,
    keep_with_next=False,
):
    has_cjk = bool(SONG_RUN_RE.search(text))
    base_font = "LatinBold" if bold else "Latin"
    style = ParagraphStyle(
        "report",
        fontName=base_font,
        fontSize=size,
        leading=leading,
        spaceBefore=space_before,
        spaceAfter=space_after,
        textColor=color,
        alignment=align,
        leftIndent=left_indent,
        keepWithNext=keep_with_next,
        wordWrap="CJK" if has_cjk else None,
    )
    return Paragraph(to_rl_markup(text), style)


def callout_box(label, body_text, accent_color, bg_color):
    inner = [
        styled(label, size=8.5, leading=12, space_after=3, bold=True, color=accent_color),
        styled(body_text, size=9.5, leading=14.2, space_after=0, color=colors.HexColor("#111111")),
    ]
    tbl = Table([[inner]], colWidths=[493], hAlign="LEFT")
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), bg_color),
                ("LINEBEFORE", (0, 0), (0, -1), 2.5, accent_color),
                ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#d5d5d5")),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
                ("LEFTPADDING", (0, 0), (-1, -1), 10),
                ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ]
        )
    )
    return tbl


def equation_box(eq_text):
    p = styled(eq_text, size=10.5, leading=15, space_after=0, align=TA_CENTER)
    tbl = Table([[p]], colWidths=[493], hAlign="LEFT")
    tbl.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#f7f7f7")),
                ("LINEABOVE", (0, 0), (-1, 0), 0.6, colors.HexColor("#cccccc")),
                ("LINEBELOW", (0, -1), (-1, -1), 0.6, colors.HexColor("#cccccc")),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
                ("LEFTPADDING", (0, 0), (-1, -1), 8),
                ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ]
        )
    )
    return tbl


def academic_table(rows, col_widths, caption, footnote=None):
    data = [
        [styled(cell, size=8.5, leading=11.5, space_after=0, bold=(r == 0)) for cell in row]
        for r, row in enumerate(rows)
    ]
    grid = Table(data, colWidths=col_widths, hAlign="LEFT", repeatRows=1)
    grid.setStyle(
        TableStyle(
            [
                ("LINEABOVE", (0, 0), (-1, 0), 1.3, colors.black),
                ("LINEBELOW", (0, 0), (-1, 0), 0.8, colors.black),
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f7f7f7")),
                ("LINEBELOW", (0, 1), (-1, -2), 0.35, colors.HexColor("#d5d5d5")),
                ("LINEBELOW", (0, -1), (-1, -1), 1.3, colors.black),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("LEFTPADDING", (0, 0), (-1, -1), 4),
                ("RIGHTPADDING", (0, 0), (-1, -1), 4),
            ]
        )
    )
    items = [
        Spacer(1, 4),
        styled(caption, size=9.2, leading=13, space_after=4, bold=True, keep_with_next=True),
        grid,
    ]
    if footnote:
        items.append(
            styled(
                footnote,
                size=8.2,
                leading=11.5,
                space_before=3,
                space_after=6,
                color=colors.HexColor("#444444"),
            )
        )
    else:
        items.append(Spacer(1, 8))
    return KeepTogether(items)


def build(lang):
    zh = lang == "zh-en"
    meta = META[lang]
    journal_red = colors.HexColor("#b31b1b")
    ink_dark = colors.HexColor("#111111")
    muted = colors.HexColor("#444444")
    surface = colors.HexColor("#f7f7f7")

    story = [
        styled(meta["kicker"], size=8.5, leading=12, space_after=4, bold=True, color=journal_red),
        styled(meta["title"], size=18.5 if zh else 16.5, leading=24 if zh else 21, space_after=5, bold=True),
        styled(meta["subtitle"], size=10.5, leading=15, space_after=10, color=muted),
        callout_box(meta["question_label"], meta["question"], journal_red, surface),
        Spacer(1, 8),
        callout_box(meta["abstract_label"], meta["abstract"], ink_dark, surface),
        Spacer(1, 10),
        HRFlowable(width="100%", thickness=1.4, color=colors.black, spaceBefore=0, spaceAfter=10),
    ]

    for sec in SECTIONS:
        if sec.get("page_break_pdf"):
            story.append(PageBreak())
        heading = f'{sec["num"]}. {sec["title_zh"] if zh else sec["title_en"]}'
        story.append(
            styled(heading, size=14, leading=19, space_before=4, space_after=6, bold=True, keep_with_next=True)
        )
        story.append(
            HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#c6ccd3"), spaceBefore=0, spaceAfter=6)
        )

        for block in sec["blocks"]:
            btype = block["type"]
            if btype == "h3":
                story.append(
                    styled(
                        block["zh"] if zh else block["en"],
                        size=11.5,
                        leading=16,
                        space_before=8,
                        space_after=4,
                        bold=True,
                        keep_with_next=True,
                    )
                )
            elif btype == "p":
                story.append(styled(block["zh"] if zh else block["en"], size=10.2, leading=15.5, space_after=6))
            elif btype == "equation":
                story.append(Spacer(1, 2))
                story.append(equation_box(block["zh"] if zh else block["en"]))
                story.append(Spacer(1, 6))
            elif btype == "bullets":
                items = block["zh"] if zh else block["en"]
                for idx, item in enumerate(items, 1):
                    story.append(
                        styled(
                            f"({idx}) {item}",
                            size=10.0,
                            leading=15.0,
                            space_after=4.5,
                            left_indent=12,
                        )
                    )
            elif btype == "table":
                rows = block["fn"](zh)
                caption = block["caption_zh"] if zh else block["caption_en"]
                fn_key = "footnote_zh" if zh else "footnote_en"
                footnote = block.get(fn_key)
                story.append(academic_table(rows, block["col_widths"], caption, footnote))
            elif btype == "figure":
                key = block["key"]
                img_path = ROOT / "figures" / lang / f"{key}.png"
                with PILImage.open(img_path) as im:
                    img_w, img_h = im.size
                target_w = 420 if block.get("compact") else 468
                target_h = target_w * img_h / img_w
                # Keep tall figures comfortably within a page alongside their caption
                max_h = 265 if block.get("compact") else 275
                if target_h > max_h:
                    target_h = max_h
                    target_w = target_h * img_w / img_h
                img = Image(str(img_path), width=target_w, height=target_h)
                img.hAlign = "CENTER"
                caption = block["caption_zh"] if zh else block["caption_en"]
                cap_para = styled(
                    caption,
                    size=8.8,
                    leading=12.8,
                    space_before=4,
                    space_after=8,
                    color=muted,
                )
                story.append(KeepTogether([Spacer(1, 3), img, cap_para]))

    # References section
    story.append(Spacer(1, 8))
    story.append(
        styled(
            "参考文献" if zh else "References",
            size=13,
            leading=18,
            space_before=6,
            space_after=4,
            bold=True,
            keep_with_next=True,
        )
    )
    story.append(
        HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#c6ccd3"), spaceBefore=0, spaceAfter=6)
    )
    for idx, (title_source, url) in enumerate(SOURCES, 1):
        story.append(
            styled(
                f"[{idx}] {title_source}. {url}",
                size=8.5,
                leading=12.5,
                space_after=3.5,
                color=muted,
            )
        )

    destination = ROOT / f"report-{lang}.pdf"
    doc = SimpleDocTemplate(
        str(destination),
        pagesize=A4,
        leftMargin=51,
        rightMargin=51,
        topMargin=52,
        bottomMargin=48,
        title=meta["title"],
    )

    header_label = meta["short_title"]

    def draw_chrome(canvas, document):
        canvas.saveState()
        # Subtle running header on pages 2+
        if document.page > 1:
            canvas.setStrokeColor(colors.HexColor("#d5d5d5"))
            canvas.setLineWidth(0.5)
            canvas.line(51, A4[1] - 36, A4[0] - 51, A4[1] - 36)
            canvas.setFillColor(colors.HexColor("#666666"))
            canvas.setFont("Song" if zh else "Latin", 8)
            canvas.drawString(51, A4[1] - 32, header_label)
            canvas.setFont("Latin", 8)
            canvas.drawRightString(A4[0] - 51, A4[1] - 32, "B = 1 T Independent Study")
        # Running footer page number
        canvas.setFillColor(colors.HexColor("#444444"))
        canvas.setFont("Latin", 9)
        canvas.drawRightString(A4[0] - 51, 28, str(document.page))
        canvas.restoreState()

    doc.build(story, onFirstPage=draw_chrome, onLaterPages=draw_chrome)


if __name__ == "__main__":
    setup_font()
    for language in ("zh-en", "en"):
        build(language)
