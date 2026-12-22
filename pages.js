const themeButton = document.querySelector("#theme-toggle");
const themeLabel = document.querySelector("#theme-toggle-label");
const root = document.documentElement;

function applyTheme(isDark) {
  root.classList.toggle("dark", isDark);
  themeLabel.textContent = isDark ? "DARK" : "LIGHT";
  themeButton.setAttribute("aria-pressed", String(isDark));
}

applyTheme(root.classList.contains("dark"));
themeButton.addEventListener("click", () => {
  const isDark = !root.classList.contains("dark");
  applyTheme(isDark);
  try {
    localStorage.setItem("electrode-theme", isDark ? "dark" : "light");
  } catch {
    // The theme still works when browser storage is disabled.
  }
});

const tocToggle = document.querySelector("[data-toc-toggle]");
if (tocToggle) {
  const toc = document.getElementById(tocToggle.getAttribute("aria-controls"));
  const labels = tocToggle.dataset;
  tocToggle.addEventListener("click", () => {
    toc.hidden = !toc.hidden;
    tocToggle.setAttribute("aria-expanded", String(!toc.hidden));
    tocToggle.textContent = toc.hidden ? labels.open : labels.close;
  });

  const links = Array.from(toc.querySelectorAll("a"));
  const sections = links.map(link => document.getElementById(link.hash.slice(1)));
  let scheduled = false;
  function updateSection() {
    const index = Math.max(0, sections.findLastIndex(section => section.getBoundingClientRect().top <= 120));
    links.forEach((link, position) => {
      if (position === index) {
        link.setAttribute("aria-current", "location");
      } else {
        link.removeAttribute("aria-current");
      }
    });
    scheduled = false;
  }

  function scheduleSectionUpdate() {
    if (scheduled) return;
    scheduled = true;
    requestAnimationFrame(updateSection);
  }

  window.addEventListener("scroll", scheduleSectionUpdate, { passive: true });
  window.addEventListener("resize", scheduleSectionUpdate);
  updateSection();
}
