"""Build the ZeroInvest presentation template (.pptx, 16:9).

Run:  python3 build_pptx_template.py  (from the templates/ directory)
Requires: python-pptx, cairosvg. Logo SVGs are read from ../logos.
"""
import os
import cairosvg
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE

HERE = os.path.dirname(os.path.abspath(__file__))
LOGOS = os.path.join(HERE, "..", "logos")
TMP = os.path.join(HERE, ".build")
os.makedirs(TMP, exist_ok=True)

ROYAL, SLATE, PLUM, VIOLET = "2D1B4E", "3D2B5E", "7B5FA8", "B397D9"
CREAM, CHAMP, CHAMP_D = "F5F2FA", "E9C98B", "B8893A"
WHITE, SOFT, MIST, LILAC = "FFFFFF", "FAF8FD", "F3EFFA", "E4DAF5"
INK, BODY, MUTED = "1E1136", "3D2B5E", "6E5D8A"
POS = "047857"
HEAD_FONT, BODY_FONT, MONO_FONT = "Manrope", "Manrope", "JetBrains Mono"

rgb = lambda h: RGBColor.from_string(h)


def png(svg_name, width, out_name=None, svg_text=None):
    out = os.path.join(TMP, out_name or svg_name.replace(".svg", f"-{width}.png"))
    if svg_text:
        cairosvg.svg2png(bytestring=svg_text.encode(), write_to=out, output_width=width)
    else:
        cairosvg.svg2png(url=os.path.join(LOGOS, svg_name), write_to=out, output_width=width)
    return out


LOCKUP_DARK = png("zeroinvest-lockup-dark.svg", 1040)
LOCKUP_LIGHT = png("zeroinvest-lockup-light.svg", 1040)
MARK_LIGHT = png("zeroinvest-mark-light.svg", 256)
MARK_DARK = png("zeroinvest-mark-dark.svg", 256)
# Decorative hero ring (graphic element, not the logo)
RING = png(None, 1200, "hero-ring.png", svg_text="""
<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 200 200'>
 <circle cx='100' cy='100' r='96' fill='none' stroke='rgba(255,255,255,0.06)' stroke-width='1'/>
 <circle cx='100' cy='100' r='80' fill='none' stroke='rgba(255,255,255,0.10)' stroke-width='1'/>
 <circle cx='100' cy='100' r='62' fill='none' stroke='rgba(255,255,255,0.07)' stroke-width='14'/>
 <circle cx='100' cy='100' r='62' fill='none' stroke='#7B5FA8' stroke-width='14' stroke-linecap='round'
   stroke-dasharray='292 390' transform='rotate(-90 100 100)'/>
</svg>""")

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
W, H = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]


def bg(slide, color):
    f = slide.background.fill
    f.solid()
    f.fore_color.rgb = rgb(color)


def text(slide, x, y, w, h, s, size=14, color=INK, bold=False, font=BODY_FONT,
         align=PP_ALIGN.LEFT, spacing=None, anchor=MSO_ANCHOR.TOP, line=None):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    lines = s if isinstance(s, list) else [s]
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if line:
            p.line_spacing = line
        r = p.add_run()
        r.text = ln
        r.font.size, r.font.bold, r.font.name = Pt(size), bold, font
        r.font.color.rgb = rgb(color)
        if spacing is not None:
            r.font._element.set("spc", str(int(spacing * 100)))
    return tb


def eyebrow(slide, x, y, s, color):
    return text(slide, x, y, Inches(8), Inches(0.3), s.upper(), 11, color, True, spacing=4)


def rrect(slide, x, y, w, h, fill, line=None, radius=0.12):
    shp = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, w, h)
    shp.adjustments[0] = radius
    shp.fill.solid()
    shp.fill.fore_color.rgb = rgb(fill)
    if line:
        shp.line.color.rgb = rgb(line)
        shp.line.width = Pt(0.75)
    else:
        shp.line.fill.background()
    shp.shadow.inherit = False
    return shp


def hairline(slide, x, y, w, color="E8E3F0"):
    ln = slide.shapes.add_connector(1, x, y, x + w, y)
    ln.line.color.rgb = rgb(color)
    ln.line.width = Pt(0.75)


def footer(slide, n, dark=False):
    if dark:
        return
    hairline(slide, Inches(0.8), Inches(6.85), W - Inches(1.6))
    slide.shapes.add_picture(MARK_LIGHT, Inches(0.8), Inches(6.98), height=Inches(0.28))
    text(slide, Inches(1.2), Inches(7.0), Inches(4), Inches(0.3), "ZERO INVEST · CONFIDENTIAL", 9, MUTED, True, spacing=2)
    text(slide, W - Inches(1.8), Inches(7.0), Inches(1), Inches(0.3), f"{n:02d}", 9, MUTED, True, font=MONO_FONT, align=PP_ALIGN.RIGHT)


def notes(slide, s):
    slide.notes_slide.notes_text_frame.text = s


M = Inches(0.8)  # page margin

# 1 ─ Title (Royal hero)
s = prs.slides.add_slide(BLANK); bg(s, ROYAL)
s.shapes.add_picture(RING, W - Inches(5.6), Inches(1.0), height=Inches(5.6))
s.shapes.add_picture(LOCKUP_DARK, M, Inches(0.7), height=Inches(0.55))
eyebrow(s, M, Inches(2.6), "Quarterly Stewardship Review · Q4 2026", VIOLET)
text(s, M, Inches(3.0), Inches(7.5), Inches(2), ["Calm wealth.", "Zero compromise."], 54, CREAM, True, HEAD_FONT, line=0.95)
text(s, M, Inches(5.0), Inches(6.5), Inches(0.8), "Replace with a one-line subtitle that frames the story of this deck.", 16, "CFC7DE")
text(s, M, Inches(6.7), Inches(6), Inches(0.3), "Presenter Name · Title · Month 2026", 10, "A99BC4", True, spacing=1)
notes(s, "TITLE — Royal hero. Keep title ≤ 2 lines. Logo top-left only. Do not recolor the ring graphic.")

# 2 ─ Section divider (Royal)
s = prs.slides.add_slide(BLANK); bg(s, ROYAL)
text(s, M, Inches(2.2), Inches(3), Inches(1.6), "01", 110, PLUM, True, MONO_FONT)
eyebrow(s, M, Inches(4.0), "Section", VIOLET)
text(s, M, Inches(4.35), Inches(9), Inches(1), "Portfolio Presence", 44, CREAM, True, HEAD_FONT)
text(s, M, Inches(5.2), Inches(8), Inches(0.6), "Optional supporting line describing what this section covers.", 16, "CFC7DE")
notes(s, "SECTION DIVIDER — Royal background. Number in Azeret/JetBrains Mono, Plum.")

# 3 ─ Content (White canvas)
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
eyebrow(s, M, Inches(0.8), "Our Approach", PLUM)
text(s, M, Inches(1.15), Inches(11), Inches(1), "Preservation first, growth by design", 36, INK, True, HEAD_FONT)
text(s, M, Inches(2.0), Inches(7), Inches(0.8), "A lead paragraph in light weight sets context in one or two sentences before the detail.", 16, BODY)
for i, (t, d) in enumerate([("Secure the principal", "Sovereign and first-lien instruments form the protected core."),
                            ("Compound deliberately", "Reinvest yield on a fixed cadence — no market timing."),
                            ("Report radically", "Every fee, drawdown, and decision visible in one place.")]):
    y = Inches(3.1 + i * 1.15)
    rrect(s, M, y + Inches(0.05), Inches(0.42), Inches(0.42), MIST, radius=0.5)
    text(s, M, y + Inches(0.1), Inches(0.42), Inches(0.35), f"{i+1}", 12, PLUM, True, MONO_FONT, align=PP_ALIGN.CENTER)
    text(s, M + Inches(0.7), y, Inches(6.5), Inches(0.4), t, 18, INK, True, HEAD_FONT)
    text(s, M + Inches(0.7), y + Inches(0.42), Inches(6.5), Inches(0.5), d, 13, BODY)
card = rrect(s, Inches(8.6), Inches(3.0), Inches(3.9), Inches(3.4), SOFT, "ECE7F4", 0.1)
eyebrow(s, Inches(8.95), Inches(3.35), "Key figure", PLUM)
text(s, Inches(8.95), Inches(3.8), Inches(3.4), Inches(1), "₹3.14M", 40, INK, True, MONO_FONT)
text(s, Inches(8.95), Inches(4.7), Inches(3.4), Inches(0.4), "+25.7% since inception", 14, POS, True, MONO_FONT)
text(s, Inches(8.95), Inches(5.25), Inches(3.3), Inches(1), "Callout cards use Soft #FAF8FD with a hairline border.", 12, MUTED)
footer(s, 3)
notes(s, "CONTENT — White canvas. Eyebrow (Plum) → Title (Ink) → Lead (Slate). Max 3–4 points.")

# 4 ─ KPI dashboard (White)
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
eyebrow(s, M, Inches(0.8), "Presence Dashboard", PLUM)
text(s, M, Inches(1.15), Inches(11), Inches(1), "Portfolio at a glance", 36, INK, True, HEAD_FONT)
kpis = [("Total Liquid Presence", "₹3,142,080", "+25.7% from inception", POS),
        ("Net Surplus Secured", "₹522,080", "Inflation-adjusted", MUTED),
        ("Blended IRR", "8.42%", "Target 7.5–9.0%", POS),
        ("Max Drawdown", "−1.20%", "Within 3% guardrail", MUTED)]
cw = (W - 2 * M - Inches(0.3) * 3) / 4
for i, (lbl, val, sub, c) in enumerate(kpis):
    x = M + i * (cw + Inches(0.3))
    rrect(s, x, Inches(2.3), cw, Inches(2.0), WHITE, "E8E3F0", 0.12)
    text(s, x + Inches(0.3), Inches(2.6), cw - Inches(0.6), Inches(0.3), lbl.upper(), 9, MUTED, True, spacing=1.5)
    text(s, x + Inches(0.3), Inches(3.0), cw - Inches(0.6), Inches(0.7), val, 28, INK, True, MONO_FONT)
    text(s, x + Inches(0.3), Inches(3.7), cw - Inches(0.6), Inches(0.3), sub, 11, c, True)
rrect(s, M, Inches(4.7), W - 2 * M, Inches(1.7), ROYAL, radius=0.15)
eyebrow(s, M + Inches(0.4), Inches(5.0), "Market Status", VIOLET)
text(s, M + Inches(0.4), Inches(5.35), Inches(8), Inches(0.6), "Balanced — zero drawdown alerts across 4 sleeves.", 22, CREAM, True, HEAD_FONT)
text(s, M + Inches(0.4), Inches(5.85), Inches(9), Inches(0.4), "Royal is allowed on white slides as a single anchor card for the key message.", 12, "CFC7DE")
footer(s, 4)
notes(s, "KPI — White cards with hairline borders, values in mono. One Royal anchor card max per slide.")

# 5 ─ Comparison table (White)
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
eyebrow(s, M, Inches(0.8), "Benchmark Matrix", PLUM)
text(s, M, Inches(1.15), Inches(11), Inches(1), "Side-by-side instrument comparison", 36, INK, True, HEAD_FONT)
rows = [["Metric", "Senior Secured Yield", "Sovereign Ladder", "Global Equity Index"],
        ["Net Target IRR", "10.85%", "5.40%", "7.90%"],
        ["Max Historical Drawdown", "−1.20%", "−0.40%", "−18.60%"],
        ["Liquidity Horizon", "Quarterly (T+5)", "Daily (T+1)", "Daily (T+2)"],
        ["Philosophy Match", "94 / 100", "88 / 100", "62 / 100"]]
tbl = s.shapes.add_table(len(rows), 4, M, Inches(2.2), W - 2 * M, Inches(3.6)).table
tbl.columns[0].width = Inches(3.4)
for c in range(1, 4):
    tbl.columns[c].width = int((W - 2 * M - Inches(3.4)) / 3)
for r, row in enumerate(rows):
    for c, val in enumerate(row):
        cell = tbl.cell(r, c)
        cell.fill.solid()
        cell.fill.fore_color.rgb = rgb(SOFT if r == 0 else ("F6F2FB" if c == 1 else WHITE))
        cell.margin_left = cell.margin_right = Inches(0.2)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        tf = cell.text_frame; tf.text = ""
        run = tf.paragraphs[0].add_run(); run.text = val.upper() if r == 0 else val
        run.font.name = MONO_FONT if (r > 0 and c > 0) else BODY_FONT
        run.font.size = Pt(10 if r == 0 else 13)
        run.font.bold = r == 0 or c == 0 or c == 1
        run.font.color.rgb = rgb(MUTED if r == 0 else (POS if (c == 1 and r in (1, 2)) else INK))
tblPr = tbl._tbl.tblPr
tblPr.set("bandRow", "0"); tblPr.set("firstRow", "0")
text(s, M, Inches(6.0), Inches(10), Inches(0.4), "Recommended column tinted Plum 6% · Header Soft #FAF8FD · Positive values emerald-700.", 11, MUTED)
footer(s, 5)
notes(s, "TABLE — Always on White. Highlight max one recommended column. Numbers in mono.")

# 6 ─ Chart (White)
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
eyebrow(s, M, Inches(0.8), "Capital Growth", PLUM)
text(s, M, Inches(1.15), Inches(11), Inches(1), "₹2.50M → ₹3.14M since inception", 36, INK, True, HEAD_FONT)
cd = CategoryChartData()
cd.categories = ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6", "Now"]
cd.add_series("Capital (₹M)", (2.50, 2.58, 2.67, 2.78, 2.89, 3.01, 3.14))
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, M, Inches(2.2), W - 2 * M, Inches(4.4), cd)
ch = gf.chart
ch.has_legend = False
ch.plots[0].gap_width = 60
ch.value_axis.has_major_gridlines = True
ch.value_axis.major_gridlines.format.line.color.rgb = rgb("EFEAF6")
ch.value_axis.format.line.fill.background()
ch.value_axis.minimum_scale = 2.0
for ax in (ch.value_axis, ch.category_axis):
    ax.tick_labels.font.size = Pt(10); ax.tick_labels.font.name = MONO_FONT
    ax.tick_labels.font.color.rgb = rgb(MUTED)
ch.category_axis.format.line.color.rgb = rgb("E8E3F0")
steps = [MIST, LILAC, "D2C0ED", VIOLET, "9679C2", "8A6DB6", PLUM]
for i, pt in enumerate(ch.plots[0].series[0].points):
    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(steps[i])
footer(s, 6)
notes(s, "CHART — Ascending Mist → Plum progression; latest value darkest. No 3D, no legends if single series.")

# 7 ─ Key message (Royal)
s = prs.slides.add_slide(BLANK); bg(s, ROYAL)
eyebrow(s, M, Inches(2.0), "Key Takeaway", VIOLET)
text(s, M, Inches(2.5), Inches(11), Inches(2.5), "“Growth is only meaningful when the principal is never at risk.”", 40, CREAM, True, HEAD_FONT, line=1.05)
hairline(s, M, Inches(5.1), Inches(1.6), VIOLET)
text(s, M, Inches(5.3), Inches(8), Inches(0.4), "ZeroInvest Investment Philosophy", 12, "A99BC4", True, spacing=1)
notes(s, "KEY MESSAGE — Royal. One sentence. Use sparingly (max 1–2 per deck).")

# 8 ─ Closing (Royal)
s = prs.slides.add_slide(BLANK); bg(s, ROYAL)
s.shapes.add_picture(RING, W - Inches(5.6), Inches(1.0), height=Inches(5.6))
s.shapes.add_picture(MARK_DARK, M, Inches(1.6), height=Inches(1.0))
text(s, M, Inches(3.0), Inches(7), Inches(1), "Thank you.", 54, CREAM, True, HEAD_FONT)
text(s, M, Inches(4.1), Inches(7), Inches(0.5), "Growth, secured.", 20, VIOLET, True, HEAD_FONT)
text(s, M, Inches(5.4), Inches(6), Inches(1), ["name@zeroinvest.com", "zeroinvest.com"], 13, "CFC7DE", font=MONO_FONT)
notes(s, "CLOSING — Royal. Mark + tagline + contact.")

# 9 ─ Brand quick reference (White)
s = prs.slides.add_slide(BLANK); bg(s, WHITE)
eyebrow(s, M, Inches(0.8), "Template Guide · Delete before presenting", PLUM)
text(s, M, Inches(1.15), Inches(11), Inches(1), "ZeroInvest brand quick reference", 32, INK, True, HEAD_FONT)
sw = [("Royal", ROYAL, "Hero / dividers"), ("White", WHITE, "Content / data"), ("Soft", SOFT, "Cards / headers"),
      ("Plum", PLUM, "Accent / CTA"), ("Violet", VIOLET, "Eyebrows on dark"), ("Champagne", CHAMP, "Logo core only"),
      ("Ink", INK, "Headings"), ("Positive", POS, "Gains")]
for i, (n, hx, use) in enumerate(sw):
    x = M + (i % 4) * Inches(2.95); y = Inches(2.2) + (i // 4) * Inches(1.85)
    rrect(s, x, y, Inches(2.7), Inches(0.9), hx, "E8E3F0", 0.2)
    text(s, x, y + Inches(1.0), Inches(2.7), Inches(0.3), f"{n}  #{hx}", 12, INK, True, MONO_FONT)
    text(s, x, y + Inches(1.3), Inches(2.7), Inches(0.3), use, 11, MUTED)
text(s, M, Inches(6.0), W - 2 * M, Inches(0.6),
     "Royal slides: title, section, key message, closing.  White slides: content, data, tables, charts.  Fonts: Manrope (Slides fallback for Cabinet Grotesk/Satoshi) · JetBrains Mono for numbers.",
     11, BODY)
footer(s, 9)

out = os.path.join(HERE, "ZeroInvest_Presentation_Template.pptx")
prs.save(out)
print("saved", out)
