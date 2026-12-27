---
name: zeroinvest-brand
description: Official ZeroInvest brand identity and v2 design system standard. Activate whenever creating, styling, or reviewing anything for ZeroInvest — including websites, web apps, dashboards, comparison tables, presentations, slide decks, documents, email templates, or marketing assets.
---
# ZeroInvest Brand & Design System (v2.0)

Apply this standard to every artifact created for **ZeroInvest**. Never invent off-palette colors, alternate logos, dry textbook copy, or hype-driven guaranteed-return claims.

Bundled files available in `divyam96/zeroinvest-design`:
- `references/tokens.json` — W3C design tokens (single source of truth)
- `references/tokens.css` — CSS custom properties, Fontshare imports, and utility classes
- `references/tailwind.preset.js` — Tailwind CSS preset
- `assets/zeroinvest-mark-dark.svg`, `assets/zeroinvest-mark-light.svg`, `assets/zeroinvest-mark-mono-white.svg`
- `assets/zeroinvest-lockup-dark.svg`, `assets/zeroinvest-lockup-light.svg`, `assets/zeroinvest-app-icon.svg`

---

## 1. Surface Split (Non-Negotiable)

- **Deep Royal Purple (`#2D1B4E`)**: Symbolizes ZeroInvest's lively, playful, and confident educational energy. Used for hero sections, top navigation docked over heroes, presentation title/section/key-message/closing slides, and at most one dark anchor card per white page/slide.
- **Crisp White (`#FFFFFF`) + Soft (`#FAF8FD`)**: Primary canvas for all data-heavy and working surfaces — dashboards, tables, comparisons, charts, forms, discovery filters, and content slides.
- **Target surface ratio**: ~55% White · 10% Soft (`#FAF8FD`) · 25% Deep Royal Purple (`#2D1B4E`) · 7% Plum (`#7B5FA8`) · 3% Violet-Silver (`#B397D9`).

## 2. Color Palette

| Role | Token / Hex | Usage |
| --- | --- | --- |
| Hero / Anchor | `#2D1B4E` (Royal) | Heroes, headers over hero, slide dividers — embodies playful confidence |
| Secondary Dark / Body Ink | `#3D2B5E` (Slate) | Translucent hero cards (`rgba(61,43,94,0.38)`), body text on white |
| Primary Accent | `#7B5FA8` (Plum) | Primary CTAs, active filters, chart peaks, eyebrows on white (hover `#6A4E96` light / `#8B6FB8` dark) |
| Dark-Surface Highlight | `#B397D9` (Violet-Silver) | Eyebrows, active tabs, and highlights **on dark `#2D1B4E` only** |
| Light Text on Dark | `#F5F2FA` (Cream) | Headings, body, and logo ring on `#2D1B4E` |
| **Logo Core Only** | `#E9C98B` (dark) / `#B8893A` (light) | Champagne — **strictly reserved for the Zero Mark dot** |
| Canvas / Cards | `#FFFFFF` | Page background & elevated `.data-card` |
| Soft / Mist / Lilac | `#FAF8FD` / `#F3EFFA` / `#E4DAF5` | Table headers, footers, inputs, segmented tracks, chart steps |
| Text on Light | `#1E1136` (Ink) / `#3D2B5E` (Body) / `#6E5D8A` (Muted) | Headings / copy / metadata (`#9A8CB3` is decorative only) |
| Semantic Status | Positive `#047857` (text) / `#059669` (bold) / `#10B981` (dark) · Warning `#B45309` / `#F59E0B` · Negative `#E11D48` / `#F43F5E` | Always pair color with explicit `+`/`−` signs |

## 3. Logo Rules (Champagne Core — Direction C)

- **Mark**: 270° rounded ring starting at 12 o'clock clockwise + solid champagne dot at 45° in the open top-left quadrant.
- **Contrast rule**: Ring is always opposite the background — Cream (`#F5F2FA`) ring + Champagne (`#E9C98B`) dot on `#2D1B4E`; Royal (`#2D1B4E`) ring + Deep Champagne (`#B8893A`) dot on `#FFFFFF`. Never purple ring on purple background.
- **Wordmark**: `ZERO` (ExtraBold 800) + `INVEST` (Light 300), all caps, `+0.22em` tracking.
- **Clear space**: ≥ 2× core-dot diameter on all sides. Minimum size: 16px (mark), 120px (lockup). Never stretch, rotate, or recolor.

## 4. Typography

- **Web**: `Cabinet Grotesk` (800, `-0.03em`) for headings · `Satoshi` (300/400/500/700) for UI/body · `Azeret Mono` (tabular numerals) for all financial metrics.
  - Import: `https://api.fontshare.com/v2/css?f[]=cabinet-grotesk@800&f[]=satoshi@300,400,500,700&f[]=azeret-mono@400,500,700&display=swap`
- **Presentations / Docs fallback**: `Manrope` (ExtraBold headings, Regular body) + `JetBrains Mono` for numbers.
- **Scale**: Hero H1 `60px/1.1` · Subpage H1 `48px` · H2 `36px` · Card H3 `20px` · Eyebrow `12px uppercase tracking-[0.35em]` · Lead `18px weight 300` · Body `14px`.
- **Currency**: Always use **INR (`₹`)** for all monetary figures across web apps, dashboards, tables, charts, presentations, and documents — never USD (`$`) except for explicit NRI/GIFT City USD sleeves.

## 5. Geometry, Components & Charts

- **Radii**: Hero `48px` (`3rem`) · Card `40px` (`2.5rem`) · Callout `32px` (`2rem`) · Input `16px` · Control `12px` · Buttons/badges `9999px` (pill).
- **Elevation**: Light cards use `0 20px 40px -20px rgba(45,27,78,0.12), 0 4px 12px -4px rgba(45,27,78,0.04)` and `1px solid rgba(45,27,78,0.08)` borders.
- **Tables**: White shell, `#FAF8FD` `thead`, hairline row dividers, at most one recommended column tinted `rgba(123,95,168,0.06)`, monospace numbers.
- **Charts**: Ascending Mist (`#F3EFFA`) → Lilac (`#E4DAF5`) → Violet (`#B397D9`) → Plum (`#7B5FA8`) for the peak/latest value. Flat, no 3D.
- **Icons**: Lucide line icons, `1.5px` stroke, rounded caps.

## 6. Presentations

- **Royal (`#2D1B4E`) slides**: Title, Section Divider, Key Takeaway, Closing.
- **White (`#FFFFFF`) slides**: Content, KPI Dashboard, Comparison Tables, Charts, Appendix.
- Place the full lockup top-left on the Title slide only; use the small mark in the footer on white slides. Keep one idea per slide.

## 7. Voice, Tone & Messaging Lenses (Enforced Across All ZeroInvest Offerings)

- **Lively, friendly, and playfully educational · Clear, never boring or overly descriptive · Confident, not reckless.**
- **Two Complementary Messaging Lenses:**
  - **Investing Lens (Core Discipline):** *Secure your foundation first, then move upwards* — protect your original seed and basic needs in Tier 1 before stepping into Tier 2 and Tier 3.
  - **Marketing Lens (Foundational Hook):** *Beat markets through passive investing* — let ZeroInvest do the heavy lifting through vetted partners with **minimal user intervention**. **Treat your funds like an FD and get your financial needs sorted.**
- **Educational mission first:** ZeroInvest exists to demystify wealth-building and teach people how the ZeroInvest approach — and underlying instruments like **MLDs** and **Mutual Funds** — make it possible for anyone to beat markets passively and with ease.
- **Playfulness & warmth:** Deep Royal Purple (`#2D1B4E`) embodies this lively, approachable spirit. Write punchy, human, conversational copy with relatable examples and light playfulness — never stiff, textbook-heavy, or wall-of-text descriptions.
- **Primary taglines:** *"Calm wealth. Zero compromise."* (primary) · *"Growth, secured."* (short) · *"Start from zero risk."* (acquisition).
- **Guardrails:** Keep it engaging and optimistic, but never use reckless hype, artificial urgency (*"Act now!"*), rocket emojis, or guaranteed-return claims. Always include on marketing, plans, reports, and external materials: *"Investing involves risk. Past performance does not guarantee future results."*

## 8. Asset Distribution (GitHub vs. Google Drive)

ZeroInvest maintains two parallel homes for design assets — always respect this split when publishing or updating files:

- **GitHub (`divyam96/zeroinvest-design`) — For Everyone (Machines + Humans)**:
  - Canonical version-controlled source of truth containing `tokens/` (`tokens.json`, `tokens.css`, `tailwind.preset.js`), `logos/` (SVG + PNG), `templates/` (`.pptx`, `build_pptx_template.py`, `web-starter.html`), `reference/` (interactive HTML), `skill/`, and `README.md`.
- **Google Drive (`zeroinvest-design/`, folder ID `1aOGMoV4MNgTGbxiaNl1MIuonsto2SX4j`) — Strictly Human-Readable Only**:
  - Contains **only** executive/designer-ready formats: full-color PDFs (`ZeroInvest Brand Guidelines.pdf`, `ZeroInvest Brand Identity Kit.pdf`, `ZeroInvest v2 Wireframes.pdf`), `Presentations/ZeroInvest_Presentation_Template.pptx`, and `Logos/` (SVGs + `PNG/`).
  - **Never upload machine/code files** (`.css`, `.json`, `.js`, `.py`, `.html`, `.md`) to the Google Drive folder. When updating guidelines, brand kits, or wireframes, commit source updates to GitHub and export/update full-color PDFs in-place on Google Drive.
