# ZeroInvest Brand & Design System — v2.0

**This folder is the single source of truth for every ZeroInvest design artifact** — websites, web apps, dashboards, presentations, documents, social, and print. If something here conflicts with an older file, this folder wins.

> Owner: ZeroInvest Brand · Version 2.0 · Effective December 2026

---

## 1. Folder contents

| Path | What it is | Use it for |
|---|---|---|
| `tokens/tokens.json` | Platform-agnostic design tokens (W3C format) | Source of truth for every color, font, radius, shadow |
| `tokens/tokens.css` | CSS variables + base utility classes | Any web project (`<link>` or import) |
| `tokens/tailwind.preset.js` | Tailwind preset | React / Next.js / Vite apps using Tailwind |
| `logos/*.svg`, `logos/png/*` | Zero Mark, lockups, app icon | Every logo placement — never redraw |
| `templates/ZeroInvest_Presentation_Template.pptx` | 16:9 deck with 9 master slide patterns | Google Slides (File → Import) & PowerPoint |
| `templates/web-starter.html` | Royal hero → white canvas page shell | Starting point for new pages / prototypes |
| `reference/brand-kit.html` | Interactive brand identity kit | Full visual guidelines |
| `reference/wireframes.html` | Dashboard / comparison / discovery / performance wireframes | Layout patterns for product screens |

---

## 2. The non-negotiables

1. **Surface split.** Deep Royal Purple `#2D1B4E` for hero sections, section dividers, key-message slides, and brand anchors. **White `#FFFFFF`** (with Soft `#FAF8FD`) for everything data-driven: dashboards, tables, comparisons, charts, forms, documents.
2. **Ratio:** ~55% White · 10% Soft · 25% Royal · 7% Plum · 3% Violet. Champagne appears **only** in the logo core.
3. **Logo:** Zero Mark = 270° ring + champagne core dot. Cream ring on dark, Royal ring on light. Never purple-on-purple, never recolor, stretch, or rotate. Clear space = 2× core-dot diameter. Minimum 16px (mark), 120px (lockup).
4. **Type:** Cabinet Grotesk 800 (headings, −0.03em) · Satoshi (body/UI) · Azeret Mono (all numbers, tabular). Slides/Docs fallback: **Manrope** + **JetBrains Mono**.
5. **Numbers & currency.** All financial figures use monospace (`Azeret Mono` / `JetBrains Mono`) and the **INR (`₹`)** currency symbol — never USD (`$`). Gains in emerald, losses in rose — never color-only (always include the sign).
6. **Contrast:** body text ≥ 4.5:1. `#9A8CB3` (Subtle) is decorative only. Small positive text uses `#047857`; `#059669` only for large/bold figures.
7. **Voice:** calm, precise, confident. No hype, no urgency, no guaranteed returns, no rocket emojis.

---

## 3. Color

| Token | Hex | Role |
|---|---|---|
| Royal | `#2D1B4E` | Hero, header, dividers, anchor cards |
| Slate | `#3D2B5E` | Secondary dark surface; body text on light |
| Plum | `#7B5FA8` (hover `#6A4E96` / dark-hover `#8B6FB8`) | Primary CTA, active state, chart peak, eyebrow on light |
| Violet Silver | `#B397D9` | Eyebrows, highlights, slider thumbs — **on dark only** |
| Cream | `#F5F2FA` | Text & logo ring on dark |
| Champagne / Deep | `#E9C98B` / `#B8893A` | Logo core dot only (dark / light) |
| Canvas | `#FFFFFF` | Page & card background |
| Soft | `#FAF8FD` | Table headers, sidebars, footers, callouts |
| Mist / Lilac | `#F3EFFA` / `#E4DAF5` | Inputs, tracks, chart steps |
| Ink / Body / Muted | `#1E1136` / `#3D2B5E` / `#6E5D8A` | Text hierarchy on light |
| Positive | `#047857` text · `#059669` bold · `#10B981` on dark | Gains, secured |
| Warning | `#B45309` · `#F59E0B` on dark | Caution |
| Negative | `#E11D48` · `#F43F5E` on dark | Losses |

**Verified contrast:** Cream/Royal 13.8:1 · Ink/White 17.7:1 · White/Plum 5.2:1 · Violet/Royal 6.0:1 · Muted/White 5.8:1 · Champagne/Royal 9.6:1.

---

## 4. Typography scale

| Style | Spec |
|---|---|
| H1 hero | 60px / 1.1 · 800 · −0.03em |
| H1 sub-page | 48px · 800 |
| H2 | 36px (or 24px) · 700 |
| H3 / card title | 20px · 700 |
| Eyebrow | 12px · 700 · UPPERCASE · 0.35em · Plum on light / Violet on dark |
| Lead | 18px / 1.6 · 300 |
| Body | 14px / 1.65 · 400 |
| Micro label | 10px · 700 · UPPERCASE · 0.1em |
| Data | Azeret Mono 700, tabular numerals |

Font import (web): `https://api.fontshare.com/v2/css?f[]=cabinet-grotesk@800&f[]=satoshi@300,400,500,700&f[]=azeret-mono@400,500,700&display=swap`

---

## 5. Shape, elevation, layout

- **Radii:** Hero 48 · Card 40 · Callout 32 · Input 16 · Control 12 · Bar 8 · Checkbox 6 · Buttons/pills full.
- **Shadow (light):** `0 20px 40px -20px rgba(45,27,78,.12), 0 4px 12px -4px rgba(45,27,78,.04)`. On dark: `0 20px 40px -20px rgba(0,0,0,.5)`.
- **Borders:** 1px hairlines — `rgba(45,27,78,.08)` on light, `rgba(248,245,240,.08)` on dark.
- **Layout:** max-width 1440px · gutters 64 / 32 / 24px · generous section spacing (80–128px).
- **Graphic elements:** concentric rings, zen hairlines, ascending Mist → Plum bar progression. Lucide line icons at 1.5px stroke.

---

## 6. Components (web)

- **Header:** 96px, sticky, `backdrop-blur`. Royal/85% over heroes, White/85% over canvas pages. Nav links 12px uppercase 0.2em with 1px animated underline (Violet on dark, Plum on light).
- **Buttons:** Primary = Plum pill, white text. Secondary = Plum outline. On dark: Violet fill with Royal text, or white "inverse" pill.
- **Cards:** White, 40px radius, hairline border, zen shadow, hover lift −2px + Plum/35% border.
- **Tables:** White shell, Soft `thead` with Muted uppercase labels, hairline row dividers, one recommended column tinted Plum 6%.
- **Inputs:** Soft/Mist fill, `rgba(45,27,78,.15)` border, 16px radius, Plum focus border.
- **Segmented controls:** Mist track, Plum active pill.
- **Charts:** Mist → Lilac → Violet → Plum ascending; latest/most important = Plum. No 3D, no gradients-for-decoration.

---

## 7. Presentations

Use `templates/ZeroInvest_Presentation_Template.pptx` (import into Google Slides via *File → Import slides* or open in PowerPoint).

| Slide type | Background |
|---|---|
| Title · Section divider · Key message · Closing | Royal |
| Content · KPI · Table · Chart · Appendix | White |

Rules: logo top-left on title only, small mark in footer on white slides · one idea per slide · max 1 Royal anchor card on a white slide · all numbers in mono · delete the "Template Guide" slide before presenting.

---

## 8. Voice & tone

**Calm, not cold · Precise, not technical · Confident, not boastful.**

- ✓ "Your principal is secured. Growth this quarter: +2.1%."
- ✓ "This sleeve has a historical max drawdown of −1.2%."
- ✕ "🚀 Crush the market!" · ✕ "Act now!" · ✕ "Guaranteed returns."

Taglines: **Calm wealth. Zero compromise.** (primary) · *Growth, secured.* (short) · *Start from zero risk.* (acquisition)

Always include a risk disclaimer on marketing material: *"Investing involves risk. Past performance does not guarantee future results."*

---

## 9. Change process

Propose changes against `tokens/tokens.json` first, then regenerate CSS / Tailwind / templates, bump the version here, and re-publish the folder. Don't fork local copies of the palette.
