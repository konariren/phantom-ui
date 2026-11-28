/* Titles in the Persona 5 Menu font. <h1 data-ransom>Meet the crew</h1>  ->  inner .p5 span with halo/tile layers.
   Variants: data-ransom="red" | "redhalo". Call ransomize(el) again after changing an element's text. */
(function () {
  const esc = s => s.replace(/[&<>"]/g, c => ({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
  window.ransomize = function (el) {
    const t = el.textContent.trim().replace(/[’‘]/g, "'");   // Menu font lacks curly quotes
    const v = el.dataset.ransom ? ' p5-' + el.dataset.ransom : '';
    el.setAttribute('aria-label', t);
    el.innerHTML = '<span class="p5' + v + '" aria-hidden="true" data-t="' + esc(t) + '">' + esc(t) + '</span>';
  };
  window.ransomizeAll = (root = document) => root.querySelectorAll('[data-ransom]').forEach(window.ransomize);
  document.addEventListener('DOMContentLoaded', () => window.ransomizeAll());
})();
