/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx,ts,tsx}'],
  theme: {
    extend: {
      colors: {
        ivory: {
          50: '#FDFBF7',
          100: '#FAF6EE',
          200: '#F2E9D8',
        },
        sandstone: {
          100: '#EFE3CE',
          200: '#E5D3B3',
          300: '#D9C5A0',
          400: '#C4A878',
          500: '#A98A57',
        },
        heritage: {
          brown: '#3B2818',
          dark: '#26180D',
          muted: '#6E5540',
          gold: '#B8860B',
          'gold-light': '#D4A843',
          terracotta: '#9E472A',
          sage: '#4A634E',
        },
      },
      fontFamily: {
        serif: ['Georgia', 'Cambria', '"Times New Roman"', 'Times', 'serif'],
        sans: ['Inter', 'system-ui', '-apple-system', 'Segoe UI', 'Roboto', 'sans-serif'],
      },
    },
  },
  plugins: [],
};
