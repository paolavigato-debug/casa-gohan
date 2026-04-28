/* ==========================================================================
   Casa Gohan — assistente AI: selettore ingredienti + chiamata /api/match
   ========================================================================== */

(function () {
  'use strict';

  const chips = Array.from(document.querySelectorAll('.ing-chip'));
  const counter = document.getElementById('selected-count');
  const clearBtn = document.getElementById('clear-selection');
  const suggestBtn = document.getElementById('suggest-btn');
  const helpEl = document.getElementById('match-help');
  const resultsEl = document.getElementById('match-results');

  if (!chips.length) return;
  const selected = new Set();

  function refresh() {
    counter.textContent = String(selected.size);
    suggestBtn.disabled = selected.size === 0;
  }

  chips.forEach(chip => {
    chip.addEventListener('click', () => {
      const id = Number(chip.dataset.id);
      if (selected.has(id)) {
        selected.delete(id);
        chip.setAttribute('aria-pressed', 'false');
      } else {
        selected.add(id);
        chip.setAttribute('aria-pressed', 'true');
      }
      refresh();
    });
  });

  clearBtn.addEventListener('click', () => {
    selected.clear();
    chips.forEach(c => c.setAttribute('aria-pressed', 'false'));
    refresh();
  });

  function statusClass(score) {
    if (score >= 100) return 'full';
    if (score >= 70) return 'partial';
    return 'low';
  }

  function renderResults(results) {
    if (!results.length) {
      resultsEl.innerHTML = '<p class="muted">Nessuna ricetta trovata.</p>';
      return;
    }
    const html = results.map(r => {
      const cls = statusClass(r.score);
      const missing = (r.missing_required || []).map(m =>
        `<a href="/glossario#ing-${m.id}">${m.nome}</a>`
      ).join(', ');
      const missingBlock = (r.missing_required || []).length
        ? `<p class="mc-missing"><strong>Ti manca:</strong> ${missing}</p>`
        : '';
      return `
        <a class="match-card ${cls}" href="${r.url}">
          <img src="${r.immagine_url}" alt="" loading="lazy">
          <div class="mc-info">
            <p class="mc-status">${r.status_label} · ${r.score}%</p>
            <h3>${r.nome_it}</h3>
            <p class="mc-jp">${r.nome_jp}</p>
            <div class="mc-bar"><div class="mc-bar-fill" style="width:${r.score}%"></div></div>
            ${missingBlock}
          </div>
        </a>`;
    }).join('');
    resultsEl.innerHTML = html;
  }

  suggestBtn.addEventListener('click', async () => {
    suggestBtn.disabled = true;
    helpEl.textContent = 'Sto calcolando le compatibilità…';
    try {
      const res = await fetch('/api/match', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ingredient_ids: Array.from(selected) }),
      });
      const data = await res.json();
      helpEl.textContent = `Ordinate per somiglianza con la tua dispensa (${data.count} ricette).`;
      renderResults(data.results || []);
    } catch (err) {
      helpEl.textContent = 'Errore nel recupero delle ricette: ' + err.message;
    } finally {
      suggestBtn.disabled = false;
    }
  });

  refresh();
})();
