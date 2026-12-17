import { geoOrthographic, geoPath, geoGraticule10, geoDistance } from 'd3-geo';
import { feature } from 'topojson-client';
import land110 from 'world-atlas/land-110m.json';

const CITIES = [
  ['Madrid', -3.70, 40.42, '#B8FF2E'],
  ['Leeuwarden', 5.80, 53.20, '#ffe066'],
  ['Amsterdam', 4.90, 52.37, '#b48cff'],
  ['Copenhagen', 12.57, 55.68, '#7cf0b0'],
];

function init(box) {
  const svg = box.querySelector('svg');
  const cv = document.createElement('canvas');
  cv.className = 'globe-cv';
  cv.tabIndex = 0;
  cv.setAttribute('role', 'img');
  const ES = (document.documentElement.getAttribute('lang') || '').slice(0, 2) === 'es';
  const LABEL = ES ? { Amsterdam: 'Ámsterdam', Copenhagen: 'Copenhague' } : {};
  cv.setAttribute('aria-label', ES ? 'Globo terráqueo interactivo con chinchetas en Madrid, Leeuwarden, Ámsterdam y Copenhague. Arrástralo, o usa las flechas del teclado, para girar el mundo.' : 'Interactive globe with pins on Madrid, Leeuwarden, Amsterdam and Copenhagen. Drag it, or use the arrow keys, to spin the world.');
  box.appendChild(cv);
  if (svg) svg.style.display = 'none';
  box.classList.add('globe-live');
  const ctx = cv.getContext('2d');
  const land = feature(land110, land110.objects.land);
  const grat = geoGraticule10();
  const proj = geoOrthographic().clipAngle(90).precision(0.5);
  const path = geoPath(proj, ctx);
  let rot = [-4, -46, 0], W = 0, D = 1, pins = [];
  const tip = document.createElement('span'); tip.className = 'globe-tip'; tip.setAttribute('aria-hidden', 'true'); box.appendChild(tip);
  function hit(e) {
    const r = cv.getBoundingClientRect(), x = (e.clientX - r.left) * D, y = (e.clientY - r.top) * D;
    let best = null, bd = 11 * D;
    pins.forEach(([n, px, py]) => { const d = Math.hypot(px - x, py - y); if (d < bd) { bd = d; best = n; } });
    if (best && !dragging) { tip.textContent = LABEL[best] || best; tip.style.left = (e.clientX - r.left + 10) + 'px'; tip.style.top = (e.clientY - r.top + 20) + 'px'; tip.classList.add('on'); }
    else tip.classList.remove('on');
  }
  const reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches || document.documentElement.classList.contains('reduce-motion');

  function size() {
    const r = box.getBoundingClientRect(); D = window.devicePixelRatio || 1;
    W = Math.round(r.width * D); cv.width = W; cv.height = W;
    proj.translate([W / 2, W / 2]).scale(W / 2 - 2 * D);
    draw();
  }
  function draw() {
    proj.rotate(rot);
    const c = W / 2, R = W / 2 - 2 * D;
    ctx.clearRect(0, 0, W, W);
    // ocean
    let g = ctx.createRadialGradient(c * 0.8, c * 0.7, R * 0.1, c, c, R);
    g.addColorStop(0, '#c44fe0'); g.addColorStop(0.6, '#6A0DAD'); g.addColorStop(1, '#3f0670');
    ctx.beginPath(); ctx.arc(c, c, R, 0, Math.PI * 2); ctx.fillStyle = g; ctx.fill();
    // grid
    ctx.beginPath(); path(grat); ctx.strokeStyle = 'rgba(255,255,255,.18)'; ctx.lineWidth = 1 * D; ctx.stroke();
    // land
    ctx.beginPath(); path(land); ctx.fillStyle = '#FF8AD8'; ctx.fill();
    ctx.strokeStyle = '#E10098'; ctx.lineWidth = 1.2 * D; ctx.stroke();
    // pins
    const centre = [-rot[0], -rot[1]];
    const nudge = { Amsterdam: [-6, 5], Leeuwarden: [-1, -8], Copenhagen: [4, 0] };
    pins = [];
    CITIES.forEach(([name, lon, lat, col]) => {
      if (geoDistance([lon, lat], centre) > Math.PI / 2 - 0.05) return;
      const p = proj([lon, lat]); const n = nudge[name] || [0, 0];
      pins.push([name, p[0] + n[0] * D, p[1] + n[1] * D]);
      ctx.beginPath(); ctx.arc(p[0] + n[0] * D, p[1] + n[1] * D, 6.5 * D, 0, Math.PI * 2);
      ctx.fillStyle = col; ctx.fill(); ctx.lineWidth = 2.5 * D; ctx.strokeStyle = '#fff'; ctx.stroke();
    });
    // rim
    g = ctx.createRadialGradient(c, c, R * 0.82, c, c, R);
    g.addColorStop(0, 'rgba(18,0,31,0)'); g.addColorStop(1, 'rgba(18,0,31,.35)');
    ctx.beginPath(); ctx.arc(c, c, R, 0, Math.PI * 2); ctx.fillStyle = g; ctx.fill();
  }

  // drag to spin, with a little momentum
  let dragging = false, last = null, vel = [0, 0], idle = false, raf = null, hover = false;
  const k = () => 160 / (W / D);
  cv.addEventListener('pointerdown', e => { dragging = true; idle = false; last = [e.clientX, e.clientY]; vel = [0, 0]; cv.setPointerCapture(e.pointerId); box.classList.add('grabbing'); });
  cv.addEventListener('pointermove', e => {
    hit(e);
    if (!dragging) return;
    const dx = e.clientX - last[0], dy = e.clientY - last[1]; last = [e.clientX, e.clientY];
    vel = [dx * k(), dy * k()];
    rot = [rot[0] + dx * k(), Math.max(-80, Math.min(80, rot[1] - dy * k())), 0]; draw();
  });
  const end = () => { if (!dragging) return; dragging = false; box.classList.remove('grabbing'); if (!reduce) loop(); };
  cv.addEventListener('pointerup', end); cv.addEventListener('pointercancel', end);
  cv.addEventListener('mouseenter', () => { hover = true; });
  cv.addEventListener('mouseleave', () => { hover = false; tip.classList.remove('on'); });
  cv.addEventListener('keydown', e => {
    const s = 8; let used = true;
    if (e.key === 'ArrowLeft') rot[0] -= s; else if (e.key === 'ArrowRight') rot[0] += s;
    else if (e.key === 'ArrowUp') rot[1] = Math.min(80, rot[1] + s); else if (e.key === 'ArrowDown') rot[1] = Math.max(-80, rot[1] - s);
    else used = false;
    if (used) { e.preventDefault(); idle = false; draw(); }
  });
  function loop() {
    cancelAnimationFrame(raf);
    const step = () => {
      if (dragging) return;
      if (Math.abs(vel[0]) > 0.02 || Math.abs(vel[1]) > 0.02) {
        rot = [rot[0] + vel[0], Math.max(-80, Math.min(80, rot[1] - vel[1])), 0]; vel = [vel[0] * 0.93, vel[1] * 0.93]; draw();
        raf = requestAnimationFrame(step);
      } else if (idle && !hover) { rot[0] += 0.12; draw(); raf = requestAnimationFrame(step); }
      else { raf = requestAnimationFrame(step); }
    };
    raf = requestAnimationFrame(step);
  }
  size();
  window.addEventListener('resize', size);
  if (!reduce) loop();
}
document.querySelectorAll('.globe').forEach(init);
