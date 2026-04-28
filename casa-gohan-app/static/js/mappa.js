/* ==========================================================================
   Casa Gohan — mappa Leaflet dei negozi
   ========================================================================== */

(function () {
  'use strict';
  if (typeof L === 'undefined') return;

  const mapEl = document.getElementById('map');
  if (!mapEl) return;

  // Initial centred on Milano
  const map = L.map(mapEl, {
    center: [45.4730, 9.1900],
    zoom: 13,
    scrollWheelZoom: false,
  });

  L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    maxZoom: 19,
    attribution: '&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors',
  }).addTo(map);

  // Custom marker icon (red dot)
  function makeIcon(tipo) {
    const color = tipo === 'online' ? '#1a1a1a' : '#C8102E';
    const html = `<svg width="28" height="40" viewBox="0 0 28 40" xmlns="http://www.w3.org/2000/svg">
      <path d="M14 0C6.27 0 0 6.05 0 13.5C0 23 14 40 14 40C14 40 28 23 28 13.5C28 6.05 21.73 0 14 0Z" fill="${color}"/>
      <circle cx="14" cy="13" r="5" fill="white"/>
    </svg>`;
    return L.divIcon({
      className: 'cg-marker',
      html,
      iconSize: [28, 40],
      iconAnchor: [14, 40],
      popupAnchor: [0, -36],
    });
  }

  let markers = [];

  fetch('/api/shops')
    .then(r => r.json())
    .then(shops => {
      shops.forEach(s => {
        // For online-only, jitter so they don't overlap exactly
        let lat = s.lat, lng = s.lng;
        if (s.tipo === 'online') {
          lat += (Math.random() - 0.5) * 0.012;
          lng += (Math.random() - 0.5) * 0.012;
        }
        const m = L.marker([lat, lng], { icon: makeIcon(s.tipo) }).addTo(map);
        const tipoLabel = s.tipo === 'fisico' ? 'Fisico' : (s.tipo === 'online' ? 'Online' : 'Fisico + online');
        const siteLink = s.sito_web
          ? `<a href="${s.sito_web}" target="_blank" rel="noopener">Visita il sito</a>`
          : '';
        m.bindPopup(`
          <div class="cg-popup">
            <strong>${s.nome}</strong><br>
            <span style="color:#666;font-size:12px">${s.indirizzo}</span><br>
            <span style="color:#C8102E;font-size:12px;font-weight:600;text-transform:uppercase;letter-spacing:0.08em">${tipoLabel}</span>
            <p style="margin:8px 0 4px;font-size:13px">${s.specialita || ''}</p>
            ${siteLink}
          </div>
        `);
        markers.push({ id: s.id, marker: m, tipo: s.tipo });
      });

      if (markers.length) {
        const group = L.featureGroup(markers.map(m => m.marker));
        map.fitBounds(group.getBounds().pad(0.2));
      }
    })
    .catch(err => console.error('Errore caricamento shops:', err));

  // Filters
  const filters = document.querySelectorAll('.chip-filter');
  filters.forEach(btn => {
    btn.addEventListener('click', () => {
      filters.forEach(b => b.classList.remove('is-active'));
      btn.classList.add('is-active');
      const f = btn.dataset.filter;
      markers.forEach(({ marker, tipo }) => {
        const visible = f === 'all'
          || (f === 'fisico' && (tipo === 'fisico' || tipo === 'entrambi'))
          || (f === 'online' && (tipo === 'online' || tipo === 'entrambi'));
        if (visible) marker.addTo(map); else map.removeLayer(marker);
      });
      // Update list
      document.querySelectorAll('.shop-item').forEach(li => {
        const t = li.dataset.tipo;
        const visible = f === 'all'
          || (f === 'fisico' && (t === 'fisico' || t === 'entrambi'))
          || (f === 'online' && (t === 'online' || t === 'entrambi'));
        li.style.display = visible ? '' : 'none';
      });
    });
  });

  // Click sidebar shop -> fly to marker
  document.querySelectorAll('.shop-item').forEach(li => {
    li.addEventListener('click', () => {
      const id = Number(li.dataset.id);
      const m = markers.find(x => x.id === id);
      if (m) {
        map.flyTo(m.marker.getLatLng(), 15, { duration: 0.6 });
        m.marker.openPopup();
      }
      document.querySelectorAll('.shop-item.is-active').forEach(x => x.classList.remove('is-active'));
      li.classList.add('is-active');
    });
  });
})();
