export default {
  content: ["./index.html", "./src/**/*.{js,jsx}"],
  theme: {
    extend: {
      // gold: borders, or text on ink only. Never text on cream.
      colors: { cream: "#F5F1E8", ink: "#1C1917", gold: "#C8A96E" },
      fontFamily: {
        heading: ['"Cormorant Garamond"', "serif"],
        body: ['"DM Sans"', "sans-serif"],
        mono: ['"Space Mono"', "monospace"],
      },
    },
  },
};
