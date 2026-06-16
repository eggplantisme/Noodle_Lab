(function () {
  var STORAGE_KEY = "qinchuan-theme";

  function getPreferredTheme() {
    var stored = localStorage.getItem(STORAGE_KEY);
    if (stored === "day" || stored === "night") {
      return stored;
    }
    return window.matchMedia("(prefers-color-scheme: light)").matches ? "day" : "night";
  }

  function applyTheme(theme) {
    document.documentElement.setAttribute("data-theme", theme);
    localStorage.setItem(STORAGE_KEY, theme);

    var toggle = document.querySelector("[data-theme-toggle]");
    if (toggle) {
      var next = theme === "day" ? "night" : "day";
      toggle.setAttribute("aria-label", "Switch to " + next + " mode");
      toggle.setAttribute("title", "Switch to " + next + " mode");
    }
  }

  function initThemeToggle() {
    var toggle = document.querySelector("[data-theme-toggle]");
    if (!toggle) {
      return;
    }

    toggle.addEventListener("click", function () {
      var current = document.documentElement.getAttribute("data-theme") || "night";
      applyTheme(current === "day" ? "night" : "day");
    });

    applyTheme(document.documentElement.getAttribute("data-theme") || getPreferredTheme());
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", initThemeToggle);
  } else {
    initThemeToggle();
  }
})();
