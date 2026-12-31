(() => {
  const themeKey = "entrypoint-tema";
  const legacyThemeKey = "paper-ink-tema";
  const root = document.documentElement;

  // History traversal restores the already-read page without replaying its entrance.
  function markHistoryRestore() {
    root.classList.add("history-restored");
  }

  if (performance.getEntriesByType("navigation")[0]?.type === "back_forward") {
    markHistoryRestore();
  }

  window.addEventListener("pageshow", (event) => {
    if (event.persisted) markHistoryRestore();
  });

  window.addEventListener("pagereveal", (event) => {
    if (window.navigation?.activation?.navigationType === "traverse") {
      markHistoryRestore();
    }
    if (root.classList.contains("history-restored")) {
      event.viewTransition?.skipTransition();
    }
  });

  const themes = {
    system: { label: "Sistema", family: "paper-ink" },
    "paper-ink": { label: "Paper Ink", family: "paper-ink" },
    petrol: { label: "Petróleo", family: "paper-ink" },
    "pixel-field": { label: "Pixel Field", family: "pixel-field" },
    default: { label: "Default", family: "paper-ink" },
    iceberg: { label: "Iceberg", family: "paper-ink" },
    desert: { label: "Desert", family: "paper-ink" },
  };

  function readTheme() {
    try {
      const saved = localStorage.getItem(themeKey) ?? localStorage.getItem(legacyThemeKey);
      const migrated = { zelda: "pixel-field", paper: "paper-ink" }[saved] ?? saved;
      return Object.hasOwn(themes, migrated) ? migrated : "pixel-field";
    } catch {
      return "pixel-field";
    }
  }

  function applyTheme(id) {
    root.dataset.themeFamily = themes[id].family;
    if (id === "system") {
      root.removeAttribute("data-theme");
    } else {
      root.dataset.theme = id;
    }
  }

  let currentTheme = readTheme();
  applyTheme(currentTheme);

  document.addEventListener("DOMContentLoaded", () => {
    const picker = document.querySelector(".theme-picker");
    if (!picker) return;

    for (const [id, theme] of Object.entries(themes)) {
      picker.add(new Option(theme.label, id));
    }
    picker.value = currentTheme;
    picker.hidden = false;
    picker.parentElement.hidden = false;

    picker.addEventListener("change", () => {
      currentTheme = picker.value;
      root.classList.add("theme-changing");
      applyTheme(currentTheme);
      try {
        localStorage.setItem(themeKey, currentTheme);
      } catch {
        // The theme still applies to the current page.
      }
      clearTimeout(themeTimer);
      themeTimer = setTimeout(() => root.classList.remove("theme-changing"), 220);
    });
  });

  let themeTimer;
})();
