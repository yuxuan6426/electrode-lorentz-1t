"""Build the interactive bilingual index.html and two printable HTML reports
(report-zh-en.html, report-en.html) from the single source report_content.py
using Python's standard library.
"""
from html import escape
from pathlib import Path
import struct

from report_content import META, SECTIONS, SOURCES

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/yuxuan6426/electrode-lorentz-1t"

HEAD_ASSETS = """<link rel="preconnect" href="https://fonts.loli.net">
<link rel="preconnect" href="https://gstatic.loli.net" crossorigin>
<link rel="stylesheet" href="https://fonts.loli.net/css2?family=Playfair+Display:ital,wght@0,600..700;1,600&amp;family=Source+Serif+4:ital,opsz,wght@0,8..60,400..700;1,8..60,400&amp;family=Noto+Serif+SC:wght@400;600;700&amp;family=Inter:wght@400;500;600;700&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap">
<link rel="stylesheet" href="pages.css">
<script>try { document.documentElement.classList.toggle("dark", localStorage.getItem("electrode-theme") === "dark"); } catch {}</script>
<script defer src="pages.js"></script>"""

# Longest-first safe math subscript formatting on already HTML-escaped text.
MATH_TOKENS = [
    ("F_E,mean", "<i>F</i><sub>E,mean</sub>"),
    ("F_B,z", "<i>F</i><sub>B,z</sub>"),
    ("F_pair", "<i>F</i><sub>pair</sub>"),
    ("F_mean", "<i>F</i><sub>mean</sub>"),
    ("E_total", "<i>E</i><sub>total</sub>"),
    ("F_B", "<i>F</i><sub>B</sub>"),
    ("F_E", "<i>F</i><sub>E</sub>"),
    ("E_z", "<i>E</i><sub>z</sub>"),
    ("B_z", "<i>B</i><sub>z</sub>"),
    ("B_∥", "<i>B</i><sub>∥</sub>"),
    ("v_⊥", "<i>v</i><sub>⊥</sub>"),
    ("v_∥", "<i>v</i><sub>∥</sub>"),
    ("v_z", "<i>v</i><sub>z</sub>"),
    ("v_y", "<i>v</i><sub>y</sub>"),
    ("λ_D", "<i>λ</i><sub>D</sub>"),
    ("ψ_d", "<i>ψ</i><sub>d</sub>"),
    ("r_c", "<i>r</i><sub>c</sub>"),
    ("T_c", "<i>T</i><sub>c</sub>"),
    ("ω_c", "<i>ω</i><sub>c</sub>"),
    ("a_B", "<i>a</i><sub>B</sub>"),
    ("k_B", "<i>k</i><sub>B</sub>"),
    ("ε_r", "<i>ε</i><sub>r</sub>"),
    ("ρ_ion", "<i>ρ</i><sub>ion</sub>"),
]


def fmt_math(text):
    out = escape(text)
    for token, html_token in MATH_TOKENS:
        out = out.replace(token, html_token)
    return out


def png_size(path):
    """Read PNG pixel dimensions (width, height) from header using stdlib."""
    with open(path, "rb") as fh:
        header = fh.read(24)
    if len(header) >= 24 and header[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", header[16:24])
    return (2250, 1167)


def bi_span(zh_html, en_html):
    return (
        f'<span data-lang="zh-CN">{zh_html}</span>'
        f'<span data-lang="en" hidden>{en_html}</span>'
    )


def render_table_html(rows, caption_html, footnote_html=None, table_id=None):
    header, *body = rows
    thead = "".join(f'<th scope="col">{fmt_math(cell)}</th>' for cell in header)
    tbody = "".join(
        "<tr>" + "".join(f"<td>{fmt_math(cell)}</td>" for cell in row) + "</tr>"
        for row in body
    )
    id_attr = f' id="{table_id}"' if table_id else ""
    note = f'\n    <p class="table-note">{footnote_html}</p>' if footnote_html else ""
    return (
        f'  <div class="table-block"{id_attr}>\n'
        f'    <p class="table-caption">{caption_html}</p>\n'
        f'    <div class="table-scroll"><table><thead><tr>{thead}</tr></thead>'
        f'<tbody>{tbody}</tbody></table></div>{note}\n'
        f'  </div>'
    )


def render_bilingual_table(block, table_num):
    zh_rows = block["fn"](True)
    en_rows = block["fn"](False)
    zh_cap = fmt_math(block["caption_zh"])
    en_cap = fmt_math(block["caption_en"])
    zh_note = fmt_math(block["footnote_zh"]) if block.get("footnote_zh") else None
    en_note = fmt_math(block["footnote_en"]) if block.get("footnote_en") else None
    zh_inner = render_table_html(zh_rows, zh_cap, zh_note)
    en_inner = render_table_html(en_rows, en_cap, en_note)
    return (
        f'  <div id="table-{table_num}">\n'
        f'    <div data-lang="zh-CN">\n{zh_inner}\n    </div>\n'
        f'    <div data-lang="en" hidden>\n{en_inner}\n    </div>\n'
        f'  </div>'
    )


CALCULATOR_HTML = """  <div class="interactive-box">
    <h3 id="calculator">
      <span data-lang="zh-CN">2.3 交互式 1 T 任意方向受力计算器</span>
      <span data-lang="en" hidden>2.3 Interactive 1 T Arbitrary-Orientation Force Calculator</span>
    </h3>
    <p>
      <span data-lang="zh-CN">可在下方实时调节粒子电荷、法向入射方向、速率、法向电场强度以及 1 T 磁场的极角 <i>α</i> 与面内方位角 <i>φ</i>，直接读取 <b><i>F</i></b><sub>B</sub>、<i>F</i><sub>E,z</sub>、比值与合力相对法线轴的夹角，并同步观察电极平面与法向矢量投影。夹角取 0° 至 90°，合力为零时不定义。</span>
      <span data-lang="en" hidden>Adjust particle charge, normal incidence, speed, normal electric field, and the 1 T field angles (<i>α</i>, <i>φ</i>) below to evaluate <b><i>F</i></b><sub>B</sub>, <i>F</i><sub>E,z</sub>, force ratio, and net-force tilt with live in-plane and normal vector projections. Tilt is measured from the normal axis (0° to 90°) and is undefined at zero net force.</span>
    </p>
    <div class="instrument">
      <div>
        <div class="fields">
          <label><span data-lang="zh-CN">粒子类型</span><span data-lang="en" hidden>Particle</span><select id="charge"><option value="1" data-text="cation">一价阳离子 (+e)</option><option value="-1" data-text="negative">电子或一价阴离子 (−e)</option></select></label>
          <label><span data-lang="zh-CN">法向速度方向</span><span data-lang="en" hidden>Velocity direction</span><select id="incidence"><option value="1" data-text="out">+z，朝向溶液</option><option value="-1" data-text="in">−z，朝向电极</option></select></label>
          <label><span data-lang="zh-CN">速度 <i>v</i> (m/s)</span><span data-lang="en" hidden>Speed <i>v</i> (m/s)</span><input id="speed" type="number" min="0" max="299792457" step="any" value="100"></label>
          <label><span data-lang="zh-CN">法向电场 <i>E</i><sub>z</sub> (V/m)</span><span data-lang="en" hidden>Normal field <i>E</i><sub>z</sub> (V/m)</span><input id="electric" type="number" step="any" value="1000000"></label>
          <label><span data-lang="zh-CN">磁场极角 <i>α</i> (°)</span><span data-lang="en" hidden>Field polar angle <i>α</i> (°)</span><input id="polar" type="number" min="0" max="180" step="any" value="90"></label>
          <label><span data-lang="zh-CN">面内方位角 <i>φ</i> (°)</span><span data-lang="en" hidden>In-plane azimuth <i>φ</i> (°)</span><input id="azimuth" type="number" min="0" max="360" step="any" value="0"></label>
        </div>
        <p class="help">
          <span data-lang="zh-CN"><i>x</i>、<i>y</i> 位于电极面内；方位角 <i>φ</i> 从 +<i>x</i> 朝 +<i>y</i> 量取；矢量箭头长度经归一化示意。</span>
          <span data-lang="en" hidden><i>x</i> and <i>y</i> lie in the electrode plane; azimuth <i>φ</i> increases from +<i>x</i> toward +<i>y</i>; arrow lengths are normalized.</span>
        </p>
      </div>
      <div>
        <svg class="projection" viewBox="0 0 410 145" role="img" aria-labelledby="plot-label">
          <title id="plot-label" data-text="plot">磁力在电极面的投影与法向电场力</title>
          <defs>
            <marker id="cyanArrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path fill="#0072b2" d="M0,0 L6,3 L0,6 Z"/></marker>
            <marker id="goldArrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path fill="#e69f00" d="M0,0 L6,3 L0,6 Z"/></marker>
            <marker id="violetArrow" markerWidth="8" markerHeight="8" refX="6" refY="3" orient="auto"><path fill="#1f4e79" d="M0,0 L6,3 L0,6 Z"/></marker>
          </defs>
          <g stroke="#555555" stroke-width="1"><path d="M35 73 H181 M108 10 V132 M232 10 V132 M355 10 V132"/></g>
          <g fill="#000000" font-size="14"><text x="151" y="92">+<tspan font-style="italic">x</tspan></text><text x="116" y="20">+<tspan font-style="italic">y</tspan></text><text x="360" y="22">+<tspan font-style="italic">z</tspan></text>
          <text x="18" y="30" fill="#0072b2"><tspan font-style="italic">F</tspan><tspan dy="3" font-size="10">B</tspan></text><text x="287" y="30" fill="#c27800"><tspan font-style="italic">F</tspan><tspan dy="3" font-size="10">E</tspan></text>
          <text x="202" y="30" fill="#1f4e79"><tspan font-style="italic">B</tspan><tspan dy="3" font-size="10">z</tspan></text><text x="124" y="121" fill="#1f4e79"><tspan font-style="italic">B</tspan><tspan dy="3" font-size="10">||</tspan></text></g>
          <circle cx="108" cy="73" r="3" fill="#0072b2"/><circle cx="355" cy="73" r="3" fill="#e69f00"/>
          <circle cx="232" cy="73" r="3" fill="#1f4e79"/>
          <line id="field-plane-arrow" x1="108" y1="73" stroke="#1f4e79" stroke-width="2.5" marker-end="url(#violetArrow)"/>
          <line id="field-normal-arrow" x1="232" x2="232" y1="73" stroke="#1f4e79" stroke-width="2.5" marker-end="url(#violetArrow)"/>
          <line id="magnetic-arrow" x1="108" y1="73" stroke="#0072b2" stroke-width="2.5" marker-end="url(#cyanArrow)"/>
          <line id="electric-arrow" x1="355" x2="355" y1="73" stroke="#e69f00" stroke-width="2.5" marker-end="url(#goldArrow)"/>
        </svg>
        <dl class="readout" aria-live="polite">
          <div><dt>|<i>F</i><sub>B</sub>| (N)</dt><dd id="mag-result">—</dd></div>
          <div><dt><i>F</i><sub>E,z</sub> (N)</dt><dd id="elec-result">—</dd></div>
          <div><dt>|<i>F</i><sub>B</sub>| / |<i>F</i><sub>E</sub>|</dt><dd id="ratio-result">—</dd></div>
          <div><dt><span data-lang="zh-CN">合力与法线夹角 (°)</span><span data-lang="en" hidden>Tilt from normal axis (°)</span></dt><dd id="tilt-result">—</dd></div>
          <div class="wide"><dt><b><i>F</i></b><sub>B</sub> (<i>x</i>, <i>y</i>, <i>z</i>) (N)</dt><dd id="vector-result">—</dd></div>
        </dl>
      </div>
    </div>
  </div>"""


def build_report(language):
    zh = language == "zh-en"
    meta = META[language]
    atlas = "index.html" if zh else "index.html?lang=en"
    switch_zh = ' aria-current="page"' if zh else ""
    switch_en = "" if zh else ' aria-current="page"'
    theme_label = "切换明暗阅读模式" if zh else "Toggle light or dark mode"
    toc_label = "Sections · 报告目录" if zh else "Sections"
    collapse = "收起" if zh else "Collapse"
    expand = "展开" if zh else "Expand"
    references_label = "参考文献" if zh else "References"
    pdf_link = f'<a href="report-{language}.pdf">{"中文 PDF" if zh else "English PDF"}</a>'
    interactive_link = f'<a href="{atlas}#calculator">{"在线计算器" if zh else "Calculator"}</a>'
    data_link = f'<a href="{atlas}#downloads">{"原始数据" if zh else "Data CSVs"}</a>'

    section_html_parts = []
    toc_items = []
    table_num = 0

    for sec in SECTIONS:
        sec_id = sec["id"]
        sec_heading = f'{sec["num"]}. {fmt_math(sec["title_zh"] if zh else sec["title_en"])}'
        toc_items.append((sec_id, sec_heading, False))
        page_class = ' class="page-start"' if sec.get("page_break_pdf") else ""
        block_parts = [f'  <h2 id="{sec_id}">{sec_heading}</h2>']
        sub_index = 0

        for block in sec["blocks"]:
            btype = block["type"]
            if btype == "h3":
                sub_index += 1
                sub_id = f"{sec_id}-sub-{sub_index}"
                sub_title = fmt_math(block["zh"] if zh else block["en"])
                toc_items.append((sub_id, sub_title, True))
                block_parts.append(f'  <h3 id="{sub_id}">{sub_title}</h3>')
            elif btype == "p":
                text = block["zh"] if zh else block["en"]
                block_parts.append(f"  <p>{fmt_math(text)}</p>")
            elif btype == "equation":
                block_parts.append(f'  <div class="eq-block">{block["html"]}</div>')
            elif btype == "bullets":
                items = block["zh"] if zh else block["en"]
                lis = "\n".join(f"    <li>{fmt_math(item)}</li>" for item in items)
                block_parts.append(f'  <ul class="report-bullets">\n{lis}\n  </ul>')
            elif btype == "table":
                table_num += 1
                rows = block["fn"](zh)
                caption = fmt_math(block["caption_zh"] if zh else block["caption_en"])
                fn_key = "footnote_zh" if zh else "footnote_en"
                footnote = fmt_math(block[fn_key]) if block.get(fn_key) else None
                block_parts.append(
                    render_table_html(rows, caption, footnote, table_id=f"table-{table_num}")
                )
            elif btype == "figure":
                key = block["key"]
                w, h = png_size(ROOT / "figures" / language / f"{key}.png")
                img_cls = ' class="compact"' if block.get("compact") else ""
                cap_raw = block["caption_zh"] if zh else block["caption_en"]
                cap_html = fmt_math(cap_raw)
                prefix = f"figures/{language}/{key}"
                block_parts.append(
                    f'  <figure class="study-figure" id="{key}">\n'
                    f'    <img{img_cls} src="{prefix}.svg" width="{w}" height="{h}" alt="{escape(cap_raw, quote=True)}">\n'
                    f'    <figcaption><span class="figure-caption-text">{cap_html}</span>'
                    f'<span class="figure-links"><a href="{prefix}.svg">SVG</a>'
                    f'<a href="{prefix}.png">PNG</a><a href="{prefix}.webp">WebP</a></span></figcaption>\n'
                    f'  </figure>'
                )

        section_html_parts.append(
            f'<section{page_class} aria-labelledby="{sec_id}">\n'
            + "\n".join(block_parts)
            + "\n</section>"
        )

    references = "\n".join(
        f'    <li><a href="{escape(url, quote=True)}">{escape(name)}</a></li>'
        for name, url in SOURCES
    )
    toc_items.append(("references", references_label, False))

    toc_lines = []
    for tid, label, is_sub in toc_items:
        cls = ' class="toc-sub"' if is_sub else ""
        toc_lines.append(f'  <li{cls}><a href="#{tid}">{label}</a></li>')
    toc_html = '<ol class="toc-list">\n' + "\n".join(toc_lines) + "\n</ol>"

    sections_joined = "\n".join(section_html_parts)
    document = f"""<!doctype html>
<html lang="{'zh-CN' if zh else 'en'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(meta['abstract'], quote=True)}">
<title>{escape(meta['title'])} — Electrode Lorentz</title>
{HEAD_ASSETS}
</head>
<body>
<header class="masthead ink-container">
  <div class="masthead-row">
    <a class="masthead-brand" href="{atlas}">
      <strong>Electrode Lorentz</strong>
      <span class="masthead-subtitle">Magnetic &amp; Electric Forces at 1 T</span>
    </a>
    <div class="masthead-tools">
      <a class="control" href="report-zh-en.html" lang="zh-CN" hreflang="zh-CN"{switch_zh}>中文</a>
      <a class="control" href="report-en.html" lang="en" hreflang="en"{switch_en}>English</a>
      <button class="control theme-toggle" id="theme-toggle" type="button" aria-label="{theme_label}"><span id="theme-toggle-label">LIGHT</span></button>
    </div>
  </div>
  <nav class="site-nav" aria-label="{'主导航' if zh else 'Main navigation'}">
    <div class="nav-links">
      <a href="{atlas}">Study</a>
      <a href="{atlas}#calculator">Calculator</a>
      <a href="#01-directions">Figures</a>
      <a href="report-{language}.html" aria-current="page">Print Edition</a>
    </div>
    <div class="nav-tools">
      <a href="{REPO}">GITHUB</a>
      <a href="{atlas}#downloads">DATA</a>
    </div>
  </nav>
</header>
<main class="site-main ink-container post-shell">
  <aside class="post-meta-rail" aria-label="{'报告元信息' if zh else 'Report details'}">
    <p class="rail-title section-label">{escape(meta['kicker'])}</p>
    <dl class="meta-list">
      <div><dt class="meta-label">{'磁场条件' if zh else 'Magnetic field'}</dt><dd class="mono">B = 1 T (α ∈ 0–180°)</dd></div>
      <div><dt class="meta-label">{'基准体系' if zh else 'Electrolyte model'}</dt><dd>0.10 mol/L NaCl · 25 °C</dd></div>
      <div><dt class="meta-label">{'数值复核' if zh else 'Cross-check'}</dt><dd>MATLAB · Wolfram · Python</dd></div>
      <div><dt class="meta-label">{'报告构成' if zh else 'Contents'}</dt><dd>{'5 章 · 8 图 · 5 表' if zh else '5 sections · 8 figs · 5 tables'}</dd></div>
    </dl>
    <div class="mono resource-links">{pdf_link} {interactive_link} {data_link}</div>
  </aside>
  <article class="post-main">
    <p class="section-label">{escape(meta['kicker'])}</p>
    <h1 class="report-title">{escape(meta['title'])}</h1>
    <p class="report-subtitle">{escape(meta['subtitle'])}</p>
    <div class="question-box">
      <div class="section-label">{escape(meta['question_label'])}</div>
      <p>{fmt_math(meta['question'])}</p>
    </div>
    <div class="abstract">
      <div class="section-label">{escape(meta['abstract_label'])}</div>
      <p>{fmt_math(meta['abstract'])}</p>
    </div>
    <hr class="report-rule">
    <div class="report-links mono resource-links">{pdf_link} {interactive_link} {data_link}</div>
    <details class="toc-mobile" open>
      <summary class="section-label">{toc_label}</summary>
      <nav aria-label="{toc_label}">{toc_html}</nav>
    </details>
    <div class="report-content">
{sections_joined}
<section aria-labelledby="references">
  <h2 id="references">{references_label}</h2>
  <ol class="ref-list">
{references}
  </ol>
</section>
    </div>
  </article>
  <aside class="post-toc-rail" aria-label="{toc_label}">
    <div class="rail-title toc-heading">
      <span>Sections</span>
      <button class="control" data-toc-toggle data-close="{collapse}" data-open="{expand}" type="button" aria-expanded="true" aria-controls="desktop-toc">{collapse}</button>
    </div>
    <nav id="desktop-toc" aria-label="{toc_label}">{toc_html}</nav>
  </aside>
</main>
<footer class="ink-container site-footer">
  <span>Electrode Lorentz · 1 T Independent Study</span>
  <div class="mono resource-links">{pdf_link} <a href="{atlas}">Study</a> <a href="{REPO}">Source</a></div>
</footer>
</body>
</html>
"""
    (ROOT / f"report-{language}.html").write_text(document, encoding="utf-8", newline="\n")


def build_index():
    zh_meta = META["zh-en"]
    en_meta = META["en"]
    section_html_parts = []
    toc_lines = []
    table_num = 0

    for sec in SECTIONS:
        sec_id = sec["id"]
        zh_heading = f'{sec["num"]}. {fmt_math(sec["title_zh"])}'
        en_heading = f'{sec["num"]}. {fmt_math(sec["title_en"])}'
        toc_lines.append(f'          <li><a href="#{sec_id}">{bi_span(zh_heading, en_heading)}</a></li>')

        block_parts = [f'  <h2 id="{sec_id}">{bi_span(zh_heading, en_heading)}</h2>']
        sub_index = 0

        for block in sec["blocks"]:
            btype = block["type"]
            if btype == "h3":
                sub_index += 1
                sub_id = f"{sec_id}-sub-{sub_index}"
                zh_sub = fmt_math(block["zh"])
                en_sub = fmt_math(block["en"])
                toc_lines.append(
                    f'          <li class="toc-sub"><a href="#{sub_id}">{bi_span(zh_sub, en_sub)}</a></li>'
                )
                block_parts.append(f'  <h3 id="{sub_id}">{bi_span(zh_sub, en_sub)}</h3>')
            elif btype == "p":
                block_parts.append(
                    f'  <p>{bi_span(fmt_math(block["zh"]), fmt_math(block["en"]))}</p>'
                )
            elif btype == "equation":
                block_parts.append(f'  <div class="eq-block">{block["html"]}</div>')
            elif btype == "bullets":
                zh_lis = "\n".join(f"      <li>{fmt_math(item)}</li>" for item in block["zh"])
                en_lis = "\n".join(f"      <li>{fmt_math(item)}</li>" for item in block["en"])
                block_parts.append(
                    f'  <ul class="report-bullets" data-lang="zh-CN">\n{zh_lis}\n  </ul>\n'
                    f'  <ul class="report-bullets" data-lang="en" hidden>\n{en_lis}\n  </ul>'
                )
            elif btype == "table":
                table_num += 1
                block_parts.append(render_bilingual_table(block, table_num))
            elif btype == "figure":
                key = block["key"]
                w, h = png_size(ROOT / "figures" / "zh-en" / f"{key}.png")
                zh_cap = fmt_math(block["caption_zh"])
                en_cap = fmt_math(block["caption_en"])
                prefix = f"figures/zh-en/{key}"
                block_parts.append(
                    f'  <figure class="study-figure" id="{key}" data-fig="{key}">\n'
                    f'    <picture>\n'
                    f'      <source media="(prefers-reduced-motion: reduce)" srcset="{prefix}.png" width="{w}" height="{h}">\n'
                    f'      <img class="science-image" width="{w}" height="{h}" src="{prefix}.webp" '
                    f'alt="{escape(block["caption_zh"], quote=True)}" '
                    f'data-alt-zh="{escape(block["caption_zh"], quote=True)}" '
                    f'data-alt-en="{escape(block["caption_en"], quote=True)}" loading="lazy">\n'
                    f'    </picture>\n'
                    f'    <figcaption><span class="figure-caption-text">{bi_span(zh_cap, en_cap)}</span>'
                    f'<span class="figure-links">'
                    f'<a data-fig-ext="webp" href="{prefix}.webp">WebP</a>'
                    f'<a data-fig-ext="gif" href="{prefix}.gif">GIF</a>'
                    f'<a data-fig-ext="svg" href="{prefix}.svg">SVG</a>'
                    f'<a data-fig-ext="png" href="{prefix}.png">PNG</a>'
                    f'</span></figcaption>\n'
                    f'  </figure>'
                )

        if sec_id == "sec-2-lorentz":
            toc_lines.append(
                '          <li class="toc-sub"><a href="#calculator">'
                + bi_span("2.3 交互式 1 T 受力计算器", "2.3 Interactive 1 T Calculator")
                + "</a></li>"
            )
            block_parts.append(CALCULATOR_HTML)

        section_html_parts.append(
            f'<section aria-labelledby="{sec_id}">\n'
            + "\n".join(block_parts)
            + "\n</section>"
        )

    toc_lines.append(
        '          <li><a href="#references">'
        + bi_span("参考文献", "References")
        + "</a></li>"
    )
    toc_html = '<ol class="toc-list">\n' + "\n".join(toc_lines) + "\n        </ol>"

    references = "\n".join(
        f'      <li><a href="{escape(url, quote=True)}">{escape(name)}</a></li>'
        for name, url in SOURCES
    )
    sections_joined = "\n".join(section_html_parts)

    document = f"""<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="{escape(zh_meta['abstract'], quote=True)}">
<title>{escape(zh_meta['title'])}</title>
{HEAD_ASSETS}
<script defer src="atlas.js"></script>
</head>
<body>
<header class="masthead ink-container">
  <div class="masthead-row">
    <a class="masthead-brand" href="index.html">
      <strong>Electrode Lorentz</strong>
      <span class="masthead-subtitle">Magnetic &amp; Electric Forces at 1 T</span>
    </a>
    <div class="masthead-tools" aria-label="阅读设置" data-label="settings">
      <button class="control" type="button" data-language="zh-CN" aria-pressed="true">中文</button>
      <button class="control" type="button" data-language="en" aria-pressed="false">English</button>
      <button class="control theme-toggle" id="theme-toggle" type="button" aria-label="切换明暗阅读模式" data-label="theme"><span id="theme-toggle-label">LIGHT</span></button>
    </div>
  </div>
  <nav class="site-nav" aria-label="主导航" data-label="navigation">
    <div class="nav-links">
      <a href="index.html" aria-current="page">Study</a>
      <a href="#calculator">Calculator</a>
      <a href="guide/" data-local-href="guide/" data-en-href="guide/?lang=en">{bi_span("复算指南", "Reuse guide")}</a>
      <a href="#01-directions">Figures</a>
      <a href="report-zh-en.html" data-local-href="report-zh-en.html" data-en-href="report-en.html">Print Edition</a>
    </div>
    <div class="nav-tools">
      <a href="{REPO}">GITHUB</a>
      <a href="#downloads">DATA</a>
    </div>
  </nav>
</header>
<main class="ink-container site-main editorial-shell">
  <article class="editorial-main">
    <header class="editorial-intro">
      <p class="section-label">{bi_span(escape(zh_meta['kicker']), escape(en_meta['kicker']))}</p>
      <h1>{bi_span(escape(zh_meta['title']), escape(en_meta['title']))}</h1>
      <p class="report-subtitle">{bi_span(escape(zh_meta['subtitle']), escape(en_meta['subtitle']))}</p>
      <div class="question-box">
        <div class="section-label">{bi_span(escape(zh_meta['question_label']), escape(en_meta['question_label']))}</div>
        <p>{bi_span(fmt_math(zh_meta['question']), fmt_math(en_meta['question']))}</p>
      </div>
      <div class="abstract">
        <div class="section-label">{bi_span(escape(zh_meta['abstract_label']), escape(en_meta['abstract_label']))}</div>
        <p>{bi_span(fmt_math(zh_meta['abstract']), fmt_math(en_meta['abstract']))}</p>
      </div>
    </header>
    <div class="report-content">
{sections_joined}
<section aria-labelledby="references">
  <h2 id="references">{bi_span("参考文献", "References")}</h2>
  <ol class="ref-list">
{references}
  </ol>
</section>
    </div>
  </article>

  <aside class="editorial-sidebar" aria-label="报告导览" data-label="sidebar">
    <section>
      <h2 class="rail-title" id="quick-search">{bi_span("Quick Search · 检索", "Quick Search")}</h2>
      <form class="search-form" role="search" id="atlas-search">
        <input id="search-query" type="search" aria-labelledby="quick-search" placeholder="检索章节、图表、报告或数据…">
        <button class="control" type="submit">GO</button>
      </form>
      <p class="help" id="search-status" role="status"></p>
      <ul class="search-results" id="search-results" hidden></ul>
    </section>
    <section>
      <div class="rail-title toc-heading">
        <span>{bi_span("Sections · 目录", "Sections")}</span>
        <button class="control" data-toc-toggle data-close="收起" data-open="展开" type="button" aria-expanded="true" aria-controls="desktop-toc">收起</button>
      </div>
      <nav id="desktop-toc" aria-label="报告目录" data-label="toc">
        {toc_html}
      </nav>
    </section>
    <section id="downloads">
      <h2 class="rail-title">{bi_span("Reports &amp; Data · 报告与数据", "Reports &amp; Data")}</h2>
      <ul class="sidebar-downloads">
        <li>
          <span>{bi_span("打印版报告", "Print report")}</span>
          <span class="mono">
            <a href="report-zh-en.html" data-search>中文 HTML</a>
            <a href="report-en.html" data-search>EN HTML</a>
          </span>
        </li>
        <li>
          <span>{bi_span("A4 排版 PDF", "Typeset A4 PDF")}</span>
          <span class="mono">
            <a href="report-zh-en.pdf" data-search>中文 PDF</a>
            <a href="report-en.pdf" data-search>EN PDF</a>
          </span>
        </li>
        <li>
          <span>{bi_span("4,032 组力场扫描", "4,032-row force tables")}</span>
          <span class="mono">
            <a href="data/matlab_forces.csv" data-search>MATLAB CSV</a>
            <a href="data/wolfram_forces.csv" data-search>Wolfram CSV</a>
          </span>
        </li>
        <li>
          <span>{bi_span("同点对照与回旋尺度", "Local &amp; motion tables")}</span>
          <span class="mono">
            <a href="data/local_force_comparison.csv" data-text="localCsv" data-search>局部受力 CSV</a>
            <a href="data/motion_scales.csv" data-text="scalesCsv" data-search>回旋尺度 CSV</a>
          </span>
        </li>
        <li>
          <span>{bi_span("复现说明", "Reproducibility")}</span>
          <span class="mono"><a href="README.md" data-text="notes" data-search>README.md</a></span>
        </li>
      </ul>
    </section>
    <section>
      <h2 class="rail-title">{bi_span("Verification · 复核口径", "Verification")}</h2>
      <p>{bi_span(
          fmt_math("B = 1 T · 25 °C · 0.10 mol/L NaCl（λ_D ≈ 0.961 nm）。全部力表、双电层曲线、轨迹与对照数据由 MATLAB R2021b 与 Wolfram 15.0 独立计算并经 Python 复核一致（容差 ≤ 2 × 10⁻⁹）。"),
          fmt_math("B = 1 T · 25 °C · 0.10 mol/L NaCl (λ_D ≈ 0.961 nm). All force tables, double-layer profiles, trajectories, and comparisons are cross-checked between MATLAB R2021b, Wolfram 15.0, and Python (≤ 2 × 10⁻⁹).")
      )}</p>
      <div class="subjects">
        <a class="topic" href="#sec-2-lorentz">{bi_span("#洛伦兹力", "#Lorentz force")}</a>
        <a class="topic" href="#sec-3-motion">{bi_span("#轨迹与漂移", "#Trajectories")}</a>
        <a class="topic" href="#sec-4-comparison">{bi_span("#双电层与邻离子", "#Double layer")}</a>
      </div>
    </section>
  </aside>
</main>
<footer class="ink-container site-footer">
  <span>Electrode Lorentz · 1 T Independent Study</span>
  <div class="mono resource-links">
    <a href="report-zh-en.html" data-local-href="report-zh-en.html" data-en-href="report-en.html">{bi_span("打印版报告", "Print Edition")}</a>
    <a href="report-zh-en.pdf" data-local-href="report-zh-en.pdf" data-en-href="report-en.pdf">PDF</a>
    <a href="{REPO}">Source</a>
  </div>
</footer>
</body>
</html>
"""
    (ROOT / "index.html").write_text(document, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    for language in ("zh-en", "en"):
        build_report(language)
    build_index()
