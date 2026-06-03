/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        bg: {
          base: '#0a0d14',
          surface: '#0f1320',
          card: '#131929',
          elevated: '#1a2035',
          border: '#1e2a42',
        },
        aura: {
          blue: '#4f8ef7',
          purple: '#8b5cf6',
          cyan: '#22d3ee',
          green: '#10b981',
          orange: '#f97316',
          red: '#ef4444',
          pink: '#ec4899',
        },
      },
      fontFamily: {
        sans: ['var(--font-geist)', 'system-ui', 'sans-serif'],
        mono: ['var(--font-mono)', 'monospace'],
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'glow': 'glow 2s ease-in-out infinite alternate',
        'shimmer': 'shimmer 2s linear infinite',
        'slide-in': 'slideIn 0.3s ease-out',
        'fade-up': 'fadeUp 0.4s ease-out',
      },
      keyframes: {
        glow: {
          from: { boxShadow: '0 0 10px rgba(79,142,247,0.3)' },
          to: { boxShadow: '0 0 25px rgba(79,142,247,0.7)' },
        },
        shimmer: {
          '0%': { backgroundPosition: '-200% 0' },
          '100%': { backgroundPosition: '200% 0' },
        },
        slideIn: {
          from: { opacity: '0', transform: 'translateX(-10px)' },
          to: { opacity: '1', transform: 'translateX(0)' },
        },
        fadeUp: {
          from: { opacity: '0', transform: 'translateY(12px)' },
          to: { opacity: '1', transform: 'translateY(0)' },
        },
      },
      backgroundImage: {
        'gradient-aura': 'linear-gradient(135deg, #4f8ef7 0%, #8b5cf6 50%, #22d3ee 100%)',
        'gradient-card': 'linear-gradient(135deg, rgba(79,142,247,0.08) 0%, rgba(139,92,246,0.05) 100%)',
      },
    },
  },
  plugins: [],
}
