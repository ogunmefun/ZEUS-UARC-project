/* RITA Round 5 (Claude): approved visual refinements. Loaded last; reads existing data and DOM only.
   No network requests, no new storage except two optional display preferences in localStorage. */
(() => {
'use strict';
const $ = id => document.getElementById(id);
const store = {
  get(k) { try { return localStorage.getItem(k); } catch { return null; } },
  set(k, v) { try { localStorage.setItem(k, v); } catch { /* preference simply not kept */ } }
};
const motionOK = () => matchMedia('(prefers-reduced-motion: no-preference)').matches;
const fmt = n => Number(n).toLocaleString('en-US');
const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));

/* 22 Density preference (spacing only). Default comfortable. */
const density = store.get('rita.density') === 'compact' ? 'compact' : 'comfortable';
document.documentElement.dataset.density = density;

/* 1 Radar sweep: one decorative wedge added to the existing aria-hidden hero SVG. */
const paths = document.querySelector('.hero svg.paths');
if (paths && !paths.querySelector('.r5-sweep')) {
  const NS = 'http://www.w3.org/2000/svg';
  const g = document.createElementNS(NS, 'g'); g.setAttribute('class', 'r5-sweep');
  const wedge = document.createElementNS(NS, 'path');
  wedge.setAttribute('d', 'M420 300 L420 90 A210 210 0 0 1 525 118.1 Z');
  wedge.setAttribute('fill', '#C8A56B'); wedge.setAttribute('fill-opacity', '.14');
  const edge = document.createElementNS(NS, 'path');
  edge.setAttribute('d', 'M420 300 L525 118.1');
  edge.setAttribute('stroke', '#C8A56B'); edge.setAttribute('stroke-opacity', '.6'); edge.setAttribute('fill', 'none');
  g.append(wedge, edge);
  paths.append(g);
}

/* 4 Statistics: values computed here from the same local data files the site already loads. */
function stats() {
  const hero = document.querySelector('[data-view="home"] .hero');
  const R = window.RITA_REPORTS || [];
  if (!hero || !R.length || document.querySelector('.r5-stats')) return;
  const count = k => R.filter(r => r.kind === k).length;
  const years = R.map(r => +(String(r.date || '').match(/(\d{4})$/) || [])[1]).filter(Boolean);
  const A = window.RITA_ATLAS && window.RITA_ATLAS.meta;
  const items = [
    ['Reports in this library', R.length, '#/research'],
    ['Final reports', count('Final'), '#/observatory'],
    ['Preliminary reports', count('Preliminary'), '#/observatory'],
    A ? ['Events with a mapped location', A.mapped, '#/atlas'] : null
  ].filter(Boolean);
  const span = years.length ? Math.min(...years) + '–' + Math.max(...years) : null;
  const sec = document.createElement('section');
  sec.className = 'r5-stats'; sec.setAttribute('aria-label', 'Library at a glance');
  sec.innerHTML = '<div class="wrap"><dl>' + items.map(([label, n, href]) =>
    '<div><dt>' + esc(label) + '</dt><dd><a href="' + href + '"><span class="r5-n" aria-hidden="true" data-n="' + n + '">' + fmt(n) + '</span><span class="r5-vh">' + fmt(n) + '</span></a></dd></div>').join('') +
    (span ? '<div><dt>Event years</dt><dd>' + span + '</dd></div>' : '') +
    '</dl><p class="r5-note">Counts describe the reports stored on this computer, not accident rates.</p></div>';
  hero.after(sec);
  // Optional one-time count-up of the visible digits only; screen readers and copy always get the real value.
  if (!motionOK()) return;
  const nodes = sec.querySelectorAll('.r5-n'), t0 = performance.now(), dur = 600;
  const step = t => {
    const p = Math.min(1, (t - t0) / dur), e = 1 - Math.pow(1 - p, 3);
    nodes.forEach(n => { n.textContent = fmt(Math.round(+n.dataset.n * e)); });
    if (p < 1) requestAnimationFrame(step);
  };
  requestAnimationFrame(step);
}
stats();

/* 10 Loading state on Home: mirror the real status text into a data attribute for the status dot. */
const hs = $('homeState');
if (hs) {
  const mark = () => {
    const t = hs.textContent;
    hs.dataset.r5 = /^Search ready/.test(t) ? 'ready' : /unavailable|stopped|could not/i.test(t) ? 'failed' : 'loading';
  };
  new MutationObserver(mark).observe(hs, { childList: true, characterData: true, subtree: true });
  mark();
}

/* 14 Breadcrumbs from the Round 4.5 route groups (same grouping research.js uses for the active nav link). */
const PARENT = {
  research: ['Find reports', '#/search'],
  observatory: ['Explore findings', '#/explore'], atlas: ['Explore findings', '#/explore'],
  nexus: ['Explore findings', '#/explore'], reconstruct: ['Explore findings', '#/explore'],
  report: ['My research', '#/mine'],
  method: ['Help', '#/help'], archive: ['Help', '#/help'], evidence: ['Help', '#/help']
};
function reportLabel(file) {
  const r = (window.RITA_REPORTS || []).find(x => x.f === file);
  return r ? (r.acc || r.f) : null;
}
function crumbs() {
  document.querySelectorAll('.r5-crumbs').forEach(n => n.remove());
  const view = document.querySelector('#main>[data-view]:not([hidden])');
  if (!view || view.dataset.view === 'home') return;
  const key = view.dataset.view, h1 = view.querySelector('h1');
  const title = h1 ? h1.textContent.trim() : key;
  let file = null;
  try { file = decodeURIComponent(location.hash.split('/')[2] || ''); } catch { file = null; }
  const rep = file && /\.pdf$/i.test(file) ? reportLabel(file) : null;
  const trail = [['Home', '#/']];
  if (PARENT[key]) trail.push(PARENT[key]);
  trail.push([title, '#/' + key]);
  if (rep) trail.push([rep, null]);
  const nav = document.createElement('nav');
  nav.className = 'r5-crumbs'; nav.setAttribute('aria-label', 'Breadcrumb');
  nav.innerHTML = '<ol>' + trail.map(([t, href], i) => i === trail.length - 1
    ? '<li><span aria-current="page">' + esc(t) + '</span></li>'
    : '<li><a href="' + href + '">' + esc(t) + '</a></li>').join('') + '</ol>';
  const head = view.querySelector('.page-head .wrap');
  if (head) head.prepend(nav);
  else { nav.classList.add('wrap'); view.prepend(nav); }
}
window.addEventListener('hashchange', () => setTimeout(crumbs, 0));
crumbs();

/* 16/18 Report card in the library pane: preliminary badge + reused CL07 generic aircraft illustration. */
const pane = $('pane');
function card() {
  const meta = pane && pane.querySelector('.meta');
  if (!meta || meta.dataset.r5) return;
  meta.dataset.r5 = '1';
  const a = meta.querySelector('a[href*="library/pdfs/"]');
  if (!a) return;
  const file = decodeURIComponent(a.getAttribute('href').split('/').pop().split('#')[0]);
  const r = (window.RITA_REPORTS || []).find(x => x.f === file);
  if (!r) return;
  // The kicker already names the report type; add a badge only where it carries extra meaning.
  if (r.kind === 'Preliminary') {
    const b = document.createElement('span');
    b.className = 'r5-badge prelim';
    b.textContent = 'Preliminary · findings may change';
    meta.prepend(b);
  }
  const fig = window.RITA_AIRCRAFT && window.RITA_AIRCRAFT.figure(file, 's');
  if (fig) {
    const d = document.createElement('details');
    d.className = 'r5-card-ac';
    d.innerHTML = '<summary>Aircraft type (generic illustration)</summary>' + fig;
    const dl = meta.querySelector('dl');
    (dl || meta.querySelector('h3')).after(d);
  }
}
if (pane) { new MutationObserver(card).observe(pane, { childList: true }); card(); }

/* 9 Collapsible navigation for narrow windows (CSS shows the button only at <=600 px). */
const top = document.querySelector('header.top'), nav = top && top.querySelector('nav.main');
if (top && nav && !top.querySelector('.r5-menu')) {
  nav.id = nav.id || 'r5-nav';
  const m = document.createElement('button');
  m.type = 'button'; m.className = 'r5-menu'; m.textContent = 'Menu';
  m.setAttribute('aria-expanded', 'false'); m.setAttribute('aria-controls', nav.id);
  const set = open => { top.classList.toggle('r5-open', open); m.setAttribute('aria-expanded', String(open)); };
  m.onclick = () => set(!top.classList.contains('r5-open'));
  nav.addEventListener('click', e => { if (e.target.closest('a')) set(false); });
  top.addEventListener('keydown', e => { if (e.key === 'Escape' && top.classList.contains('r5-open')) { set(false); m.focus(); } });
  nav.before(m);
}

/* 12 Back to top: appears after two screen heights of scrolling; moves focus to the page heading. */
const bt = document.createElement('button');
bt.type = 'button'; bt.className = 'r5-top'; bt.textContent = 'Back to top'; bt.hidden = true;
document.body.append(bt);
function btState() {
  const blocked = document.querySelector('dialog[open]') || document.body.classList.contains('present') || ($('cinema') && !$('cinema').hidden);
  bt.hidden = !!blocked || window.scrollY < 2 * window.innerHeight;
}
addEventListener('scroll', btState, { passive: true });
addEventListener('resize', btState);
addEventListener('hashchange', () => setTimeout(btState, 0));
bt.onclick = () => {
  window.scrollTo({ top: 0, behavior: motionOK() ? 'smooth' : 'auto' });
  const h = document.querySelector('#main>[data-view]:not([hidden]) h1');
  if (h) { h.tabIndex = -1; h.focus({ preventScroll: true }); }
};

/* 11 '/' shortcut switch (WCAG 2.1.4). Default on, as in Round 4.5. When off, '/' is left alone. */
addEventListener('keydown', e => {
  if (e.key === '/' && store.get('rita.slashKey') === 'off') e.stopImmediatePropagation();
}, true);

/* Help: display and keyboard settings */
const sets = $('r5Settings');
if (sets) {
  sets.querySelectorAll('input[name=r5density]').forEach(i => {
    i.checked = i.value === document.documentElement.dataset.density;
    i.onchange = () => { document.documentElement.dataset.density = i.value; store.set('rita.density', i.value); };
  });
  const sk = $('r5Slash');
  if (sk) { sk.checked = store.get('rita.slashKey') !== 'off'; sk.onchange = () => store.set('rita.slashKey', sk.checked ? 'on' : 'off'); }
}
})();
