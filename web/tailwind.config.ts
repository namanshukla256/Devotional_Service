import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{ts,tsx}",
    "./components/**/*.{ts,tsx}",
    "./lib/**/*.{ts,tsx}",
    "./messages/**/*.json",
  ],
  theme: {
    extend: {
      colors: {
        saffron: "#f38a2e",
        maroon: "#5f1d14",
        gold: "#c49a2c",
        cream: "#f8f1de",
        ink: "#2d1a11",
        rose: "#a54b30",
      },
      fontFamily: {
        sans: ["var(--font-manrope)", "var(--font-noto-devanagari)", "var(--font-noto-gujarati)", "sans-serif"],
        display: ["var(--font-cormorant)", "var(--font-noto-devanagari)", "var(--font-noto-gujarati)", "serif"],
      },
      boxShadow: {
        glow: "0 24px 80px rgba(95, 29, 20, 0.12)",
      },
      backgroundImage: {
        mandala:
          "radial-gradient(circle at center, rgba(196,154,44,0.18) 0, rgba(196,154,44,0.18) 1px, transparent 1px), radial-gradient(circle at center, rgba(95,29,20,0.08) 0, rgba(95,29,20,0.08) 1px, transparent 1px)",
      },
    },
  },
  plugins: [],
};

export default config;
