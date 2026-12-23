/**
 * ZeroInvest Tailwind Preset v2.0
 * Usage (tailwind.config.js):  module.exports = { presets: [require('./tailwind.preset.js')], content: [...] }
 * Pair with tokens.css for base styles and Fontshare font import.
 */
module.exports = {
  theme: {
    extend: {
      colors: {
        royal: { DEFAULT: '#2D1B4E', slate: '#3D2B5E', ink: '#1E1136' },
        plum: { DEFAULT: '#7B5FA8', hover: '#6A4E96', 'hover-dark': '#8B6FB8' },
        violet: { DEFAULT: '#B397D9' },
        cream: { DEFAULT: '#F5F2FA' },
        champagne: { DEFAULT: '#E9C98B', deep: '#B8893A' },
        canvas: '#FFFFFF',
        soft: '#FAF8FD',
        mist: '#F3EFFA',
        lilac: '#E4DAF5',
        ink: { DEFAULT: '#1E1136', body: '#3D2B5E', muted: '#6E5D8A', subtle: '#9A8CB3' },
        positive: { DEFAULT: '#047857', bold: '#059669', dark: '#10B981' },
        warning: { DEFAULT: '#B45309', dark: '#F59E0B' },
        negative: { DEFAULT: '#E11D48', dark: '#F43F5E' },
      },
      fontFamily: {
        heading: ['"Cabinet Grotesk"', 'Satoshi', '-apple-system', '"Segoe UI"', 'sans-serif'],
        sans: ['Satoshi', '-apple-system', '"Segoe UI"', 'Roboto', 'sans-serif'],
        mono: ['"Azeret Mono"', '"JetBrains Mono"', 'ui-monospace', 'monospace'],
      },
      letterSpacing: { heading: '-0.03em', eyebrow: '0.35em', nav: '0.2em' },
      borderRadius: { hero: '3rem', card: '2.5rem', callout: '2rem' },
      boxShadow: {
        zen: '0 20px 40px -20px rgba(45,27,78,0.12), 0 4px 12px -4px rgba(45,27,78,0.04)',
        'zen-dark': '0 20px 40px -20px rgba(0,0,0,0.5)',
      },
      borderColor: {
        hairline: 'rgba(45,27,78,0.08)',
        'hairline-md': 'rgba(45,27,78,0.15)',
        'hairline-dark': 'rgba(248,245,240,0.08)',
      },
      maxWidth: { page: '1440px' },
    },
  },
};
