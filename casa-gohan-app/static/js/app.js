/* ==========================================================================
   Casa Gohan — interazioni globali e filtri pagine ricette/glossario
   ========================================================================== */

(function () {
  'use strict';

  // -------- mobile nav toggle --------
  const toggle = document.querySelector('.nav-toggle');
  const mobileNav = document.getElementById('mobile-nav');
  if (toggle && mobileNav) {
    toggle.addEventListener('click', () => {
      const open = mobileNav.classList.toggle('is-open');
      mobileNav.hidden = !open;
      toggle.setAttribute('aria-expanded', String(open));
    });
  }

  // -------- catalogo ricette: ricerca + filtri --------
  const grid = document.getElementById('recipe-grid');
  if (grid) {
    const cards = Array.from(grid.querySelectorAll('.recipe-card'));
    const search = document.getElementById('search');
    const fDiff = document.getElementById('filter-difficolta');
    const fReg = document.getElementById('filter-regione');
    const fCat = document.getElementById('filter-categoria');
    const count = document.getElementById('results-count');
    const empty = document.getElementById('empty-state');
    const reset = document.getElementById('reset-filters');

    function apply() {
      const q = (search.value || '').trim().toLowerCase();
      const d = fDiff.value;
      const r = fReg.value;
      const c = fCat.value;
      let visible = 0;
      cards.forEach(card => {
        const matchQ = !q || card.dataset.name.includes(q);
        const matchD = !d || card.dataset.difficolta === d;
        const matchR = !r || card.dataset.regione === r;
        const matchC = !c || card.dataset.categoria === c;
        const ok = matchQ && matchD && matchR && matchC;
        card.style.display = ok ? '' : 'none';
        if (ok) visible++;
      });
      count.textContent = `${visible} ricett${visible === 1 ? 'a' : 'e'}`;
      empty.hidden = visible !== 0;
      grid.hidden = visible === 0;
    }

    [search, fDiff, fReg, fCat].forEach(el => el && el.addEventListener('input', apply));
    if (reset) reset.addEventListener('click', () => {
      search.value = ''; fDiff.value = ''; fReg.value = ''; fCat.value = '';
      apply();
    });
  }

  // -------- glossario: ricerca + filtro --------
  const gGrid = document.getElementById('glossary-grid');
  if (gGrid) {
    const cards = Array.from(gGrid.querySelectorAll('.glossary-card'));
    const search = document.getElementById('g-search');
    const cat = document.getElementById('g-cat');
    const count = document.getElementById('g-count');

    function apply() {
      const q = (search.value || '').trim().toLowerCase();
      const c = cat.value;
      let visible = 0;
      cards.forEach(card => {
        const matchQ = !q || card.dataset.name.includes(q);
        const matchC = !c || card.dataset.cat === c;
        const ok = matchQ && matchC;
        card.style.display = ok ? '' : 'none';
        if (ok) visible++;
      });
      count.textContent = `${visible} ingredient${visible === 1 ? 'e' : 'i'}`;
    }
    [search, cat].forEach(el => el && el.addEventListener('input', apply));
  }
})();
