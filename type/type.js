/* 제목 글자 고르기 — 손으로 쓴 파일. 견본 상자([data-ts="스타일 id"])를 채운다.
   아르데코 · 블랙레터는 한글 무료 글꼴이 없어 ㄱ · ㄴ · ㄷ · ㅏ 를 SVG로 직접 그렸다(가나다 전용).
   그 밖은 글꼴 + CSS라 #tstx 입력칸의 글자로 바뀐다. 쓰는 곳: type.html, present.html 카드 그림. */
(function () {
  const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const C = t => [...t].map((c, i) => `<span style="--i:${i};--w:${Math.sin(i * 1.6).toFixed(2)}">${c === ' ' ? '&nbsp;' : esc(c)}</span>`).join('');
  const STAR = 'M10 0L12.2 7.8 20 10 12.2 12.2 10 20 7.8 12.2 0 10 7.8 7.8Z';

  function deco() {   // 굵은 면(속에 가는 선) + 머리카락 선 + 마름모 끝
    const G = '#d9b45a', D = '#12301f';
    const R = (x, y, w, h) => { const hz = w > h; return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${G}"/><line x1="${hz ? x + 3 : x + w / 2}" y1="${hz ? y + h / 2 : y + 3}" x2="${hz ? x + w - 3 : x + w / 2}" y2="${hz ? y + h / 2 : y + h - 3}" stroke="${D}" stroke-width="1.3"/>`; };
    const L = (a, b, c, d) => `<line x1="${a}" y1="${b}" x2="${c}" y2="${d}" stroke="${G}" stroke-width="2.6"/>`;
    const M = (x, y, r = 3.6) => `<path d="M${x} ${y - r}L${x + r} ${y}L${x} ${y + r}L${x - r} ${y}Z" fill="${G}"/>`;
    const K = [R(10, 20, 42, 10) + L(50, 30, 26, 82) + M(25, 86), L(18, 18, 18, 72) + R(18, 72, 38, 10) + M(18, 13), L(14, 21, 54, 21) + R(14, 21, 10, 61) + R(14, 72, 42, 10) + M(58, 21)];
    const A = R(68, 12, 11, 76) + L(79, 49, 93, 49) + M(97, 49);
    return `<svg class="word" viewBox="0 0 300 100" role="img" aria-label="가나다 아르데코">${K.map((k, i) => `<g transform="translate(${i * 100} 0)">${k}${A}</g>`).join('')}</svg>`;
  }
  function black() {  // 넓은 펜촉(45°): 획 A→B 를 펜촉 벡터 n 만큼 민 평행사변형
    const ink = '#1d1410', red = '#a3201b', n = [11, -11];
    const P = (a, b, c = ink) => `<polygon points="${a[0]},${a[1]} ${b[0]},${b[1]} ${b[0] + n[0]},${b[1] + n[1]} ${a[0] + n[0]},${a[1] + n[1]}" fill="${c}"/>`;
    const M = (x, y, c, r = 4) => `<path d="M${x} ${y - r}L${x + r} ${y}L${x} ${y + r}L${x - r} ${y}Z" fill="${c}"/>`;
    const K = [c => P([10, 28], [44, 28], c) + P([44, 28], [44, 64], c) + P([44, 64], [30, 84], c) + M(7, 31, c),
               c => P([16, 16], [16, 70], c) + P([16, 76], [50, 76], c) + P([50, 76], [57, 67], c),
               c => P([14, 24], [48, 24], c) + P([14, 24], [14, 70], c) + P([14, 76], [50, 76], c)];
    const A = P([68, 12], [68, 82]) + P([68, 82], [61, 91]) + P([75, 50], [88, 50]);
    return `<svg class="word" viewBox="0 0 300 100" role="img" aria-label="가나다 블랙레터">${K.map((k, i) => `<g transform="translate(${i * 100} 0)">${k(i ? ink : red)}${A}</g>`).join('')}</svg>`
      + `<svg class="orn" viewBox="0 0 200 12" aria-hidden="true"><line x1="0" y1="6" x2="88" y2="6" stroke="${ink}" stroke-width="1.2"/><line x1="112" y1="6" x2="200" y2="6" stroke="${ink}" stroke-width="1.2"/>${M(100, 6, red, 5)}</svg>`;
  }
  let burst; { let s = 11; const r = () => (s = s * 16807 % 2147483647) / 2147483647; const p = []; for (let i = 0; i < 22; i++) { const a = i / 22 * Math.PI * 2, d = (i % 2 ? 30 : 48) + r() * 4; p.push((50 + Math.cos(a) * d).toFixed(1) + ',' + (50 + Math.sin(a) * d).toFixed(1)); } burst = p.join(' '); }

  const V = {
    acid: t => `<svg class="star" viewBox="0 0 20 20"><path d="${STAR}"/></svg><div class="t">${esc(t)}</div>`,
    glitch: t => `<div class="t" data-x="${esc(t)}">${esc(t)}</div>`,
    inflate: t => `<div class="t">${esc(t)}</div>`,
    bauhaus: t => `<i class="ci"></i><i class="sq"></i><i class="tr"></i><i class="bl"></i><div class="t">${esc(t)}</div>`,
    deco: () => deco(),
    outline: t => `<div class="ls"><b>${esc(t)}</b><b>${esc(t)}</b><b class="f">${esc(t)}</b></div>`,
    mono: t => `<div class="dots"><i></i><i></i><i></i></div><small>&gt; font --mono</small><div class="t">${esc(t)}<i class="cur"></i></div>`,
    hand: t => `<div class="t">${esc(t)}</div><svg class="swash" viewBox="0 0 200 30"><path d="M4 22C60 30 120 2 196 12"/></svg><svg class="hr" viewBox="0 0 24 22"><path d="M12 20C4 14 1 10 3 6s7-4 9 1c2-5 7-5 9-1s-1 8-9 14Z"/></svg>`,
    minimal: t => `<i class="dot"></i><div class="t">${esc(t)}</div><i class="ln"></i>`,
    brutal: t => `<div class="a">${esc(t)}</div><div class="b">${esc(t)}</div><small>콘크리트 / 날것<br>장식 없음<br>1950년부터</small>`,
    neo: t => `<span class="lab">네오 / 002</span><div class="box"><div class="t">${esc(t)}</div></div>`,
    swiss: t => `<i class="bar"></i><div class="t">${esc(t)}</div><small>격자 체계<br>왼쪽 정렬</small>`,
    editorial: t => `<i class="rule"></i><div class="t">${C(t)}</div><small>제9호</small>`,
    chunky: t => `<div class="t">${esc(t)}</div>`,
    groovy: t => `<div class="t">${C(t)}</div>`,
    y2k: t => `<svg class="sp" viewBox="0 0 20 20"><path d="${STAR}"/></svg><div class="t">${esc(t)}</div>`,
    pixel: t => `<canvas data-px="${esc(t)}"></canvas><small>▶ 시작 버튼을 누르세요</small>`,
    kinetic: t => `<div class="t">${C(t)}</div>`,
    neon: t => `<div class="t">${esc(t)}</div><i class="tube"></i>`,
    graffiti: t => `<div class="t">${esc(t)}</div><i class="d" style="left:31%;height:16%"></i><i class="d" style="left:47%;height:10%"></i><i class="d" style="left:63%;height:20%"></i>`,
    black: () => black(),
    stencil: t => `<div class="fr"><div class="t">${esc(t)}</div><small>제3호 · 취급주의</small></div>`,
    comic: t => `<svg class="burst" viewBox="0 0 100 100" preserveAspectRatio="none"><polygon points="${burst}" fill="#fff" stroke="#111" stroke-width="1.6" vector-effect="non-scaling-stroke"/></svg><div class="t">${esc(t)}!</div>`,
    collage: t => `<i class="tape"></i><div class="t">${C(t)}</div>`,
    extrude: t => `<div class="t">${esc(t)}</div>`,
    grad: t => `<div class="t">${esc(t)}</div>`,
    emboss: t => `<div class="t">${esc(t)}</div>`
  };
  const HAND = { deco: 1, black: 1 };

  async function pixel(cv) {   // 글자를 16px 판에 그린 뒤 점 하나 = 네모 하나로 키운다
    const t = cv.dataset.px, W = cv.clientWidth, H = cv.clientHeight; if (!W || !H) return;
    try { await document.fonts.load('16px "Black Han Sans"'); } catch (e) {}
    const o = document.createElement('canvas'), ox = o.getContext('2d'), f = '16px "Black Han Sans",sans-serif';
    ox.font = f; const w = Math.ceil(ox.measureText(t).width) + 2; o.width = w; o.height = 20; ox.font = f; ox.fillText(t, 1, 16);
    const d = ox.getImageData(0, 0, w, 20).data, dpr = window.devicePixelRatio || 1;
    cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
    const x = cv.getContext('2d'); x.scale(dpr, dpr);
    const b = Math.max(1, Math.floor(Math.min(W * .84 / w, H * .62 / 20))), x0 = Math.round((W - w * b) / 2), y0 = Math.round((H - 20 * b) / 2 - H * .05);
    for (const pass of [0, 1]) for (let yy = 0; yy < 20; yy++) for (let xx = 0; xx < w; xx++) {
      if (d[(yy * w + xx) * 4 + 3] < 110) continue;
      x.fillStyle = pass ? (yy < 10 ? '#ffd23f' : '#ff7a1a') : '#5b1f7a';
      x.fillRect(x0 + xx * b + (pass ? 0 : b), y0 + yy * b + (pass ? 0 : b), b, b);
    }
  }
  const pxRO = new ResizeObserver(es => es.forEach(e => pixel(e.target)));

  if (!document.getElementById('ts-acid')) document.body.insertAdjacentHTML('beforeend', '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><filter id="ts-acid"><feTurbulence type="fractalNoise" baseFrequency=".03 .07" numOctaves="2" seed="7"/><feDisplacementMap in="SourceGraphic" scale="12" xChannelSelector="R" yChannelSelector="G"/></filter></svg>');

  function render(t) {
    t = (t || '').trim() || '가나다';
    const fs = (22 * 3 / Math.max([...t].length, 3)).toFixed(2) + 'cqw';
    pxRO.disconnect();
    document.querySelectorAll('[data-ts]').forEach(el => {
      const id = el.dataset.ts; if (!V[id]) return;
      const own = el.dataset.text || (HAND[id] ? '가나다' : t);
      el.style.setProperty('--fs', el.dataset.text ? (22 * 3 / Math.max([...own].length, 3)).toFixed(2) + 'cqw' : fs);
      el.innerHTML = V[id](own);
      el.querySelectorAll('canvas').forEach(c => pxRO.observe(c));
    });
  }
  const tx = document.getElementById('tstx');
  if (tx) {
    tx.addEventListener('input', () => render(tx.value));
    const rs = document.getElementById('tsrs');
    if (rs) rs.addEventListener('click', () => { tx.value = '가나다'; render('가나다'); });
  }
  document.addEventListener('click', async e => {   // 스타일 이름 · 만드는 법 복사(AI에게 말할 때)
    const b = e.target.closest('[data-tscopy]'); if (!b) return;
    const old = b.textContent;
    try { await navigator.clipboard.writeText(b.dataset.tscopy); b.textContent = '복사했습니다'; }
    catch (err) { b.textContent = '복사 안 됨 — 카드 글을 직접 복사하세요'; }
    setTimeout(() => { b.textContent = old; }, 1800);
  });
  render(tx ? tx.value : '가나다');
  if (document.fonts) document.fonts.ready.then(() => render(tx ? tx.value : '가나다'));
})();
