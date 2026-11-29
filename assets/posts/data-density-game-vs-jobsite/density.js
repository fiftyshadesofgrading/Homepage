// Figures for the data density post. Data comes from density-data.js (window.CSDENSITY).
(function () {
  const D = window.CSDENSITY;
  const NS = 'http://www.w3.org/2000/svg';
  const TEAM = { 'Cloud9': '#2f6fd0', 'FaZe Clan': '#d1453b' };
  const el = (tag, attrs, parent) => {
    const e = document.createElementNS(NS, tag);
    for (const k in attrs) e.setAttribute(k, attrs[k]);
    if (parent) parent.appendChild(e);
    return e;
  };
  const fmtBytes = (b) => b >= 1e9 ? (b / 1073741824).toFixed(2) + ' GB' : b >= 10485760 ? Math.round(b / 1048576).toLocaleString() + ' MB' : b >= 1048576 ? (b / 1048576).toFixed(1) + ' MB' : Math.round(b / 1024).toLocaleString() + ' KB';
  const clock = (s) => Math.floor(s / 60) + ':' + String(Math.floor(s % 60)).padStart(2, '0');

  // Tooltip helper: shows a dark tip above a point inside a positioned box.
  function tipper(box, tip) {
    return {
      show(evt, html) {
        const r = box.getBoundingClientRect();
        tip.innerHTML = html;
        tip.hidden = false;
        tip.style.left = (evt.clientX - r.left) + 'px';
        tip.style.top = (evt.clientY - r.top) + 'px';
      },
      hide() { tip.hidden = true; }
    };
  }

  // ---------- Figure 1: where the bytes went ----------
  (function storage() {
    const svg = document.getElementById('cs-storage');
    if (!svg) return;
    const rows = D.storage;
    const total = rows.reduce((s, r) => s + r[2], 0);
    const W = 640, rowH = 28, labelW = 150, valueW = 90, top = 4;
    const H = top + rows.length * rowH;
    svg.setAttribute('viewBox', `0 0 ${W} ${H}`);
    const max = rows[0][2], plotW = W - labelW - valueW;
    const tip = tipper(document.getElementById('cs-storage-box'), document.getElementById('cs-storage-tip'));
    rows.forEach((r, i) => {
      const [table, label, bytes, nrows] = r;
      const y = top + i * rowH;
      const w = Math.max(2, (bytes / max) * plotW);
      const g = el('g', { class: 'bar-row', tabindex: 0 }, svg);
      el('rect', { x: 0, y, width: W, height: rowH, fill: 'transparent' }, g);
      const t = el('text', { x: labelW - 10, y: y + rowH / 2 + 4, 'text-anchor': 'end', class: 'bar-label' }, g);
      t.textContent = label;
      el('rect', { x: labelW, y: y + 7, width: w, height: rowH - 14, rx: 3, fill: i === 0 ? 'var(--tape)' : 'var(--ink-faint)' }, g);
      const v = el('text', { x: labelW + w + 8, y: y + rowH / 2 + 4, class: 'bar-value' }, g);
      v.textContent = fmtBytes(bytes);
      const html = `<b>${fmtBytes(bytes)}</b>${label} (<code>${table}</code>)<br>${nrows.toLocaleString()} rows · ${(bytes / total * 100).toFixed(bytes / total < 0.01 ? 2 : 1)}% of the data`;
      g.addEventListener('pointermove', (e) => tip.show(e, html));
      g.addEventListener('pointerleave', tip.hide);
      g.addEventListener('focus', () => { const b = g.getBoundingClientRect(); tip.show({ clientX: b.left + labelW, clientY: b.top }, html); });
      g.addEventListener('blur', tip.hide);
    });
  })();

  // ---------- Figure 2: round 41, tracks vs events ----------
  (function round() {
    const svg = document.getElementById('cs-round');
    if (!svg) return;
    svg.setAttribute('viewBox', `0 0 ${D.w} ${D.h}`);
    el('image', { href: '/assets/posts/data-density-game-vs-jobsite/footprint.png', x: 0, y: 0, width: D.w, height: D.h, preserveAspectRatio: 'none' }, svg);
    const gTracks = el('g', {}, svg), gEvents = el('g', {}, svg);
    const box = document.getElementById('cs-round-box');
    const tip = tipper(box, document.getElementById('cs-round-tip'));
    const pathLen = (pts) => { let s = 0; for (let i = 1; i < pts.length; i++) s += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); return s; };
    const thin = (pts, step) => { const out = pts.filter((_, i) => i % step === 0); if (out[out.length - 1] !== pts[pts.length - 1]) out.push(pts[pts.length - 1]); return out; };
    const fullLen = D.players.reduce((s, p) => s + pathLen(p.pts), 0);
    const fullN = D.players.reduce((s, p) => s + p.pts.length, 0);

    function draw(step) {
      gTracks.textContent = '';
      let n = 0, len = 0;
      D.players.forEach((p) => {
        const pts = p.pts.filter((_, i) => i % step === 0);
        const drawn = thin(p.pts, step);
        n += pts.length; len += pathLen(pts);
        const d = drawn.map((q) => q.join(',')).join(' ');
        const g = el('g', {}, gTracks);
        el('polyline', { points: d, fill: 'none', stroke: TEAM[p.team], 'stroke-width': 2, 'stroke-linejoin': 'round', 'stroke-linecap': 'round', opacity: 0.85 }, g);
        if (step > 1) drawn.forEach((q) => el('circle', { cx: q[0], cy: q[1], r: 2.2, fill: TEAM[p.team] }, g));
        const hit = el('polyline', { points: d, fill: 'none', stroke: 'transparent', 'stroke-width': 12 }, g);
        hit.addEventListener('pointermove', (e) => tip.show(e, `<b>${p.name}</b>${p.team} · ${pts.length.toLocaleString()} samples`));
        hit.addEventListener('pointerleave', tip.hide);
      });
      document.getElementById('cs-n').textContent = n.toLocaleString();
      document.getElementById('cs-n-sub').textContent = `of ${fullN.toLocaleString()} at 8 per second`;
      document.getElementById('cs-len').textContent = Math.round(len / fullLen * 100) + '%';
    }

    // Events: kills (x at the victim) and the bomb.
    D.kills.forEach((k) => {
      const c = TEAM[k.kteam], s = 7;
      const g = el('g', { tabindex: 0, class: 'evt' }, gEvents);
      el('circle', { cx: k.x, cy: k.y, r: 11, fill: 'var(--paper)', opacity: 0.9 }, g);
      el('path', { d: `M${k.x - s},${k.y - s}L${k.x + s},${k.y + s}M${k.x + s},${k.y - s}L${k.x - s},${k.y + s}`, stroke: c, 'stroke-width': 3.5, 'stroke-linecap': 'round' }, g);
      const html = `<b>${clock(k.sec)} · ${k.killer} ✕ ${k.victim}</b>${k.weapon}${k.place ? ' · ' + k.place.replace('CTSpawn', 'CT spawn').replace('TSpawn', 'T spawn').replace(/([a-z])([A-Z])/g, '$1 $2') : ''}`;
      g.addEventListener('pointermove', (e) => tip.show(e, html));
      g.addEventListener('pointerleave', tip.hide);
      g.addEventListener('focus', () => { const b = g.getBoundingClientRect(); tip.show({ clientX: b.left + b.width / 2, clientY: b.top }, html); });
      g.addEventListener('blur', tip.hide);
    });
    D.bomb.forEach((b) => {
      const g = el('g', { tabindex: 0, class: 'evt' }, gEvents);
      const s = 10;
      if (b.event === 'planted') {
        el('path', { d: `M${b.x},${b.y - s}L${b.x + s},${b.y}L${b.x},${b.y + s}L${b.x - s},${b.y}Z`, fill: 'var(--ink)', stroke: 'var(--paper)', 'stroke-width': 2 }, g);
      } else {
        el('circle', { cx: b.x, cy: b.y, r: 9, fill: 'var(--paper)', stroke: 'var(--ink)', 'stroke-width': 3 }, g);
      }
      const html = `<b>${clock(b.sec)} · bomb ${b.event}</b>${b.name}${b.event === 'defused' ? ' · Cloud9 win the Major' : ''}`;
      g.addEventListener('pointermove', (e) => tip.show(e, html));
      g.addEventListener('pointerleave', tip.hide);
      g.addEventListener('focus', () => { const r = g.getBoundingClientRect(); tip.show({ clientX: r.left + r.width / 2, clientY: r.top }, html); });
      g.addEventListener('blur', tip.hide);
    });

    const bar = document.getElementById('cs-rates');
    [[1, '8 / s'], [4, '2 / s'], [8, '1 / s'], [40, '1 per 5 s']].forEach(([step, label], i) => {
      const b = document.createElement('button');
      b.type = 'button'; b.textContent = label; b.setAttribute('aria-pressed', i === 0);
      b.addEventListener('click', () => {
        bar.querySelectorAll('button').forEach((x) => x.setAttribute('aria-pressed', x === b));
        draw(step);
      });
      bar.appendChild(b);
    });
    draw(1);
  })();
})();
