/* BusFactor guided tour: a little tram (inline SVG, no library) rides to each part of the app and writes the help in a
   speech bubble above it. It runs in the page itself (st.html with JavaScript) or from a zero-height iframe on older
   Streamlit versions; either way it reaches the app through W/D below. Everything shown comes from __CONFIG__ (steps,
   translated text, colours); text is inserted with textContent, never as HTML. */
(function () {
  const W = window.frameElement ? window.parent : window;
  const D = W.document;
  const CFG = __CONFIG__;
  const REDUCED = !!(W.matchMedia && W.matchMedia('(prefers-reduced-motion: reduce)').matches);
  const sig = JSON.stringify([CFG.steps.map(s => s.title + s.text), CFG.ui]);

  let startAt = 0, hadTour = false;
  if (W.__bfTour) {
    if (W.__bfTour.sig === sig) return;          // the same tour is already running (Streamlit re-ran the script)
    hadTour = true; startAt = W.__bfTour.idx || 0;               // e.g. the language changed: keep the place, redraw in the new language
    W.__bfTour.destroy(false);
  }

  const C = CFG.colors;
  const css = `
  #bft-root { position: fixed; inset: 0; z-index: 2147483000; pointer-events: none; font-family: "Overpass", system-ui, sans-serif; }
  #bft-veil { position: fixed; inset: 0; background: rgba(13,28,36,.34); -webkit-backdrop-filter: blur(6px); backdrop-filter: blur(6px);
              opacity: 0; transition: opacity .55s ease; pointer-events: none; }
  #bft-veil.on { opacity: 1; }
  #bft-hl { position: fixed; border: 4px solid ${C.hi}; border-radius: 14px; box-shadow: 0 0 0 5px ${C.glow};
            transition: all .35s ease; opacity: 0; pointer-events: none; }
  #bft-hl.on { opacity: 1; animation: bftPulse 1.6s ease-in-out infinite; }
  @keyframes bftPulse { 50% { box-shadow: 0 0 0 10px ${C.glow}; } }
  #bft-tram { position: fixed; left: 0; top: 0; width: 96px; height: 64px; pointer-events: none; will-change: transform; }
  #bft-tram .car { position: absolute; inset: 0; transform: scaleX(var(--face, 1)); transition: transform .35s ease; }
  #bft-tram svg { width: 96px; height: 64px; overflow: visible; display: block; }
  #bft-tram .body { animation: bftIdle 2.6s ease-in-out infinite; }
  #bft-tram.walking .body { animation: bftRide .3s ease-in-out infinite; }
  #bft-tram .wheel { transform-box: fill-box; transform-origin: center; }
  #bft-tram.walking .wheel { animation: bftSpin .45s linear infinite; }
  #bft-tram.talking .lamp { animation: bftBlink .8s steps(2) infinite; }
  #bft-tram.jump .car { animation: bftArrive 1.05s cubic-bezier(.2,.7,.25,1) both; }
  @keyframes bftIdle { 50% { transform: translateY(-1px); } }
  @keyframes bftRide { 50% { transform: translateY(-2px); } }
  @keyframes bftSpin { to { transform: rotate(360deg); } }
  @keyframes bftBlink { 50% { opacity: .25; } }
  @keyframes bftArrive { 0% { transform: translateX(110vw); } 80% { transform: translateX(-10px); } 100% { transform: none; } }
  #bft-bubble { position: fixed; width: 340px; max-width: calc(100vw - 24px); background: ${C.bubble}; color: ${C.bubbleText};
                border-radius: 22px; padding: 14px 16px 12px; pointer-events: auto; box-shadow: 0 14px 34px rgba(13,28,36,.28); border: 2px solid ${C.hi};
                transition: opacity .18s ease, transform .22s ease; opacity: 0; transform: scale(.92); transform-origin: 40px 100%;
                pointer-events: none; }
  #bft-bubble.on { opacity: 1; transform: none; pointer-events: auto; }
  #bft-bubble .tail { position: absolute; border-radius: 50%; background: ${C.bubble}; border: 2px solid ${C.hi}; }
  #bft-bubble .tail.a { width: 14px; height: 14px; } #bft-bubble .tail.b { width: 8px; height: 8px; }
  #bft-bubble h3 { margin: 0 0 6px; font: 800 16px/1.25 "Overpass", system-ui, sans-serif; color: ${C.bubbleText}; }
  #bft-bubble p { margin: 0 0 10px; font-size: 14px; line-height: 1.5; min-height: 3em; color: ${C.bubbleText}; }
  #bft-bubble p .pen { display: inline-block; animation: bftPen .5s steps(2) infinite; }
  @keyframes bftPen { 50% { opacity: 0; } }
  #bft-bubble .row { display: flex; align-items: center; gap: 8px; }
  #bft-bubble .count { flex: 1; font-size: 12px; opacity: .75; white-space: nowrap; }
  #bft-bubble button { font: 600 13px/1 inherit; border: 0; border-radius: 999px; padding: 8px 12px; white-space: nowrap; cursor: pointer;
                       background: transparent; color: ${C.bubbleText}; border: 1.5px solid color-mix(in srgb, ${C.bubbleText} 35%, transparent); }
  #bft-bubble button.primary { background: ${C.accent}; color: ${C.onAccent}; border-color: ${C.accent}; }
  #bft-bubble button:focus-visible { outline: 3px solid ${C.accent}; outline-offset: 2px; }
  #bft-bubble button.link { border: 0; text-decoration: underline; padding: 8px 4px; opacity: .8; }
  @media (prefers-reduced-motion: reduce) {
    #bft-hl.on, #bft-tram .car, #bft-tram .body, #bft-tram .wheel, #bft-tram .lamp { animation: none !important; }
    #bft-bubble, #bft-hl, #bft-veil, #bft-tram .car { transition: none !important; }
  }`;
  const style = D.createElement('style'); style.id = 'bft-style'; style.textContent = css; D.head.appendChild(style);

  const root = D.createElement('div'); root.id = 'bft-root';
  const veil = D.createElement('div'); veil.id = 'bft-veil';
  const hl = D.createElement('div'); hl.id = 'bft-hl';
  const robot = D.createElement('div'); robot.id = 'bft-tram'; robot.setAttribute('aria-hidden', 'true');
  const bubble = D.createElement('div'); bubble.id = 'bft-bubble'; bubble.setAttribute('role', 'dialog');
  bubble.setAttribute('aria-label', CFG.ui.dialog); bubble.setAttribute('aria-live', 'polite');
  root.append(veil, hl, robot, bubble); D.body.appendChild(root);

  /* ---------- the tram: one inline SVG, drawn facing right (built node by node, never parsed from a string) ---------- */
  (function buildTram() {
    const NS = 'http://www.w3.org/2000/svg';
    const make = (parent, name, attrs) => {
      const e = D.createElementNS(NS, name);
      Object.keys(attrs).forEach(k => e.setAttribute(k, attrs[k]));
      parent.appendChild(e); return e;
    };
    const car = D.createElement('div'); car.className = 'car';
    const svg = make(car, 'svg', { viewBox: '0 0 96 64', 'aria-hidden': 'true' });
    make(svg, 'ellipse', { cx: 48, cy: 60, rx: 42, ry: 3.5, fill: 'rgba(13,28,36,.22)' });
    make(svg, 'path', { d: 'M40 14 L50 3 L60 14 M45 3 H55', fill: 'none', stroke: C.wheel, 'stroke-width': 2.4,
                        'stroke-linecap': 'round', 'stroke-linejoin': 'round' });                // pantograph
    const body = make(svg, 'g', { class: 'body' });
    make(body, 'path', { d: 'M6 18 Q6 13 11 13 H78 Q92 13 92 30 V44 Q92 49 87 49 H11 Q6 49 6 44 Z', fill: C.tram });
    [11, 30, 49].forEach(x => make(body, 'rect', { x: x, y: 19, width: 15, height: 13, rx: 3, fill: C.window }));
    make(body, 'path', { d: 'M69 19 H80 Q87 19 88 31 H69 Z', fill: C.window });                  // windscreen
    make(body, 'rect', { x: 6, y: 38, width: 86, height: 4, fill: C.stripe });                     // the second line
    make(body, 'circle', { class: 'lamp', cx: 88, cy: 44, r: 2.4, fill: '#FFE08A' });
    const sign = make(body, 'text', { x: 18.5, y: 29.5, 'font-size': 8, 'font-weight': 800, 'text-anchor': 'middle',
                                      fill: C.tram, 'font-family': 'Overpass, sans-serif' });
    sign.textContent = '2';                                                                          // route number
    [24, 72].forEach(cx => {
      const w = make(svg, 'g', { class: 'wheel' });
      make(w, 'circle', { cx: cx, cy: 51, r: 6, fill: C.wheel });
      make(w, 'path', { d: 'M' + cx + ' 46 V56 M' + (cx - 5) + ' 51 H' + (cx + 5), stroke: C.window, 'stroke-width': 1.6 });
    });
    robot.appendChild(car);
  })();

  /* ---------- finding things in the app ---------- */
  function visible(el) { const r = el.getBoundingClientRect(); return r.width > 4 && r.height > 4; }
  function find(step) {
    if (!step.css) return null;
    const matches = [].slice.call(D.querySelectorAll(step.css)).filter(visible);
    if (!step.match) return matches[0] || null;
    const words = [].concat(step.match).map(w => w.toLowerCase());
    return matches.find(el => words.some(w => (el.textContent || '').toLowerCase().indexOf(w) >= 0)) || null;
  }
  function navLabels() { return [].slice.call(D.querySelectorAll('[data-testid="stSidebar"] [role="radiogroup"] label')); }
  function activePage() {
    const labels = navLabels();
    const i = labels.findIndex(l => { const input = l.querySelector('input'); return input && input.checked; });
    return i;
  }
  function goToPage(i) {
    const labels = navLabels();
    if (labels[i] && activePage() !== i) { labels[i].click(); return true; }
    return false;
  }
  function waitFor(step, ms) {
    return new Promise(resolve => {
      const t0 = Date.now();
      (function poll() {
        const el = find(step);
        if (el || Date.now() - t0 > ms) { resolve(el); return; }
        setTimeout(poll, 140);
      })();
    });
  }

  /* ---------- placing the robot, the highlight and the cloud ---------- */
  const RW = 96, RH = 64, BW = 340;
  let cur = { x: Math.max(20, W.innerWidth - 120), y: Math.max(60, W.innerHeight - 140) };
  let target = null, idx = startAt, typing = null, walkTimer = null, token = 0, destroyed = false;

  function place(x, y) { robot.style.transform = 'translate(' + Math.round(x) + 'px,' + Math.round(y) + 'px)'; cur = { x: x, y: y }; }
  place(cur.x, cur.y);
  let entering = !REDUCED && !hadTour && startAt === 0;   // first time: the tram rolls in over a blurred page
  if (entering) robot.style.visibility = 'hidden';

  function standPoint(r) {
    const vw = W.innerWidth, vh = W.innerHeight, m = 8;
    const cand = [
      { x: r.right + 14, y: r.top + r.height / 2 - RH / 2 },
      { x: r.left - RW - 14, y: r.top + r.height / 2 - RH / 2 },
      { x: r.left + 12, y: r.bottom + 10 },
      { x: r.left + 12, y: r.top - RH - 10 },
    ];
    const fits = p => p.x >= m && p.y >= m + 4 && p.x + RW <= vw - m && p.y + RH <= vh - m;
    const ok = cand.find(fits);
    const p = ok || { x: Math.min(Math.max(m, r.left), vw - RW - m), y: Math.min(Math.max(m + 4, r.bottom - RH), vh - RH - m) };
    return p;
  }
  function placeBubble() {
    const vw = W.innerWidth, vh = W.innerHeight, bh = bubble.offsetHeight || 170;
    let left = cur.x + RW / 2 - 40, top = cur.y - bh - 30, below = false;
    if (top < 8) { top = cur.y + RH + 26; below = true; }
    left = Math.min(Math.max(8, left), vw - BW - 8);
    top = Math.min(Math.max(8, top), vh - bh - 8);
    bubble.style.left = left + 'px'; bubble.style.top = top + 'px';
    [].slice.call(bubble.querySelectorAll('.tail')).forEach(t => t.remove());
    const cx = Math.min(Math.max(14, cur.x + RW / 2 - left), BW - 14);
    const a = D.createElement('div'), b = D.createElement('div'); a.className = 'tail a'; b.className = 'tail b';
    if (below) { a.style.cssText = 'left:' + cx + 'px;top:-8px;'; b.style.cssText = 'left:' + (cx - 4) + 'px;top:-18px;'; }
    else { a.style.cssText = 'left:' + cx + 'px;bottom:-9px;'; b.style.cssText = 'left:' + (cx - 4) + 'px;bottom:-19px;'; }
    bubble.append(a, b);
  }
  function highlight() {
    if (!target || !D.body.contains(target)) { hl.classList.remove('on'); return; }
    const r = target.getBoundingClientRect();
    hl.style.left = (r.left - 6) + 'px'; hl.style.top = (r.top - 6) + 'px';
    hl.style.width = (r.width + 12) + 'px'; hl.style.height = (r.height + 12) + 'px';
    hl.classList.add('on');
  }
  function walkTo(p, done) {
    const dx = p.x - cur.x, dy = p.y - cur.y, dist = Math.hypot(dx, dy);
    if (Math.abs(dx) > 8) robot.style.setProperty('--face', dx > 0 ? 1 : -1);   // the tram faces the way it rides
    if (REDUCED || dist < 6) { place(p.x, p.y); done(); return; }
    const ms = Math.min(1700, 450 + dist * 1.6);
    robot.style.transition = 'transform ' + ms + 'ms cubic-bezier(.45,.05,.3,1)';
    robot.classList.add('walking');
    place(p.x, p.y);
    clearTimeout(walkTimer);
    walkTimer = setTimeout(function () { robot.classList.remove('walking'); robot.style.transition = ''; done(); }, ms + 40);
  }

  /* ---------- the thought cloud and its writing effect ---------- */
  function renderBubble(step, writing) {
    bubble.textContent = '';
    const h = D.createElement('h3'); h.textContent = step.title;
    const p = D.createElement('p');
    const row = D.createElement('div'); row.className = 'row';
    const count = D.createElement('span'); count.className = 'count';
    count.textContent = CFG.ui.step.replace('{n}', idx + 1).replace('{m}', CFG.steps.length);
    const skip = D.createElement('button'); skip.className = 'link'; skip.type = 'button'; skip.textContent = idx === CFG.steps.length - 1 ? '' : CFG.ui.skip;
    skip.onclick = function () { finish(); };
    const back = D.createElement('button'); back.type = 'button'; back.textContent = CFG.ui.back; back.disabled = idx === 0; back.style.opacity = idx === 0 ? .4 : 1;
    back.onclick = function () { go(idx - 1); };
    const next = D.createElement('button'); next.type = 'button'; next.className = 'primary';
    next.textContent = idx === CFG.steps.length - 1 ? CFG.ui.finish : CFG.ui.next;
    next.onclick = function () { idx === CFG.steps.length - 1 ? finish() : go(idx + 1); };
    row.append(count, skip, back, next);
    bubble.append(h, p, row);
    p.textContent = step.text; p.style.minHeight = p.offsetHeight + 'px';   // reserve the full height first: the cloud never grows over the robot
    placeBubble();
    void bubble.offsetWidth;          // so the pop-in animates from the new spot
    bubble.classList.add('on');
    write(p, step.text, writing);
    return next;
  }
  function write(p, text, writing) {
    clearInterval(typing);
    const pen = D.createElement('span'); pen.className = 'pen'; pen.textContent = ' ✍';
    if (!writing || REDUCED) { p.textContent = text; return; }
    let i = 0; p.textContent = ''; const node = D.createTextNode(''); p.append(node, pen);
    robot.classList.add('talking');
    typing = setInterval(function () {
      i += 2; node.nodeValue = text.slice(0, i);
      if (i >= text.length) { clearInterval(typing); pen.remove(); robot.classList.remove('talking'); }
    }, 22);
  }

  /* ---------- the tour ---------- */
  async function go(n) {
    if (destroyed) return;
    idx = Math.max(0, Math.min(CFG.steps.length - 1, n)); W.__bfTour.idx = idx;
    const my = ++token, step = CFG.steps[idx];
    clearInterval(typing); robot.classList.remove('talking'); hl.classList.remove('on');
    veil.classList.toggle('on', !step.css);   // the page is blurred only while the robot talks in the middle (first and last step)
    bubble.classList.remove('on');   // close the cloud while the robot walks; it opens again at the new spot
    bubble.setAttribute('aria-busy', 'true');
    if (step.page !== null && step.page !== undefined) {
      if (goToPage(step.page)) await new Promise(r => setTimeout(r, 450));
    }
    target = step.css ? await waitFor(step, 7000) : null;
    if (destroyed || my !== token) return;
    let p;
    if (target) {
      target.scrollIntoView({ block: 'center', behavior: REDUCED ? 'auto' : 'smooth' });
      await new Promise(r => setTimeout(r, REDUCED ? 0 : 380));
      if (destroyed || my !== token) return;
      p = standPoint(target.getBoundingClientRect());
    } else {
      p = { x: Math.max(20, W.innerWidth / 2 - RW / 2), y: Math.max(120, W.innerHeight / 2 - 40) };
    }
    const arrived = function () {
      if (destroyed || my !== token) return;
      highlight();
      bubble.removeAttribute('aria-busy');
      const next = renderBubble(step, true);
      next.focus({ preventScroll: true });
      W.__bfTour.report.push({ step: step.id, found: !!target });
    };
    if (entering) {
      entering = false; place(p.x, p.y);
      robot.style.visibility = ''; robot.classList.add('jump');
      walkTimer = setTimeout(function () { robot.classList.remove('jump'); arrived(); }, 1100);
    } else walkTo(p, arrived);
  }
  function finish() {
    const stop = D.querySelector('.st-key-tour-stop button');
    destroy(true);
    if (stop) stop.click();          // tells the app the tour is over (the sidebar button)
  }
  function destroy(full) {
    destroyed = true; clearInterval(typing); clearTimeout(walkTimer);
    W.removeEventListener('keydown', onKey, true); W.removeEventListener('resize', onResize); D.removeEventListener('click', onStopClick, true);
    clearInterval(follow); root.remove(); style.remove();
    if (full) delete W.__bfTour;
  }
  function onKey(e) {
    if (e.key === 'Escape') { e.preventDefault(); finish(); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); idx === CFG.steps.length - 1 ? finish() : go(idx + 1); }
    else if (e.key === 'ArrowLeft' && idx > 0) { e.preventDefault(); go(idx - 1); }
  }
  function onResize() { highlight(); placeBubble(); }
  // The sidebar "Stop the tutorial" button (or the app dropping the tour) must remove the robot too: the script lives in
  // the page and would otherwise outlive the Streamlit element that started it.
  function onStopClick(e) { if (e.target && e.target.closest && e.target.closest('.st-key-tour-stop')) destroy(true); }
  D.addEventListener('click', onStopClick, true);
  function loaderAlive() { return W.frameElement ? W.frameElement.isConnected : !!D.getElementById('bf-tour-loader'); }
  let missing = 0;
  W.addEventListener('keydown', onKey, true); W.addEventListener('resize', onResize);
  const follow = setInterval(function () {
    if (destroyed) return;
    missing = loaderAlive() ? 0 : missing + 1;
    if (missing >= 4) { destroy(true); return; }      // the app no longer asks for the tour (about 1.6 s, so a quick re-run does not end it)
    highlight();
  }, 400);   // the page may move under the highlight

  W.__bfTour = { sig: sig, idx: idx, report: [], destroy: destroy, go: go, finish: finish };
  go(startAt);
})();
