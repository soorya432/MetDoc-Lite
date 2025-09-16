// static/js/main.js
window.addEventListener('DOMContentLoaded', () => {
  const root  = document.documentElement;
  const btn   = document.getElementById('themeToggle');
  const icon  = document.getElementById('themeIcon');
  const label = document.getElementById('themeText'); // optional text label

  // Update theme + button icon
  const setTheme = (t) => {
    const dark = t === 'dark';
    root.setAttribute('data-theme', t);
    try { localStorage.setItem('theme', t); } catch {}

    // Icon + text
    if (icon)  icon.className = dark ? 'bi bi-sun-fill' : 'bi bi-moon-stars';
    if (label) label.textContent = dark ? 'Light' : 'Dark';

    // Button style + aria
    if (btn) {
      btn.classList.toggle('btn-outline-secondary', !dark);
      btn.classList.toggle('btn-outline-light', dark);
      btn.setAttribute('aria-label', dark ? 'Switch to light mode' : 'Switch to dark mode');
    }
  };

  // Initialize from <html data-theme="..."> (set early in base.html)
  setTheme(root.getAttribute('data-theme') || 'light');

  // Toggle
  btn?.addEventListener('click', () => {
    const next = (root.getAttribute('data-theme') || 'light') === 'light' ? 'dark' : 'light';
    setTheme(next);
  });

  // progress animation stays global for result page
  document.querySelectorAll('[data-progress]').forEach(el => {
    const pct = parseInt(el.getAttribute('data-progress') || '0', 10);
    requestAnimationFrame(() => el.style.width = Math.max(0, Math.min(100, pct)) + '%');
  });
});
