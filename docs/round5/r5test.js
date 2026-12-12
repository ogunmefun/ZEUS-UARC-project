// Round 5 checks against a mock server (static site + /api/status ready). Usage: node r5test.js
const { chromium } = require('playwright');
const ROUTES = ['', 'search', 'explore', 'mine', 'help', 'research', 'observatory', 'atlas', 'nexus', 'reconstruct', 'report', 'evidence', 'method', 'archive'];
const VPS = [[1440, 900], [1333, 830], [1024, 700], [683, 467], [640, 400], [390, 800]];
const out = { pass: 0, fail: 0, rows: [] };
const ok = (name, cond, info = '') => { out[cond ? 'pass' : 'fail']++; out.rows.push((cond ? 'PASS ' : 'FAIL ') + name + (info ? ' · ' + info : '')); };
const wait = ms => new Promise(r => setTimeout(r, ms));
(async () => {
  const b = await chromium.launch();
  // 1. Layout matrix, before and after
  for (const [label, port] of [['before', 9101], ['after', 9102]]) {
    let worst = 0, bad = [], errs = [], ext = new Set(), single = 0, total = 0;
    for (const [w, h] of VPS) {
      const ctx = await b.newContext({ viewport: { width: w, height: h }, reducedMotion: 'reduce' });
      const p = await ctx.newPage();
      p.on('pageerror', e => errs.push(e.message));
      p.on('request', r => { const u = new URL(r.url()); if (u.hostname !== '127.0.0.1') ext.add(u.host); });
      await p.goto(`http://127.0.0.1:${port}/#/`); await p.waitForFunction(() => window.RITA_OBSERVATORY, null, { timeout: 15000 });
      for (const r of ROUTES) {
        await p.evaluate(x => { location.hash = '#/' + x; }, r); await wait(150);
        const m = await p.evaluate(() => ({ o: document.documentElement.scrollWidth - document.documentElement.clientWidth, v: document.querySelectorAll('#main>[data-view]:not([hidden])').length }));
        total++; if (m.v === 1) single++;
        if (m.o > 0) bad.push(`${r || 'home'}@${w}x${h}:${m.o}px`); worst = Math.max(worst, m.o);
      }
      await ctx.close();
    }
    ok(`[${label}] no horizontal overflow, ${ROUTES.length} routes x ${VPS.length} viewports`, bad.length === 0, bad.join(' ') || '0 px');
    ok(`[${label}] exactly one view visible per route`, single === total, `${single}/${total}`);
    ok(`[${label}] no JavaScript errors`, errs.length === 0, errs.slice(0, 3).join(' | '));
    ok(`[${label}] network to 127.0.0.1 only`, ext.size === 0, [...ext].join(','));
  }
  const base = 'http://127.0.0.1:9102/';
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 } });
  const p = await ctx.newPage(); const errs = []; p.on('pageerror', e => errs.push(e.message));
  await p.goto(base + '#/'); await p.waitForFunction(() => window.RITA_OBSERVATORY);
  // 2. Statistics equal values computed from the data files; DOM accessible text is real from first paint
  const st = await p.evaluate(() => {
    const R = window.RITA_REPORTS, A = window.RITA_ATLAS.meta;
    const want = [R.length, R.filter(r => r.kind === 'Final').length, R.filter(r => r.kind === 'Preliminary').length, A.mapped].map(n => n.toLocaleString('en-US'));
    const got = [...document.querySelectorAll('.r5-stats .r5-vh')].map(n => n.textContent);
    return { want, got };
  });
  ok('4 statistics: screen-reader values equal computed data', JSON.stringify(st.want) === JSON.stringify(st.got), st.got.join(', '));
  await wait(900);
  const vis = await p.evaluate(() => [...document.querySelectorAll('.r5-stats .r5-n')].map(n => n.textContent));
  ok('4 statistics: visible values settle on the real numbers', JSON.stringify(vis) === JSON.stringify(st.want), vis.join(', '));
  // 3. Radar timing (motion allowed)
  const rad = await p.evaluate(() => { const s = getComputedStyle(document.querySelector('.r5-sweep')); return { n: s.animationName, d: parseFloat(s.animationDuration), it: s.animationIterationCount, pe: getComputedStyle(document.querySelector('.hero svg.paths')).pointerEvents, ah: document.querySelector('.hero svg.paths').getAttribute('aria-hidden') }; });
  ok('1 radar: animates <= 5 s total then rests', rad.n === 'r5-sweep' && rad.d * +rad.it <= 5, `${rad.d}s x ${rad.it}`);
  ok('1 radar: decorative, never intercepts input', rad.pe === 'none' && rad.ah === 'true');
  // 4. Active nav indicator and breadcrumbs
  for (const r of ['', 'search', 'explore', 'mine', 'help', 'observatory', 'report', 'method']) {
    await p.evaluate(x => { location.hash = '#/' + x; }, r); await wait(120);
    const n = await p.evaluate(() => ({ cur: [...document.querySelectorAll('nav.main a[aria-current]')].map(a => a.textContent), sh: document.querySelector('nav.main a[aria-current]') && getComputedStyle(document.querySelector('nav.main a[aria-current]')).boxShadow, cr: [...document.querySelectorAll('.r5-crumbs li')].map(l => l.textContent), last: document.querySelector('.r5-crumbs li:last-child [aria-current=page]') !== null, h1: document.activeElement.tagName }));
    ok(`6 nav indicator on #/${r}: one current link with gold bar`, n.cur.length === 1 && /200, 165, 107/.test(n.sh || ''), n.cur.join());
    if (r) ok(`14 breadcrumbs on #/${r}`, n.cr.length >= 2 && n.last, n.cr.join(' > '));
    ok(`focus still moves to page heading on #/${r}`, n.h1 === 'H1');
  }
  await p.evaluate(() => { location.hash = '#/atlas/ntsb_100285.pdf'; }); await wait(300);
  const crRep = await p.evaluate(() => [...document.querySelectorAll('.r5-crumbs li')].map(l => l.textContent).join(' > '));
  ok('14 breadcrumbs include the report on a deep link', /CEN19FA323$/.test(crRep), crRep);
  // 5. Hover/focus cause no layout shift
  await p.evaluate(() => { location.hash = '#/'; }); await wait(200);
  const targets = ['nav.main a:nth-child(2)', 'nav.main a:nth-child(3)', '.links45>a', '.links45>button', '#cmdkBtn'];
  let shift = [];
  for (const sel of targets) {
    const r0 = await p.locator(sel).first().boundingBox(); await p.locator(sel).first().hover(); await wait(200);
    const r1 = await p.locator(sel).first().boundingBox();
    if (JSON.stringify(r0) !== JSON.stringify(r1)) shift.push(sel);
  }
  ok('7 hover: no element moves or resizes', shift.length === 0, shift.join(','));
  await p.mouse.move(5, 890);
  await p.keyboard.press('Tab'); await p.keyboard.press('Tab');
  const fr = await p.evaluate(() => { const s = getComputedStyle(document.activeElement); return s.outlineStyle + ' ' + s.outlineWidth; });
  ok('7 keyboard focus is visible', /solid/.test(fr) && parseFloat(fr.split(' ')[1]) >= 2, fr);
  // 6. '/' shortcut and its switch
  await p.locator('body').click({ position: { x: 5, y: 700 } }); await p.keyboard.press('/'); await wait(150);
  const open1 = await p.evaluate(() => document.getElementById('cmdk').open);
  await p.keyboard.press('Escape'); await wait(100);
  await p.locator('#homeQ').fill(''); await p.locator('#homeQ').focus(); await p.keyboard.type('a/b');
  const typed = await p.locator('#homeQ').inputValue();
  await p.evaluate(() => { location.hash = '#/help'; }); await wait(200);
  await p.locator('#r5Slash').uncheck();
  await p.locator('body').click({ position: { x: 5, y: 860 } }); await p.keyboard.press('/'); await wait(150);
  const open2 = await p.evaluate(() => document.getElementById('cmdk').open);
  await p.keyboard.press('Control+k'); await wait(150);
  const open3 = await p.evaluate(() => document.getElementById('cmdk').open);
  await p.keyboard.press('Escape'); await p.locator('#r5Slash').check();
  ok('11 "/" opens All tools by default', open1);
  ok('11 "/" types normally in a field', typed === 'a/b', typed);
  ok('11 switch off: "/" ignored, Ctrl+K still works', !open2 && open3);
  // 7. Density persists, targets stay >= 24 px
  await p.locator('input[name=r5density][value=compact]').check(); await p.reload(); await p.waitForFunction(() => window.RITA_OBSERVATORY);
  const dens = await p.evaluate(() => document.documentElement.dataset.density);
  await p.evaluate(() => { location.hash = '#/'; }); await wait(200);
  const small = await p.evaluate(() => [...document.querySelectorAll('nav.main a,.links45>*,#cmdkBtn,#startSearch button,.r5-stats a')].filter(e => { const r = e.getBoundingClientRect(); return r.width && (r.height < 24 || r.width < 24); }).map(e => e.textContent.trim().slice(0, 20)));
  ok('22 compact preference persists after reload', dens === 'compact');
  ok('22 compact keeps targets >= 24x24', small.length === 0, small.join(','));
  await p.screenshot({ path: 'after-home-compact.png' });
  await p.evaluate(() => { location.hash = '#/help'; }); await wait(200);
  await p.locator('input[name=r5density][value=comfortable]').check();
  // 8. Back to top
  await p.evaluate(() => { location.hash = '#/observatory'; }); await wait(400);
  const tall = await p.evaluate(() => document.documentElement.scrollHeight / innerHeight);
  await p.evaluate(() => scrollTo(0, 0)); await wait(100);
  const h0 = await p.locator('.r5-top').isVisible();
  await p.evaluate(() => scrollTo(0, 3 * innerHeight)); await wait(200);
  const h1v = await p.locator('.r5-top').isVisible();
  await p.locator('.r5-top').click(); await wait(900);
  const after = await p.evaluate(() => ({ y: scrollY, f: document.activeElement.tagName }));
  ok('12 back-to-top hidden at top, shown after 2 screens', !h0 && (tall < 3 || h1v), `page ${tall.toFixed(1)} screens`);
  ok('12 back-to-top returns to top and focuses the heading', after.y === 0 && after.f === 'H1', JSON.stringify(after));
  await p.evaluate(() => scrollTo(0, 3 * innerHeight)); await wait(150);
  await p.keyboard.press('Control+k'); await wait(200);
  ok('12 back-to-top hidden while a dialog is open', !(await p.locator('.r5-top').isVisible()));
  await p.keyboard.press('Escape');
  // 9. Library card: preliminary badge, aircraft figure reused from CL07
  await p.evaluate(() => { const r = window.RITA_REPORTS.find(x => x.kind === 'Preliminary'); location.hash = '#/research/' + encodeURIComponent(r.f); }); await wait(500);
  const card = await p.evaluate(() => ({ b: document.querySelector('#pane .r5-badge')?.textContent, fig: document.querySelector('#pane .r5-card-ac img')?.getAttribute('src'), alt: document.querySelector('#pane .r5-card-ac img')?.alt, pdf: !!document.querySelector('#pane a[href*="library/pdfs/"]'), tools: !!document.querySelector('#pane .related45') }));
  ok('16/18 preliminary report shows "findings may change"', /may change/.test(card.b || ''), card.b);
  ok('5 aircraft illustration reused from CL07 with honest alt text', /^assets\/aircraft\/.+\.svg$/.test(card.fig || '') && /Not to scale. Not the accident aircraft/.test(card.alt || ''), card.fig);
  ok('16/18 original PDF link and Round 4.5 tools kept', card.pdf && card.tools);
  await p.locator('#pane .r5-card-ac summary').click(); await wait(150);
  await p.screenshot({ path: 'after-research-prelim.png' });
  // 10. Classic presentation from Help still works
  await p.evaluate(() => { location.hash = '#/help'; }); await wait(200);
  await p.locator('#presentBtn').click(); await wait(300);
  const pres = await p.evaluate(() => document.body.classList.contains('present') && location.hash);
  await p.keyboard.press('Escape'); await wait(200);
  ok('Present (in Help) still opens the classic presentation', pres === '#/evidence', String(pres));
  // 11. Favicon and edition
  const fav = await p.evaluate(async () => { const l = document.querySelector('link[rel=icon]'); const r = await fetch(l.href); return { s: r.status, n: (await r.text()).length }; });
  ok('19 favicon served locally, <= 2 KB', fav.s === 200 && fav.n <= 2048, fav.n + ' bytes');
  const ed = await p.evaluate(() => document.querySelector('footer.site .r5-edition').textContent);
  ok('21 edition line present, no release claim', /Round 5 review candidate/.test(ed) && !/release|v1\.0/i.test(ed), ed);
  ok('no JavaScript errors in functional checks', errs.length === 0, errs.join(' | '));
  await ctx.close();
  // 12. Reduced motion
  const rc = await b.newContext({ viewport: { width: 1440, height: 900 }, reducedMotion: 'reduce' });
  const rp = await rc.newPage(); await rp.goto(base + '#/'); await rp.waitForFunction(() => window.RITA_OBSERVATORY); await wait(30);
  const rm = await rp.evaluate(() => ({ radar: getComputedStyle(document.querySelector('.r5-sweep')).animationName, view: getComputedStyle(document.querySelector('[data-view=home]')).animationName, n: [...document.querySelectorAll('.r5-stats .r5-n')].map(n => n.textContent).join(',') }));
  ok('reduced motion: no radar, view fade or count-up', rm.radar === 'none' && rm.view === 'none' && rm.n.startsWith('1,699'), JSON.stringify(rm));
  await rp.screenshot({ path: 'after-home-reduced.png' });
  await rc.close();
  // 13. Narrow window menu
  for (const [w, h, expect] of [[390, 800, true], [640, 400, false], [683, 467, false]]) {
    const c = await b.newContext({ viewport: { width: w, height: h }, reducedMotion: 'reduce' }); const q = await c.newPage();
    await q.goto(base + '#/'); await q.waitForFunction(() => window.RITA_OBSERVATORY);
    const m = await q.evaluate(() => ({ btn: getComputedStyle(document.querySelector('.r5-menu')).display !== 'none', nav: getComputedStyle(document.querySelector('nav.main')).display !== 'none' }));
    if (expect) {
      await q.locator('.r5-menu').click(); const opened = await q.locator('nav.main').isVisible();
      await q.locator('nav.main a', { hasText: 'Help' }).click(); await wait(150);
      const closedAfterNav = !(await q.locator('nav.main').isVisible()) && /help/.test(q.url());
      await q.locator('.r5-menu').click(); await q.keyboard.press('Escape');
      const esc = await q.evaluate(() => document.activeElement.className === 'r5-menu' && document.querySelector('.r5-menu').getAttribute('aria-expanded') === 'false');
      await q.screenshot({ path: 'after-390-menu.png' });
      ok(`9 menu at ${w}px: collapsed, opens, closes after navigation and on Escape`, m.btn && !m.nav && opened && closedAfterNav && esc);
    } else ok(`9 full navigation kept at ${w}x${h}`, !m.btn && m.nav);
    await c.close();
  }
  // 14. Forced colours
  const fc = await b.newContext({ viewport: { width: 1440, height: 900 }, forcedColors: 'active', reducedMotion: 'reduce' });
  const fp = await fc.newPage(); await fp.goto(base + '#/explore'); await fp.waitForFunction(() => window.RITA_OBSERVATORY); await wait(200);
  const td = await fp.evaluate(() => getComputedStyle(document.querySelector('nav.main a[aria-current]')).textDecorationLine);
  ok('forced colours: active link still marked (underline)', /underline/.test(td), td);
  await fp.screenshot({ path: 'after-forced-colors.png' }); await fc.close();
  // 15. Screenshots for the report
  for (const [w, h, r, f] of [[1440, 900, '', 'r5-home-1440'], [1333, 830, 'explore', 'r5-explore-1333'], [1024, 700, 'observatory', 'r5-observatory-1024'], [683, 467, 'research/ntsb_100285.pdf', 'r5-research-683'], [1440, 900, 'help', 'r5-help-1440']]) {
    for (const [lab, port] of [['before', 9101], ['after', 9102]]) {
      const c = await b.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 1 }); const q = await c.newPage();
      await q.goto(`http://127.0.0.1:${port}/#/` + r); await q.waitForFunction(() => window.RITA_OBSERVATORY); await wait(5000);
      await q.screenshot({ path: `${f}-${lab}.png` }); await c.close();
    }
  }
  await b.close();
  console.log(out.rows.join('\n')); console.log(`\n${out.pass} passed, ${out.fail} failed`);
})();
