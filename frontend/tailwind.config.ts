import type { Config } from "tailwindcss";

const config: Config = {
  content: [
    "./app/**/*.{js,ts,jsx,tsx}",
    "./components/**/*.{js,ts,jsx,tsx}",
    "./lib/**/*.{js,ts,jsx,tsx}"
  ],
  theme: {
    extend: {
      colors: {
        primary: "#1e2432",
        accent: "#3b82f6",
        success: "#22c55e",
        warning: "#fde047"
      }
    }
  },
  plugins: []
};

export default config;
