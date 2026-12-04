/* Deck QA sweep.
 * Run in the page context of the rendered deck, e.g. via the browser tool's
 * javascript_exec, and fix every reported hit before calling the deck done.
 * Returns a JSON string. Empty arrays across every section is the bar.
 */
(() => {
  const report = { overflow: [], deadSpace: [], escaping: [], svgOutOfBox: [],
                   lineCrossesBox: [], text: {} };
  const slides = [...document.querySelectorAll('.slide')];
  const titleOf = (s, i) => (s.querySelector('h1') || {}).textContent || `slide ${i}`;

  // 1. Body content taller than the slide allows.
  slides.forEach((s, i) => {
    const b = s.querySelector('.body');
    if (b && b.scrollHeight > b.clientHeight) {
      report.overflow.push({ i, title: titleOf(s, i), overBy: b.scrollHeight - b.clientHeight });
    }
  });

  // 1b. Dead space: body content filling less than 70% of the available height.
  //     A sparse slide is a layout defect, not a minimal design.
  slides.forEach((s, i) => {
    if (s.classList.contains('title-slide')) return;
    const b = s.querySelector('.body');
    if (!b) return;
    const br = b.getBoundingClientRect();
    let maxBottom = br.top;
    b.querySelectorAll('*').forEach(e => {
      const r = e.getBoundingClientRect();
      if (r.height && r.bottom > maxBottom) maxBottom = r.bottom;
    });
    const fill = (maxBottom - br.top) / br.height;
    if (fill < 0.7) {
      report.deadSpace.push({ i, title: titleOf(s, i), fill: +fill.toFixed(2) });
    }
  });

  // 2. Any element rendering outside its slide box.
  slides.forEach((s, i) => {
    const sr = s.getBoundingClientRect();
    s.querySelectorAll('*').forEach(e => {
      const r = e.getBoundingClientRect();
      if (!r.width && !r.height) return;
      if (r.right > sr.right + 1 || r.left < sr.left - 1 || r.bottom > sr.bottom + 1) {
        report.escaping.push({
          i, title: titleOf(s, i), tag: e.tagName,
          cls: String(e.className.baseVal ?? e.className).slice(0, 40)
        });
      }
    });
  });

  // 3. SVG shapes or text outside their own viewBox.
  //    Rotated nodes give false positives via getBBox; confirm with client rects.
  document.querySelectorAll('svg').forEach((sv, si) => {
    const vb = sv.viewBox.baseVal;
    if (!vb || !vb.width) return;
    sv.querySelectorAll('text,rect,path,line,circle,polygon,image').forEach(el => {
      let b; try { b = el.getBBox(); } catch (_) { return; }
      const out = b.x < vb.x - 1 || b.y < vb.y - 1 ||
                  b.x + b.width  > vb.x + vb.width  + 1 ||
                  b.y + b.height > vb.y + vb.height + 1;
      if (!out) return;
      const er = el.getBoundingClientRect(), sr = sv.getBoundingClientRect();
      const reallyOut = er.left < sr.left - 1 || er.right > sr.right + 1 ||
                        er.top  < sr.top  - 1 || er.bottom > sr.bottom + 1;
      if (reallyOut) {
        report.svgOutOfBox.push({ svg: si, tag: el.tagName, txt: (el.textContent || '').slice(0, 30) });
      }
    });
  });

  // 4. Connectors crossing boxes they do not connect.
  //    Hits on large background panels and dashed group containers are expected.
  document.querySelectorAll('svg').forEach((sv, si) => {
    const boxes = [...sv.querySelectorAll('rect')].map(r => ({
      x: +r.getAttribute('x'), y: +r.getAttribute('y'),
      w: +r.getAttribute('width'), h: +r.getAttribute('height')
    })).filter(r => r.w > 40 && r.h > 20 && r.w < 400 && r.h < 200); // content boxes only

    [...sv.querySelectorAll('path[d]')].forEach(p => {
      const isConnector = p.getAttribute('fill') === 'none' ||
                          (p.parentElement && p.parentElement.getAttribute('fill') === 'none');
      if (!isConnector) return;
      const d = p.getAttribute('d');
      const segs = []; let cx = 0, cy = 0;
      (d.match(/[A-Za-z][^A-Za-z]*/g) || []).forEach(t => {
        const c = t[0];
        const n = (t.slice(1).match(/-?[\d.]+/g) || []).map(Number);
        if (c === 'M') { cx = n[0]; cy = n[1]; }
        else if (c === 'L') { for (let k = 0; k < n.length; k += 2) { segs.push([cx, cy, n[k], n[k+1]]); cx = n[k]; cy = n[k+1]; } }
        else if (c === 'H') { n.forEach(v => { segs.push([cx, cy, v, cy]); cx = v; }); }
        else if (c === 'V') { n.forEach(v => { segs.push([cx, cy, cx, v]); cy = v; }); }
      });
      segs.forEach(([x1, y1, x2, y2]) => {
        boxes.forEach(r => {
          const t = 1.5;
          if (Math.min(x1,x2) < r.x + r.w - t && Math.max(x1,x2) > r.x + t &&
              Math.min(y1,y2) < r.y + r.h - t && Math.max(y1,y2) > r.y + t) {
            report.lineCrossesBox.push({ svg: si, d: d.slice(0, 44), box: [r.x, r.y, r.w, r.h] });
          }
        });
      });
    });
  });

  // 5. Banned characters, unless the user asked for them.
  const html = document.body.innerHTML;
  report.text.emDash = (html.match(/—|&mdash;/g) || []).length;
  report.text.emoji  = (html.match(/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}]/gu) || []).length;
  report.slides = slides.length;

  return JSON.stringify(report, null, 1);
})();
