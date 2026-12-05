/* scripts/wow.py 가 wow/wow.html 에서 뽑아 만든 공용 움직임 엔진. 고치지 말 것 */

(() => {
  const stage = document.getElementById('stage'), slides = [...document.querySelectorAll('.slide')];
  let cur = 0;
  const fit = () => { const k = Math.min(innerWidth / 1600, (innerHeight - 56) / 900); window.__k = k; stage.style.transform = 'translate(-50%,-50%) scale(' + k + ')'; };
  addEventListener('resize', fit); fit();

  // 100칸
  const ug = document.getElementById('unitGrid');
  if (ug) for (let i = 0; i < 100; i++) { const c = document.createElement('i'); if (i < 41) { c.className = 'on'; c.style.setProperty('--i', i); } ug.appendChild(c); }

  // 자바스크립트로 움직이는 데모: run(엘리먼트, 끝 화면만?)
  const ease = t => 1 - Math.pow(1 - t, 3);
  const DEMOS = {
    count(el, end) {
      const v = el.querySelector('.cv'), bar = el.querySelector('.track i'), T = 2000, goal = 10000, tok = el._t = (el._t || 0) + 1;
      const set = p => { v.textContent = Math.round(goal * p).toLocaleString('ko-KR'); bar.style.width = p * 100 + '%'; el.classList.toggle('done', p >= 1); };
      if (end) return set(1);
      set(0); const t0 = performance.now() + 400;
      const step = now => { if (tok !== el._t) return; const p = Math.max(0, Math.min(1, (now - t0) / T)); set(ease(p)); if (p < 1) requestAnimationFrame(step); };
      requestAnimationFrame(step);
    },
    race(el, end) {
      const D = [['신도시선', '#C4471A', [6, 8, 11, 14, 16]], ['구도심선', '#5C636C', [15, 14, 13, 12, 11]], ['역전선', '#7E858D', [12, 12, 11.5, 11, 10]], ['산단선', '#E38A5B', [5, 7, 9.5, 12, 13.5]], ['외곽선', '#A7ACB2', [8, 8.5, 7, 6, 5]]];
      if (!el._rows) el._rows = D.map(([n, c]) => { const r = document.createElement('div'); r.className = 'row'; r.innerHTML = '<div class="bar" style="background:' + c + '">' + n + '</div><span class="v"></span>'; el.appendChild(r); return r; });
      const yr = el.querySelector('.yr'), tok = el._t = (el._t || 0) + 1;
      const show = y => {
        const vals = D.map(d => d[2][y]), order = vals.map((v, i) => i).sort((a, b) => vals[b] - vals[a]);
        order.forEach((i, rank) => { const r = el._rows[i]; r.style.transform = 'translateY(' + (rank * 118 + 90) + '%)'; const w = vals[i] / 16 * 100; r.querySelector('.bar').style.width = w + '%'; const s = r.querySelector('.v'); s.textContent = vals[i]; s.style.left = w + '%'; });
        yr.textContent = 2021 + y;
      };
      if (end) return show(4);
      show(0); let y = 0;
      const tick = () => { if (tok !== el._t || y >= 4) return; show(++y); setTimeout(tick, 900); };
      setTimeout(tick, 900);
    },
    morph(el, end) {
      const C = ['#7B4F9E', '#9572B3', '#AE93C6', '#C6B3D8', '#5E3D7C', '#DCD0E7'], L = ['학교 직접', '교육 사업', '시설', '인건비 외', '정책', '기타'];
      const S = [
        [0, 1, 2, 3, 4, 5].map(i => [6, 8 + i * 14, 88, 14, '#3A2B4A']),
        [[6, 8, 50, 52], [6, 60, 50, 32], [56, 8, 38, 30], [56, 38, 20, 30], [76, 38, 18, 30], [56, 68, 38, 24]].map((r, i) => [...r, C[i]]),
        // ②의 넓이 비율(35 · 22 · 15 · 8 · 7 · 12%)과 같은 길이로: '같은 돈이 모양만 바뀐다'
        [[6, 30, 31, 30], [37, 30, 19, 30], [56, 30, 13.6, 30], [69.6, 30, 7.1, 30], [76.7, 30, 6.4, 30], [83.1, 30, 10.9, 30]].map((r, i) => [...r, i ? '#C6B3D8' : '#E2571A'])
      ], P = ['35%'];
      const caps = ['① 총액 한 덩어리', '② 분야로 나눔', '③ 한 줄로 비교 · 학교 직접이 가장 크다'];
      if (!el._tiles) el._tiles = L.map(t => { const d = document.createElement('div'); d.className = 'tile'; d.innerHTML = '<span>' + t + '</span>'; el.appendChild(d); return d; });
      const cap = el.querySelector('.cap'), tot = el.querySelector('.tot'), n3 = el.querySelector('.n3'), tok = el._t = (el._t || 0) + 1;
      const set = s => {
        S[s].forEach(([x, y, w, h, c], i) => { const d = el._tiles[i]; Object.assign(d.style, { left: x + '%', top: y + '%', width: w + '%', height: h + '%', background: c }); const sp = d.querySelector('span'); sp.textContent = s === 2 && P[i] ? L[i] + ' ' + P[i] : L[i]; sp.style.opacity = s === 0 || (s === 2 && i > 1) ? 0 : 1; d.style.color = s === 2 && i ? '#3A2B4A' : '#fff'; });
        cap.textContent = caps[s]; tot.style.opacity = s === 0 ? 1 : 0; if (n3) n3.style.opacity = s === 2 ? 1 : 0;
      };
      if (end) return set(2);
      set(0); let s = 0;
      const tick = () => { if (tok !== el._t || s >= 2) return; set(++s); setTimeout(tick, 1700); };
      setTimeout(tick, 1400);
    },
    money(el, end) { el._e = el._e || Money(el); end ? el._e.final() : el._e.run(); },
    regroup(el, end) {
      const G = [['#0E6E78', 18, 20], ['#E0962A', 12, 50], ['#5E6E8E', 10, 80]];   // 무리끼리 색상 자체가 달라야 흩어진 순간에도 갈린다
      if (!el._dots) { el._dots = []; let k = 0; const mix = [];
        G.forEach(([c, n], g) => { for (let j = 0; j < n; j++) mix.push([g, j]); });
        for (let i = mix.length - 1; i > 0; i--) { const j = (i * 7919 + 13) % (i + 1); [mix[i], mix[j]] = [mix[j], mix[i]]; }
        mix.forEach(([g, j], i) => { const d = document.createElement('i'); d.className = 'dot'; el.appendChild(d); el._dots.push({ d, g, j, i }); }); }
      const tok = el._t = (el._t || 0) + 1;
      const set = ph => {
        el.classList.toggle('grouped', ph === 2);
        el._dots.forEach(({ d, g, j, i }) => {
          if (ph < 2) { d.style.left = (13 + (i % 8) * 10.6) + '%'; d.style.top = (24 + Math.floor(i / 8) * 12.5) + '%'; }
          else { d.style.left = (G[g][2] - 8 + (j % 3) * 8) + '%'; d.style.top = (24 + Math.floor(j / 3) * 9.4) + '%'; }
          d.style.background = ph === 0 ? '#C9CED4' : G[g][0];
        });
      };
      if (end || RM) return set(2);
      set(0); let ph = 0;
      const tick = () => { if (tok !== el._t || ph >= 2) return; set(++ph); setTimeout(tick, 1500); };
      setTimeout(tick, 700);
    },
    flap(el, end) {
      const CH = '0123456789일종번';
      const rows = [...el.querySelectorAll('.cells')], tok = el._t = (el._t || 0) + 1;
      rows.forEach(r => { if (!r._c) { r._c = [...r.dataset.from].map(ch => { const c = document.createElement('span'); c.className = 'c'; r.appendChild(c); return c; }); } });
      const put = (c, ch) => { c.textContent = ch === ' ' ? '' : ch; };
      if (end || RM) return rows.forEach(r => r._c.forEach((c, i) => { put(c, r.dataset.to[i]); c.classList.toggle('end', r.dataset.to[i] !== r.dataset.from[i]); }));
      rows.forEach(r => r._c.forEach((c, i) => { put(c, r.dataset.from[i]); c.classList.remove('end', 'f'); }));
      rows.forEach((r, ri) => r._c.forEach((c, i) => {
        const a = r.dataset.from[i], b = r.dataset.to[i]; if (a === b) return;
        let n = 9 + ri * 4 + i * 2;
        const step = () => { if (tok !== el._t) return; c.classList.remove('f'); void c.offsetWidth; c.classList.add('f');
          if (--n <= 0) { put(c, b); c.classList.add('end'); return; } put(c, CH[(n * 7 + i) % 10]); setTimeout(step, 75); };
        setTimeout(step, 900 + ri * 260);
      }));
    },
    ba(el) { /* 자동 훑기는 CSS. 끌면 직접 비교 */ },
    fw(el, end) { el._e = el._e || Fireworks(el); end ? el._e.final() : el._e.run(); },
    asm(el, end) { el._e = el._e || Assembly(el); end ? el._e.final() : el._e.run(); },
    train(el, end) { el._e = el._e || Train(el); end ? el._e.final() : el._e.run(); },
    thud(el, end) { el._e = el._e || Thud(el); end ? el._e.final() : el._e.run(); },
    thru(el, end) { el._e = el._e || Thru(el); end ? el._e.final() : el._e.run(); }
  };


  // ── 불꽃: 캔버스 입자(로켓 → 터짐 → 불티가 흘러내려 아래에서 글자로 모임) ──
  const RM = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.fonts && document.fonts.load('900 40px "Gothic A1"');
  // [발사 시각(초), x, 터질 높이(y), 종류, 크기, 글자 만들기]
  const SHOW = [[0, .3, .3, 'peony', 1], [.2, .7, .27, 'blue', 1], [.5, .5, .17, 'big', 1],
    [.95, .14, .38, 'willow', 1], [1.05, .86, .36, 'willow', 1], [1.25, .36, .22, 'peony', .95], [1.35, .64, .23, 'peony', .95],
    [1.5, .22, .3, 'blue', .85], [1.6, .78, .29, 'peony', .85], [2.3, .5, .24, 'big', 1.15],
    [3.3, .17, .2, 'blue', .8], [3.6, .83, .19, 'peony', .8], [4.4, .32, .15, 'willow', .8], [4.7, .68, .16, 'blue', .8]];
  function Fireworks(root) {
    const fx = root.querySelector('canvas.fx'), sm = root.querySelector('canvas.sm'), gc = root.querySelector('canvas.gl');
    const g = fx.getContext('2d'), s = sm.getContext('2d'), gx = gc.getContext('2d'), TEXT = root.dataset.text || '목표 달성!';
    let W = 0, H = 0, u = 1, qf = 1, slow = 0, parts = [], rockets = [], puffs = [], flashes = [], tps = [], syl = {}, raf = 0, T = 0, last = 0, ev = [], textAt = 0, running = false;
    const rnd = (a, b) => a + Math.random() * (b - a);
    const col = { gold: () => [rnd(36, 44), rnd(35, 55), rnd(72, 82)], white: () => [rnd(30, 220), rnd(5, 15), rnd(90, 97)],
      blue: () => [rnd(200, 215), rnd(70, 88), rnd(70, 80)], pale: () => [rnd(38, 44), rnd(20, 35), rnd(84, 92)],
      rose: () => [rnd(346, 362) % 360, rnd(78, 92), rnd(64, 72)], amber: () => [rnd(30, 40), rnd(85, 96), rnd(62, 70)] };
    const size = () => {
      W = root.offsetWidth; H = root.offsetHeight; u = W / 1600;
      const R = Math.min(2, Math.max(1, (devicePixelRatio || 1) * (window.__k || 1)));
      [fx, sm].forEach(c => { c.width = Math.round(W * R); c.height = Math.round(H * R); });
      gc.width = Math.round(W * R / 3); gc.height = Math.round(H * R / 3);
      g.setTransform(R, 0, 0, R, 0, 0); s.setTransform(R, 0, 0, R, 0, 0); g.lineCap = 'round';
    };
    const burst = (x, y, type, k) => {
      const dens = (.3 + .7 * Math.min(1, u * 1.2)) * qf;
      const n = Math.round({ big: 720, peony: 460, blue: 400, willow: 380 }[type] * dens);
      const base = { big: 13.5, peony: 10.5, blue: 9.8, willow: 8 }[type] * u * k;
      for (let i = 0; i < n; i++) {
        const a = Math.random() * 6.2832, sp = base * (.18 + .82 * Math.sqrt(Math.random()));
        const r = Math.random(), kind = type === 'blue' ? (r < .7 ? 'blue' : 'white') : type === 'willow' ? (r < .7 ? 'amber' : 'gold')
          : type === 'peony' ? (r < .62 ? 'rose' : r < .85 ? 'amber' : 'white') : (r < .55 ? 'white' : r < .8 ? 'pale' : 'gold');
        parts.push({ x, y, px: x, py: y, vx: Math.cos(a) * sp, vy: Math.sin(a) * sp, life: 1, decay: rnd(.006, .0105) * (type === 'willow' ? .55 : 1),
          drag: type === 'willow' ? .958 : .972, gr: (type === 'willow' ? .05 : .032) * u, c: col[kind](), w: rnd(1.3, 2.7) * Math.max(.45, u), gl: Math.random() < .45 });
      }
      flashes.push({ x, y, r: 80 * u * k, a: 1 });
      for (let i = 0; i < 5; i++) puffs.push({ x: x + rnd(-160, 160) * u * k, y: y + rnd(-80, 180) * u * k, r: rnd(70, 130) * u, gr: rnd(.3, .6) * u, a: rnd(.02, .04) });
    };
    const launch = (x, ty, type, k, text) => {
      const gR = .22 * u; rockets.push({ x, y: H, vx: rnd(-.25, .25) * u, vy: -Math.sqrt(2 * gR * (H - ty)), gR, type, k, text });
    };
    const frame = now => {
      const dt = Math.min(50, now - last) || 16.7, f = dt / 16.667; last = now; T += dt / 1000;
      if (dt > 30) { if (++slow > 15 && qf > .45) { qf *= .8; slow = 0; } } else slow = Math.max(0, slow - 1);
      while (ev.length && ev[0][0] <= T) { const e = ev.shift(); launch(e[1] * W, e[2] * H, e[3], e[4], e[5]); }
      // 연기: 매 장 새로 그림
      s.clearRect(0, 0, W, H);
      puffs = puffs.filter(p => (p.a -= .00035 * f) > 0);
      for (const p of puffs) {
        p.r += p.gr * f; p.y -= .08 * u * f;
        const gr = s.createRadialGradient(p.x, p.y, 0, p.x, p.y, p.r);
        gr.addColorStop(0, 'rgba(190,196,210,' + p.a + ')'); gr.addColorStop(1, 'rgba(190,196,210,0)');
        s.fillStyle = gr; s.fillRect(p.x - p.r, p.y - p.r, p.r * 2, p.r * 2);
      }
      // 불티: 앞 장을 조금씩 지워 꼬리를 남김
      g.globalCompositeOperation = 'destination-out'; g.fillStyle = 'rgba(0,0,0,' + Math.min(1, .11 * f) + ')'; g.fillRect(0, 0, W, H);
      g.globalCompositeOperation = 'lighter';
      rockets = rockets.filter(r => {
        const px = r.x, py = r.y; r.vy += r.gR * f; r.x += r.vx * f; r.y += r.vy * f;
        g.strokeStyle = 'rgba(245,240,228,.85)'; g.lineWidth = 2.2 * Math.max(.5, u); g.beginPath(); g.moveTo(px, py); g.lineTo(r.x, r.y); g.stroke();
        if (Math.random() < .7) parts.push({ x: r.x, y: r.y, px: r.x, py: r.y, vx: rnd(-.5, .5) * u, vy: rnd(.4, 1.6) * u, life: .55, decay: .03, drag: .95, gr: .02 * u, c: col.gold(), w: 1.1 * Math.max(.5, u), gl: false });
        if (r.vy > -1.2 * u) { burst(r.x, r.y, r.type, r.k); return false; }
        return true;
      });
      flashes = flashes.filter(fl => (fl.a -= .07 * f) > 0);
      for (const fl of flashes) {
        const gr = g.createRadialGradient(fl.x, fl.y, 0, fl.x, fl.y, fl.r);
        gr.addColorStop(0, 'rgba(250,248,242,' + .18 * fl.a + ')'); gr.addColorStop(1, 'rgba(250,248,242,0)');
        g.fillStyle = gr; g.fillRect(fl.x - fl.r, fl.y - fl.r, fl.r * 2, fl.r * 2);
      }
      parts = parts.filter(p => (p.life -= p.decay * f) > 0);
      for (const p of parts) {
        p.px = p.x; p.py = p.y; const dr = Math.pow(p.drag, f); p.vx *= dr; p.vy = p.vy * dr + p.gr * f; p.x += p.vx * f; p.y += p.vy * f;
        const L = p.life;
        g.strokeStyle = 'hsla(' + p.c[0] + ',' + p.c[1] + '%,' + (p.c[2] - (1 - L) * 12) + '%,' + Math.min(1, L * 1.6) + ')';
        g.lineWidth = p.w * (.35 + .65 * L); g.beginPath(); g.moveTo(p.px, p.py); g.lineTo(p.x, p.y); g.stroke();
        if (p.gl && L < .45 && Math.random() < .25) { const r = (1 + Math.random() * 1.6) * Math.max(.5, u); g.fillStyle = 'rgba(255,248,225,' + (.5 + Math.random() * .5) + ')'; g.fillRect(p.x - r / 2, p.y - r / 2, r, r); }
      }
      // 자모 불티: 조각 모양을 따라가며 떨어지고, 닿으면 반짝, 음절이 다 모이면 크게 반짝
      gx.clearRect(0, 0, gc.width, gc.height); gx.drawImage(fx, 0, 0, gc.width, gc.height);
      if (running) raf = requestAnimationFrame(frame);
    };
    const reset = () => { cancelAnimationFrame(raf); running = false; size(); g.clearRect(0, 0, W, H); s.clearRect(0, 0, W, H); gx.clearRect(0, 0, gc.width, gc.height); parts = []; rockets = []; puffs = []; flashes = []; T = 0; };
    return {
      run() { if (RM) return this.final(); reset(); ev = SHOW.map(e => e.slice()); running = true; last = performance.now(); raf = requestAnimationFrame(frame); },
      stop() { running = false; cancelAnimationFrame(raf); },
      // 인쇄·움직임 줄이기: 2.4초 시점까지 한꺼번에 계산해 터진 장면 한 장을 남김
      final() { reset(); ev = SHOW.map(e => e.slice()); let t = performance.now(); last = t; for (let i = 0; i < 145; i++) frame(t += 16.7); }
    };
  }

  // ── 낱획 나누기(공용): 글자 그림(M)을 가로획·세로획·고리 조각으로 ──
  const segment = (M, cw, ch, fs) => {
    const N = cw * ch;
    const nb4 = j => { const jx = j % cw; return [jx > 0 ? j - 1 : -1, jx < cw - 1 ? j + 1 : -1, j >= cw ? j - cw : -1, j + cw < N ? j + cw : -1]; };
    // 1) 점마다 가로로 이어진 길이·세로로 이어진 길이 → 가로획(1)·세로획(2)·꺾임·사선(3)
    const hr = new Uint16Array(N), vr = new Uint16Array(N);
    for (let y = 0; y < ch; y++) { let s0 = -1; for (let k = 0; k <= cw; k++) { const on = k < cw && M[y * cw + k]; if (on && s0 < 0) s0 = k; else if (!on && s0 >= 0) { for (let j = s0; j < k; j++) hr[y * cw + j] = k - s0; s0 = -1; } } }
    for (let k = 0; k < cw; k++) { let s0 = -1; for (let y = 0; y <= ch; y++) { const on = y < ch && M[y * cw + k]; if (on && s0 < 0) s0 = y; else if (!on && s0 >= 0) { for (let j = s0; j < y; j++) vr[j * cw + k] = y - s0; s0 = -1; } } }
    const cls = new Uint8Array(N);
    for (let i = 0; i < N; i++) if (M[i]) cls[i] = hr[i] > vr[i] * 1.25 ? 1 : vr[i] > hr[i] * 1.25 ? 2 : 3;
    const id = new Int32Array(N).fill(-1), comps = [];
    for (let i = 0; i < N; i++) if (M[i] && id[i] < 0) {
      const k = comps.length, q = [i], px = []; id[i] = k;
      while (q.length) { const j = q.pop(); px.push(j); for (const n of nb4(j)) if (n >= 0 && M[n] && id[n] < 0 && cls[n] === cls[i]) { id[n] = k; q.push(n); } }
      comps.push(px);
    }
    const merge = (from, to) => { if (from === to || !comps[from] || !comps[to]) return; comps[from].forEach(j => id[j] = to); comps[to] = comps[to].concat(comps[from]); comps[from] = null; };
    // 2) 너무 작은 조각(획이 만나는 모서리 등)은 가장 많이 맞닿은 획에 붙임
    const minP = fs * fs * .006;
    for (let pass = 0; pass < 3; pass++) comps.forEach((px, ci) => {
      if (!px || px.length >= minP) return; const cnt = {};
      px.forEach(j => nb4(j).forEach(n => { if (n >= 0 && M[n] && id[n] !== ci) cnt[id[n]] = (cnt[id[n]] || 0) + 1; }));
      let best = -1, bn = 0; for (const k in cnt) if (cnt[k] > bn) { bn = cnt[k]; best = +k; }
      if (best >= 0) merge(ci, best);
    });
    // 3) 고리(ㅇ, ㅎ의 동그라미): 구멍이 있고 곧은 줄이 짧은 잉크 덩어리는 획 하나로
    const ink = new Int32Array(N).fill(-1);
    for (let i = 0; i < N; i++) if (M[i] && ink[i] < 0) {
      const q = [i], px = []; ink[i] = i; let x0 = cw, y0 = ch, x1 = 0, y1 = 0, mh = 0, mv = 0;
      while (q.length) { const j = q.pop(); px.push(j); const jx = j % cw, jy = (j / cw) | 0; if (jx < x0) x0 = jx; if (jx > x1) x1 = jx; if (jy < y0) y0 = jy; if (jy > y1) y1 = jy; if (hr[j] > mh) mh = hr[j]; if (vr[j] > mv) mv = vr[j];
        for (const n of nb4(j)) if (n >= 0 && M[n] && ink[n] < 0) { ink[n] = i; q.push(n); } }
      const bw = x1 - x0 + 1, bh = y1 - y0 + 1;
      if (mh / bw > .78 || mv / bh > .78 || bw < fs * .2) continue;
      const seen = new Uint8Array(bw * bh), qq = [];
      for (let yy = 0; yy < bh; yy++) for (let xx = 0; xx < bw; xx++) if (xx === 0 || yy === 0 || xx === bw - 1 || yy === bh - 1) { const g0 = (y0 + yy) * cw + x0 + xx; if (ink[g0] !== i) { seen[yy * bw + xx] = 1; qq.push(yy * bw + xx); } }
      while (qq.length) { const l = qq.pop(), lx = l % bw, ly = (l / bw) | 0; for (const [ax, ay] of [[lx - 1, ly], [lx + 1, ly], [lx, ly - 1], [lx, ly + 1]]) { if (ax < 0 || ay < 0 || ax >= bw || ay >= bh) continue; const li = ay * bw + ax; if (!seen[li] && ink[(y0 + ay) * cw + x0 + ax] !== i) { seen[li] = 1; qq.push(li); } } }
      let hole = 0; for (let l = 0; l < bw * bh; l++) if (!seen[l] && ink[(y0 + ((l / bw) | 0)) * cw + x0 + l % bw] !== i) hole++;
      if (hole > fs * fs * .002) { const ids = [...new Set(px.map(j => id[j]))]; ids.slice(1).forEach(k => merge(k, ids[0])); }
    }
    return comps.filter(Boolean);
  };

  // ── 타이포 조립(타이포그래피 어셈블리): 글자를 획 조각으로 나눠, 자기 칸 안에서 탁탁 돌고 자리를 바꾸다 한순간 맞춘다 ──
  function Assembly(root) {
    const cv = root.querySelector('canvas'), g = cv.getContext('2d');
    // 맞춰진 글자가 '아!' 하게: 아주 굵고(Gothic A1 900) 크게. 2027은 주황, 아래 줄은 상아색
    const LINES = [{ t: '2027', k: 1.3, ls: .06, c: [226, 87, 26] }, { t: '새로운 시작', k: .86, ls: .08, c: [242, 239, 232] }], AF = '900 {f}px "Gothic A1"', ROT = [0, 90, -90, 180, 45, -45, 135, -135].map(d => d * Math.PI / 180);
    const rnd = (a, b) => a + Math.random() * (b - a);
    let W = 0, H = 0, fs = 0, ps = [], raf = 0, t0 = 0, end = 0, running = false, txt = [];
    const build = () => {
      W = root.offsetWidth; H = root.offsetHeight;
      const R = Math.min(2, Math.max(1, (devicePixelRatio || 1) * (window.__k || 1)));
      cv.width = Math.round(W * R); cv.height = Math.round(H * R); g.setTransform(R, 0, 0, R, 0, 0);
      fs = Math.round(W * (W < 800 ? .15 : .13));
      const cw = Math.ceil(W), ch = Math.ceil(H), c = document.createElement('canvas'), x = c.getContext('2d', { willReadFrequently: true });
      c.width = cw; c.height = ch; x.fillStyle = '#fff'; x.textBaseline = 'alphabetic';
      const lh = fs * 1.35, top = H / 2 - lh * LINES.length / 2, mid = top + lh * 1.12;
      txt = [];
      LINES.forEach((ln, li) => {
        const f = Math.round(fs * ln.k); x.font = AF.replace('{f}', f);
        const chars = [...ln.t], ws = chars.map(t => x.measureText(t).width), sp = f * ln.ls, fm = x.measureText('국');
        const base = top + lh * li + lh / 2 + ((fm.fontBoundingBoxAscent || f * .88) - (fm.fontBoundingBoxDescent || f * .22)) / 2;
        let cx = (W - ws.reduce((a, b) => a + b, 0) - sp * (chars.length - 1)) / 2;
        chars.forEach((t, i) => { x.fillText(t, cx, base); txt.push({ t, x: cx, y: base, font: x.font, fill: 'rgb(' + ln.c + ')' }); cx += ws[i] + sp; });
      });
      const d = x.getImageData(0, 0, cw, ch).data, M = new Uint8Array(cw * ch);
      for (let i = 0; i < M.length; i++) M[i] = d[i * 4 + 3] >= 128 ? 1 : 0;
      // 긴 획은 반으로 나눠 조각을 잘게(영상처럼 '무슨 글자지?')
      const comps = []; segment(M, cw, ch, fs).forEach(px => {
        let x0 = cw, y0 = ch, x1 = 0, y1 = 0; px.forEach(j => { const jx = j % cw, jy = (j / cw) | 0; if (jx < x0) x0 = jx; if (jx > x1) x1 = jx; if (jy < y0) y0 = jy; if (jy > y1) y1 = jy; });
        const w = x1 - x0 + 1, h = y1 - y0 + 1;
        if (w > h * 1.8 && w > fs * .5) { const m = (x0 + x1) / 2; comps.push(px.filter(j => j % cw < m), px.filter(j => j % cw >= m)); }
        else if (h > w * 1.8 && h > fs * .5) { const m = (y0 + y1) / 2; comps.push(px.filter(j => ((j / cw) | 0) < m), px.filter(j => ((j / cw) | 0) >= m)); }
        else comps.push(px);
      });
      ps = comps.filter(px => px.length > 3).map(px => {
        let x0 = cw, y0 = ch, x1 = 0, y1 = 0; px.forEach(j => { const jx = j % cw, jy = (j / cw) | 0; if (jx < x0) x0 = jx; if (jx > x1) x1 = jx; if (jy < y0) y0 = jy; if (jy > y1) y1 = jy; });
        const w = x1 - x0 + 3, h = y1 - y0 + 3, sp = document.createElement('canvas'); sp.width = w; sp.height = h;
        const sx = sp.getContext('2d'), im = sx.createImageData(w, h);
        const col = LINES[(y0 + y1) / 2 < mid ? 0 : 1].c;
        px.forEach(j => { const k = ((((j / cw) | 0) - y0 + 1) * w + (j % cw) - x0 + 1) * 4; im.data[k] = col[0]; im.data[k + 1] = col[1]; im.data[k + 2] = col[2]; im.data[k + 3] = 255; });
        sx.putImageData(im, 0, 0);
        return { sp, w, h, hx: (x0 + x1) / 2, hy: (y0 + y1) / 2, nx: 0, dx: 0, dy: 0, r: 0, set: rnd(2, 2.7) };
      });
      end = Math.max(...ps.map(p => p.set)) + .2;
    };
    const draw = t => {
      g.clearRect(0, 0, W, H);
      // 다 맞춰진 뒤에는 조각(1배 해상도 · 이음매가 가는 금처럼 보임) 대신 온전한 글자를 그린다
      if (t >= end - .2) { g.textBaseline = 'alphabetic'; for (const c of txt) { g.font = c.font; g.fillStyle = c.fill; g.fillText(c.t, c.x, c.y); } return; }
      for (const p of ps) {
        if (t < p.set) {
          if (t >= p.nx) { p.nx = t + rnd(.14, .3); p.dx = rnd(-1, 1) * fs * .3; p.dy = rnd(-1, 1) * fs * .24; p.r = ROT[(Math.random() * ROT.length) | 0]; }
          g.save(); g.translate(p.hx + p.dx, p.hy + p.dy); g.rotate(p.r); g.drawImage(p.sp, -p.w / 2, -p.h / 2); g.restore();
        } else g.drawImage(p.sp, p.hx - p.w / 2, p.hy - p.h / 2);
      }
    };
    const frame = now => { const t = (now - t0) / 1000; draw(t); if (running && t < end) raf = requestAnimationFrame(frame); else running = false; };
    const ready = cb => (document.fonts ? document.fonts.load(AF.replace('{f}', 40)).then(cb, cb) : cb());
    return {
      run() { this.stop(); ready(() => { build(); if (RM) return draw(99); ps.forEach(p => p.nx = 0); running = true; t0 = performance.now(); raf = requestAnimationFrame(frame); }); },
      stop() { running = false; cancelAnimationFrame(raf); },
      final() { this.stop(); ready(() => { build(); draw(99); }); }
    };
  }


  // ── 캔버스 장면 공용: 크기 맞추기 · 재생 고리 · 글꼴 기다리기 ──
  const fitCanvas = (root, cv, g) => { const W = root.offsetWidth, H = root.offsetHeight, R = Math.min(2, Math.max(1, (devicePixelRatio || 1) * (window.__k || 1))); cv.width = Math.round(W * R); cv.height = Math.round(H * R); g.setTransform(R, 0, 0, R, 0, 0); return [W, H]; };
  const Loop = (build, draw, dur, fonts) => {
    let raf = 0, t0 = 0, running = false;
    const ready = cb => (document.fonts ? Promise.all(fonts.map(f => document.fonts.load(f))).then(cb, cb) : cb());
    const frame = now => { const t = (now - t0) / 1000; draw(t); if (running && t < dur) raf = requestAnimationFrame(frame); else running = false; };
    return {
      run() { this.stop(); ready(() => { build(); if (RM) return draw(99); running = true; t0 = performance.now(); raf = requestAnimationFrame(frame); }); },
      stop() { running = false; cancelAnimationFrame(raf); },
      final() { this.stop(); ready(() => { build(); draw(99); }); }
    };
  };
  // ── 흐름 띠(25): 금빛 알갱이 = 돈. 갈래마다 금액에 비례한 수만큼 흘러가고, 도착한 만큼 칸이 차오르며 금액이 센다 ──
  // 좌표는 360 × 324(1/.9) 설계 단위. 띠 두께 = 금액 × 2.2, 도착 칸 사이는 26씩 벌려 띠가 S자로 휜다.
  // 이름표 · 금액은 도착 칸 오른쪽 빈자리에(띠 위에 두면 알갱이가 지나가며 가린다).
  function Money(root) {
    const cv = root.querySelector('canvas'), g = cv.getContext('2d');
    const D = [['학교 운영', 40], ['교육 사업', 25], ['시설', 20], ['행정', 15]], K = 2.2, SX = 44, DX = 252, MX = 148, END = 7.2;
    const FT = '"Gothic A1"', FB = '"IBM Plex Sans KR"';
    let W, H, u, bands, parts, dot;
    const bz = (p, a, b) => { const q = 1 - p; return q * q * q * a + 3 * q * q * p * a + 3 * q * p * p * b + p * p * p * b; };   // 두 끝 높이 a → b, 손잡이는 각 끝과 같은 높이
    const bx = p => { const q = 1 - p; return q * q * q * SX + 3 * q * q * p * MX + 3 * q * p * p * MX + p * p * p * DX; };
    const ease = x => x < 0 ? 0 : x > 1 ? 1 : x * x * (3 - 2 * x);
    const build = () => {
      [W, H] = fitCanvas(root, cv, g); u = Math.min(W / 360, H / 324);
      bands = []; let ys = 46, yd = 18;
      D.forEach(([name, v], i) => { const h = v * K; bands.push({ name, v, a: ys, b: ys + h, c: yd, d: yd + h }); ys += h; yd += h + 26; });
      // 알갱이: 0.7 ~ 5.3초에 금액 비례로 출발(같은 씨앗 → 늘 같은 흐름)
      let sd = 7; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
      parts = []; const N = 170;
      for (let k = 0; k < N; k++) { let r = rnd() * 100, i = 0; while (r > D[i][1]) { r -= D[i][1]; i++; }
        parts.push({ i, t0: .7 + 4.6 * k / N + rnd() * .05, dur: 1.35 + rnd() * .45, v: .14 + rnd() * .72, s: .8 + rnd() * .5 }); }
      bands.forEach((b, i) => { b.n = parts.filter(p => p.i === i).length; });
      parts.forEach(p => { p.end = p.t0 + p.dur; });
      // 빛 알갱이 한 장(미리 그려 둠)
      const R = Math.round(6 * u * (cv.width / W)); dot = document.createElement('canvas'); dot.width = dot.height = R * 2;
      const dg = dot.getContext('2d'), rg = dg.createRadialGradient(R, R, 0, R, R, R);
      rg.addColorStop(0, 'rgba(255,248,215,1)'); rg.addColorStop(.32, 'rgba(255,208,110,.95)'); rg.addColorStop(.55, 'rgba(255,175,60,.35)'); rg.addColorStop(1, 'rgba(255,160,50,0)');
      dg.fillStyle = rg; dg.fillRect(0, 0, R * 2, R * 2);
    };
    const path = (b, x1) => {   // 띠 하나(오른쪽 끝을 x1까지만)
      const n = 40; g.beginPath();
      for (let k = 0; k <= n; k++) { const p = k / n, x = bx(p); if (x > x1) break; const y = bz(p, b.a, b.c); k ? g.lineTo(x * u, y * u) : g.moveTo(x * u, y * u); }
      for (let k = n; k >= 0; k--) { const p = k / n, x = bx(p); if (x > x1) continue; g.lineTo(x * u, bz(p, b.b, b.d) * u); }
      g.closePath();
    };
    const at = (b, p, v) => [bx(p) * u, (bz(p, b.a, b.c) + v * (bz(p, b.b, b.d) - bz(p, b.a, b.c))) * u];
    const draw = t => {
      g.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0); g.clearRect(0, 0, W, H);
      const bg = g.createRadialGradient(40 * u, 150 * u, 0, 40 * u, 150 * u, 320 * u); bg.addColorStop(0, '#13303A'); bg.addColorStop(1, '#0B1419');
      g.fillStyle = bg; g.fillRect(0, 0, W, H);
      const hl = 0, al = () => 1;
      // 띠
      bands.forEach((b, i) => {
        const r = ease((t - .15 - i * .22) / .9); if (r <= 0) return;
        const gr = g.createLinearGradient(SX * u, 0, DX * u, 0);
        gr.addColorStop(0, 'rgba(31,163,176,' + (.62 * al(i)) + ')'); gr.addColorStop(1, 'rgba(70,205,214,' + ((i === 0 ? .42 + .18 * hl : .32) * al(i)) + ')');
        g.fillStyle = gr; path(b, SX + (DX - SX) * r); g.fill();
      });
      // 출발 막대 · 제목
      g.shadowColor = 'rgba(70,205,214,.7)'; g.shadowBlur = 14 * u; g.fillStyle = '#2BB5C1'; g.fillRect(28 * u, 46 * u, 16 * u, 220 * u); g.shadowBlur = 0;
      g.fillStyle = '#fff'; g.font = '800 ' + 15 * u + 'px ' + FT; g.textBaseline = 'alphabetic'; g.fillText('총 100억', 28 * u, 34 * u);
      // 알갱이(겹치면 더 밝게)
      g.globalCompositeOperation = 'lighter'; const S = 5.2 * u;
      const live = t < END + 1;
      for (const p of parts) {
        if (!live || t < p.t0 || t > p.end) continue;
        const q = (t - p.t0) / p.dur, b = bands[p.i], [x, y] = at(b, q, p.v), s = S * p.s;
        g.globalAlpha = al(p.i) * (q > .92 ? (1 - q) / .08 : 1); g.drawImage(dot, x - s, y - s, s * 2, s * 2);
        const [x2, y2] = at(b, Math.max(0, q - .035), p.v); g.globalAlpha *= .45; g.drawImage(dot, x2 - s * .7, y2 - s * .7, s * 1.4, s * 1.4);
      }
      if (!live || t >= END) {   // 멈춘 화면에도 흐름이 보이게: 띠마다 알갱이를 띄엄띄엄 남김
        bands.forEach((b, i) => { for (let k = 1; k <= 7; k++) { const [x, y] = at(b, k / 8, ((k * 37 + i * 11) % 10) / 10 * .7 + .15), s = S * .8; g.globalAlpha = .7 * al(i); g.drawImage(dot, x - s, y - s, s * 2, s * 2); } });
      }
      g.globalAlpha = 1; g.globalCompositeOperation = 'source-over';
      // 도착 칸: 들어온 만큼 아래부터 차오름 + 금액을 셈
      bands.forEach((b, i) => {
        const got = live && t < END ? parts.filter(p => p.i === i && p.end <= t).length / b.n : 1, h = (b.d - b.c);
        g.globalAlpha = Math.max(al(i), .55);
        g.fillStyle = 'rgba(255,255,255,.08)'; g.fillRect(DX * u, b.c * u, 16 * u, h * u);
        g.fillStyle = i === 0 ? '#FFC65C' : '#E8B04F'; g.fillRect(DX * u, (b.d - h * got) * u, 16 * u, h * got * u);
        const val = Math.round(b.v * got), mid = (b.c + b.d) / 2, X = (DX + 24) * u, big = i === 0;
        g.textAlign = 'left'; g.fillStyle = '#BFDDE1'; g.font = '600 ' + 11.5 * u + 'px ' + FB; g.fillText(b.name, X, (mid - (big ? 6 : 3)) * u);
        g.fillStyle = big ? '#FFD27A' : '#fff'; g.font = '900 ' + (big ? 24 : 16) * u + 'px ' + FT; g.fillText(val + '억', X, (mid + (big ? 17 : 13)) * u);
        g.textAlign = 'left'; g.globalAlpha = 1;
      });
      g.fillStyle = '#7FA2A8'; g.font = '500 ' + 10.5 * u + 'px ' + FB; g.fillText('빛 알갱이 = 돈', 28 * u, 300 * u);
    };
    return Loop(build, draw, END + .3, ['800 20px ' + FT, '900 20px ' + FT, '600 20px ' + FB, '500 20px ' + FB]);
  }
  // ── 입체 글자(공용): 아주 굵은 글자에 두께를 줘 덩어리처럼. 앞면은 위가 밝은 그러데이션, 옆면은 두 톤 ──
  const BHS = '"Black Han Sans"';
  const extrude = (text, f, front, side, depth) => {
    const font = '400 ' + f + 'px ' + BHS, mc = document.createElement('canvas').getContext('2d'); mc.font = font;
    const tm = mc.measureText(text), asc = Math.ceil(tm.actualBoundingBoxAscent || f * .8), desc = Math.ceil(tm.actualBoundingBoxDescent || f * .06);
    const D = Math.max(2, Math.round(f * depth)), ex = .62, ey = -.5, pad = 4;
    const cw = Math.ceil(tm.width) + pad * 2 + Math.ceil(D * ex), ch = asc + desc + pad * 2 + Math.ceil(D * -ey), ox = pad, oy = pad + Math.ceil(D * -ey) + asc;
    const tint = col => { const c = document.createElement('canvas'); c.width = cw; c.height = ch; const x = c.getContext('2d'); x.font = font; x.textBaseline = 'alphabetic'; x.fillStyle = col; x.fillText(text, ox, oy); return c; };
    const c = document.createElement('canvas'); c.width = cw; c.height = ch; const x = c.getContext('2d');
    const sA = tint(side[1]), sB = tint(side[0]);
    for (let i = D; i >= 1; i--) x.drawImage(i > D * .45 ? sA : sB, i * ex, i * ey);
    x.drawImage(tint('rgba(255,255,255,.5)'), 0, -1);
    const fc = tint('#000'), fx = fc.getContext('2d'); fx.globalCompositeOperation = 'source-in';
    const gr = fx.createLinearGradient(0, oy - asc, 0, oy + desc); gr.addColorStop(0, front[0]); gr.addColorStop(1, front[1]); fx.fillStyle = gr; fx.fillRect(0, 0, cw, ch);
    x.drawImage(fc, 0, 0);
    return { cv: c, w: cw, h: ch, ox, oy, adv: tm.width, asc, desc };
  };
  const IVORY = [['#FAF5EC', '#D8CDBC'], ['#8C7F6E', '#5A5045']];

  // ── 칙칙폭폭 지나가기: 음절 하나 = 객차 한 량. 바퀴 없는 입체 글자 열차가 오른쪽에서 들어와 덜컹이며 멈춤 ──
  function Train(root) {
    const cv = root.querySelector('canvas'), g = cv.getContext('2d'), TEXT = '새로운 출발';
    let W, H, f, u, railY, cars, len, endX, startX, bg, r, plate, chTop;
    const MOVE = 3.8, T0 = .25;
    const build = () => {
      [W, H] = fitCanvas(root, cv, g); u = W / 1600; f = Math.round(W * (W < 800 ? .15 : .118)); railY = H * .7;
      r = f * .088; plate = f * .085; chTop = railY - plate - f * .02;
      cars = []; let x = 0;
      [...TEXT].forEach(ch => { if (!ch.trim()) { x += f * .34; return; } const sp = extrude(ch, f, ...IVORY, .2); cars.push({ sp, x, w: sp.adv }); x += sp.adv + f * .17; });
      len = x - f * .17; endX = (W - len) / 2; startX = W + f * .8;
      // 배경: 해 질 녘 하늘 · 먼 지평선 · 레일과 침목(한 번만 그려 둠)
      bg = document.createElement('canvas'); bg.width = cv.width; bg.height = cv.height; const b = bg.getContext('2d'); b.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0);
      const hz = railY - f * .42, sky = b.createLinearGradient(0, 0, 0, hz);
      sky.addColorStop(0, '#0F1219'); sky.addColorStop(.62, '#231F24'); sky.addColorStop(.9, '#4A3830'); sky.addColorStop(1, '#6A4A36');
      b.fillStyle = sky; b.fillRect(0, 0, W, hz);
      b.fillStyle = '#16141A'; b.beginPath(); b.moveTo(0, hz);
      for (let k = 0; k <= 24; k++) { const xx = W * k / 24; b.lineTo(xx, hz - f * (.12 + .1 * Math.abs(Math.sin(k * 1.7)) + .06 * Math.sin(k * .6))); }
      b.lineTo(W, hz); b.closePath(); b.fill();
      const gd = b.createLinearGradient(0, hz, 0, H); gd.addColorStop(0, '#1D1A18'); gd.addColorStop(1, '#090808'); b.fillStyle = gd; b.fillRect(0, hz, W, H - hz);
      for (let xx = -f; xx < W + f; xx += f * .42) { b.fillStyle = '#2A2521'; b.fillRect(xx, railY + f * .03, f * .22, f * .05); }
      b.fillStyle = '#3B3631'; b.fillRect(0, railY - f * .015, W, f * .045);
      b.fillStyle = '#9A9085'; b.fillRect(0, railY - f * .015, W, Math.max(1, f * .008));
    };
    const pos = t => { const p = Math.max(0, Math.min(1, (t - T0) / MOVE)); return [endX + (startX - endX) * Math.pow(1 - p, 2.4), (p < 1 ? 2.4 * Math.pow(1 - p, 1.4) : 0)]; };
    const draw = t => {
      g.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0); g.drawImage(bg, 0, 0, W, H);
      const [X, sp] = pos(t), ds = t - T0 - MOVE, J = f * 1.05;
      // 그림자
      g.fillStyle = 'rgba(0,0,0,.45)'; g.beginPath(); g.ellipse(X + len / 2, railY + f * .05, len / 2 + f * .1, f * .06, 0, 0, 6.2832); g.fill();
      // 전조등 빛(맨 앞 칸 왼쪽)
      const hx = X - f * .04, hy = chTop - f * .12, cone = g.createLinearGradient(hx, 0, hx - f * 3, 0);
      cone.addColorStop(0, 'rgba(255,236,200,.28)'); cone.addColorStop(1, 'rgba(255,236,200,0)');
      g.fillStyle = cone; g.beginPath(); g.moveTo(hx, hy - f * .03); g.lineTo(hx - f * 3, hy - f * .5); g.lineTo(hx - f * 3, railY); g.lineTo(hx, hy + f * .05); g.closePath(); g.fill();
      cars.forEach((c, i) => {
        const slack = ds > 0 ? f * .07 * Math.exp(-ds * 3.5) * Math.sin(ds * 13 - i * .5) * (i / Math.max(1, cars.length - 1)) : 0;
        const cx = X + c.x + slack, b1x = cx + c.w * .2, b2x = cx + c.w * .8;
        const bump = bx => { const ph = ((bx % J) + J) % J; return Math.exp(-ph / (f * .05)); };
        const k1 = bump(b1x), k2 = bump(b2x), lift = -(k1 + k2) / 2 * f * .045 * sp, tilt = (k2 - k1) * .02 * sp;
        // 연결고리
        if (i < cars.length - 1) { const nx = X + cars[i + 1].x; g.fillStyle = '#2B2723'; g.fillRect(cx + c.w, chTop + plate * .35 + lift, nx - cx - c.w, plate * .3); }
        g.save(); g.translate(cx + c.w / 2, chTop + lift); g.rotate(tilt);
        // 속도가 빠를 때 뒤로 잔상
        if (sp > .2) for (let k = 3; k >= 1; k--) { g.globalAlpha = .1 * sp; g.drawImage(c.sp.cv, -c.w / 2 - c.sp.ox + k * f * .07 * sp, -c.sp.oy - c.sp.desc * .2); }
        g.globalAlpha = 1; g.drawImage(c.sp.cv, -c.w / 2 - c.sp.ox, -c.sp.oy - c.sp.desc * .2);
        // 차대
        g.fillStyle = '#26221F'; g.fillRect(-c.w / 2 - f * .03, 0, c.w + f * .06, plate);
        g.fillStyle = 'rgba(255,255,255,.2)'; g.fillRect(-c.w / 2 - f * .03, 0, c.w + f * .06, Math.max(1, plate * .16));
        g.restore();
        if (i === 0) { g.fillStyle = '#FFF4DC'; g.beginPath(); g.arc(hx, hy + lift, f * .035, 0, 6.2832); g.fill(); }
      });
    };
    return Loop(build, draw, T0 + MOVE + 1.6, ['400 40px ' + BHS]);
  }

  // ── 쿵! 내려앉기: 그림자가 먼저 커지고 → 무거운 입체 글자가 떨어져 쿵 → 흔들림·바닥 균열·먼지 → 결론만 남음 ──
  function Thud(root) {
    const cv = root.querySelector('canvas'), g = cv.getContext('2d');
    let W, H, f, u, gy, words, total, x0, bg, cracks, dust, chips, lastT, spawned, puff, beam;
    const TL = 1.05, FALL = .5;
    const rnd = (a, b) => a + Math.random() * (b - a);
    const build = () => {
      [W, H] = fitCanvas(root, cv, g); u = W / 1600; f = Math.round(W * (W < 800 ? .17 : .105)); gy = H * .7;
      words = [extrude('기간', f, ...IVORY, .22), extrude('절반', f, ['#F6B48C', '#D96A3E'], ['#8E4C31', '#5E3222'], .22)];
      const gap = f * .3; total = words[0].adv + gap + words[1].adv; x0 = (W - total) / 2; words[1].dx = words[0].adv + gap; words[0].dx = 0;
      bg = document.createElement('canvas'); bg.width = cv.width; bg.height = cv.height; const b = bg.getContext('2d'); b.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0);
      const wall = b.createLinearGradient(0, 0, 0, gy); wall.addColorStop(0, '#0B0B0E'); wall.addColorStop(1, '#1A1817'); b.fillStyle = wall; b.fillRect(0, 0, W, gy);
      const fl = b.createLinearGradient(0, gy, 0, H); fl.addColorStop(0, '#24211E'); fl.addColorStop(1, '#0A0909'); b.fillStyle = fl; b.fillRect(0, gy, W, H - gy);
      b.fillStyle = 'rgba(255,255,255,.05)'; b.fillRect(0, gy, W, 1);
      // 균열: 착지면에서 바깥으로 갈라지는 선
      cracks = []; const cx = W / 2;
      for (let i = 0; i < 9; i++) {
        let x = rnd(x0 + total * .05, x0 + total * .95), y = gy + 1, side = x < cx ? -1 : 1, head = side < 0 ? Math.PI - rnd(-.05, .3) : rnd(-.05, .3), pts = [[x, y]];
        const n = 6 + (Math.random() * 5 | 0);
        for (let k = 0; k < n; k++) { head += rnd(-.45, .45); head = side < 0 ? Math.min(Math.PI + .05, Math.max(Math.PI - .5, head)) : Math.max(-.05, Math.min(.5, head)); const L = f * rnd(.07, .17); x += Math.cos(head) * L; y += Math.abs(Math.sin(head)) * L * .55; pts.push([x, y]); }
        cracks.push({ pts, w: f * rnd(.014, .026) });
      }
      // 먼지 알갱이 그림(부드러운 점)
      puff = document.createElement('canvas'); puff.width = puff.height = 64; const pc = puff.getContext('2d'), pg = pc.createRadialGradient(32, 32, 0, 32, 32, 32);
      pg.addColorStop(0, 'rgba(200,190,176,1)'); pg.addColorStop(1, 'rgba(200,190,176,0)'); pc.fillStyle = pg; pc.fillRect(0, 0, 64, 64);
      beam = document.createElement('canvas'); beam.width = Math.ceil(W * .9); beam.height = Math.ceil(gy); const bc = beam.getContext('2d'), bw2 = beam.width / 2;
      bc.filter = 'blur(' + Math.round(f * .25) + 'px)'; const bgd = bc.createLinearGradient(0, 0, 0, gy); bgd.addColorStop(0, 'rgba(255,238,215,0)'); bgd.addColorStop(1, 'rgba(255,238,215,.075)');
      bc.fillStyle = bgd; bc.beginPath(); bc.moveTo(bw2 - f * .35, 0); bc.lineTo(bw2 + f * .35, 0); bc.lineTo(bw2 + total * .62, gy); bc.lineTo(bw2 - total * .62, gy); bc.closePath(); bc.fill();
      dust = []; chips = []; lastT = 0; spawned = false;
    };
    const spawn = () => {
      spawned = true; const cx = x0 + total / 2;
      for (let i = 0; i < 300; i++) { const x = rnd(x0 - f * .1, x0 + total + f * .1), dir = Math.sign(x - cx) || 1; dust.push({ x, y: gy - rnd(0, f * .15), vx: dir * rnd(2, 13) * u * (.4 + Math.abs(x - cx) / total), vy: -rnd(.3, 2.4) * u, r: rnd(12, 28) * u, a: rnd(.14, .28), life: rnd(1.8, 3), age: 0 }); }
      for (let i = 0; i < 26; i++) chips.push({ x: rnd(x0, x0 + total), y: gy - 2, vx: rnd(-6, 6) * u, vy: -rnd(3, 8) * u, s: rnd(2, 5) * u, rot: rnd(0, 6), vr: rnd(-.3, .3), bounced: 0 });
    };
    const draw = t => {
      const dt = Math.min(.05, Math.max(0, t - lastT)), fr = dt * 60; lastT = t;
      if (t >= TL && !spawned && t < TL + 3) spawn();
      const at = t - TL, shake = at > 0 && at < .55 ? f * .07 * Math.exp(-at * 8) : 0;
      g.setTransform(cv.width / W, 0, 0, cv.height / H, 0, 0);
      g.translate(rnd(-1, 1) * shake, rnd(-1, 1) * shake * .7);
      g.drawImage(bg, -f * .2, -f * .2, W + f * .4, H + f * .4);
      // 위에서 떨어지는 조명(착지 뒤 살짝 흔들림)
      const sway = at > 0 ? f * .3 * Math.sin(at * 2.6) * Math.exp(-at * .9) : 0, lx = W / 2 + sway;
      const spot = g.createRadialGradient(lx, gy + f * .2, 0, lx, gy + f * .2, total * .75); spot.addColorStop(0, 'rgba(255,238,215,.24)'); spot.addColorStop(1, 'rgba(255,238,215,0)');
      g.save(); g.translate(lx, gy + f * .2); g.scale(1, .32); g.translate(-lx, -(gy + f * .2)); g.fillStyle = spot; g.beginPath(); g.arc(lx, gy + f * .2, total * .75, 0, 6.2832); g.fill(); g.restore();
      g.drawImage(beam, lx - beam.width / 2, 0);
      // 균열
      if (at > 0) {
        const rev = Math.min(1, at / .22), fade = at > 1.5 ? .55 : 1;
        cracks.forEach(c => { const n = Math.max(1, Math.round((c.pts.length - 1) * rev)); g.strokeStyle = 'rgba(0,0,0,' + .8 * fade + ')'; g.lineWidth = c.w; g.lineJoin = 'round'; g.beginPath(); g.moveTo(c.pts[0][0], c.pts[0][1]); for (let k = 1; k <= n; k++) g.lineTo(c.pts[k][0], c.pts[k][1]); g.stroke();
          g.strokeStyle = 'rgba(255,240,220,' + .16 * fade + ')'; g.lineWidth = Math.max(.6, c.w * .4); g.beginPath(); g.moveTo(c.pts[0][0], c.pts[0][1] + c.w); for (let k = 1; k <= n; k++) g.lineTo(c.pts[k][0], c.pts[k][1] + c.w); g.stroke(); });
      }
      // 떨어지는 동안: 위치(가속) · 그림자는 점점 커지고 진해짐
      const p = Math.max(0, Math.min(1, (t - (TL - FALL)) / FALL)), yOff = t < TL ? -(H * .95) * (1 - p * p) : 0;
      const sh = t < TL - FALL ? .08 : t < TL ? .08 + .5 * p : .58, sw = t < TL ? .45 + .55 * p : 1;
      g.fillStyle = 'rgba(0,0,0,' + sh + ')'; g.beginPath(); g.ellipse(x0 + total / 2 + f * .08, gy + f * .04, total / 2 * sw + f * .1, f * .07 * sw, 0, 0, 6.2832); g.fill();
      if (t >= TL - FALL) {
        const s = at > 0 ? Math.exp(-at * 9) : 0, sy = 1 - .13 * s * Math.cos(at * 26), sx = 1 + .055 * s * Math.cos(at * 26);
        const drawWords = (dy, al) => { g.save(); g.globalAlpha = al; g.translate(x0 + total / 2, gy + dy); g.scale(sx, sy); words.forEach(w => g.drawImage(w.cv, -total / 2 + w.dx - w.ox, -w.oy - w.desc)); g.restore(); };
        if (t < TL) for (let k = 3; k >= 1; k--) drawWords(yOff - k * f * .16 * p, .1);
        drawWords(yOff, 1);
      }
      // 먼지 · 파편
      if (spawned && at < 3) {
        g.save(); dust.forEach(d => { d.age += dt; if (d.age > d.life) return; const k = Math.pow(.955, fr); d.vx *= k; d.vy = d.vy * k - .01 * u * fr; d.x += d.vx * fr; d.y += d.vy * fr; d.r += .35 * u * fr;
          g.globalAlpha = d.a * (1 - d.age / d.life); g.drawImage(puff, d.x - d.r, d.y - d.r, d.r * 2, d.r * 2); }); g.restore();
        chips.forEach(c => { if (c.bounced < 2) { c.vy += .35 * u * fr; c.x += c.vx * fr; c.y += c.vy * fr; c.rot += c.vr * fr; if (c.y > gy - c.s / 2 && c.vy > 0) { c.y = gy - c.s / 2; c.vy *= -.3; c.vx *= .5; c.bounced++; } }
          g.save(); g.translate(c.x, c.y); g.rotate(c.rot); g.fillStyle = '#3A342E'; g.fillRect(-c.s / 2, -c.s / 2, c.s, c.s); g.restore(); });
      }
      // 말머리: 쿵 다음에 조용히
      const la = Math.max(0, Math.min(1, (at - .65) / .5));
      if (la > 0) { g.save(); g.globalAlpha = la; g.fillStyle = '#B9B0A3'; g.font = '600 ' + Math.round(f * .16) + 'px "Noto Sans KR"'; g.textAlign = 'center'; try { g.letterSpacing = Math.round(f * .05) + 'px'; } catch (e) {} g.fillText('그래서 결론은', W / 2, gy - words[0].asc - f * .42); g.restore(); }
    };
    return Loop(build, draw, TL + 3.2, ['400 40px ' + BHS, '600 20px "Noto Sans KR"']);
  }

  // ── 줌 스루: '고맙습니다.'의 ㅁ 속으로 → 다른 글자는 빨려 들고 ㅁ이 귀여운 입이 됨 → 입 안을 지나 → Go ──
  // 글자 윤곽은 Gothic A1 Black(scripts/thru_glyphs.py 가 만든 THRU_GLYPH, 글꼴 단위 · y 위로)이라 글꼴을 기다리지 않는다.
  const THRU_GLYPH = {"chars":[{"ch":"고","w":1044,"d":"M45 10L45 153L355 153L355 488L521 488L521 153L995 153L995 10ZM162 670L162 815L895 815Q895 682 879.5 527.5Q864 373 842 262L681 262Q734 503 734 670Z"},{"ch":"맙","w":1044,"d":"M199 -82L199 337L356 337L356 256L727 256L727 337L885 337L885 -82ZM356 52L727 52L727 135L356 135ZM722 365L722 890L885 890L885 684L1000 684L1000 535L885 535L885 365Z","mo":[95,398,95,848,598,848,598,398],"mi":[252,522,442,522,442,723,252,723]},{"ch":"습","w":1044,"d":"M174 -83L174 313L332 313L332 238L714 238L714 313L872 313L872 -83ZM332 46L714 46L714 122L332 122ZM45 355L45 490L995 490L995 355ZM88 640Q150 655 206.5 675Q263 695 319.5 723.5Q376 752 409.5 789.5Q443 827 443 868L443 888L603 888L603 867Q603 828 637 791Q671 754 727 725.5Q783 697 840 676Q897 655 956 640L884 522Q783 548 680 594.5Q577 641 523 696Q470 639 363 589.5Q256 540 157 521Z"},{"ch":"니","w":1044,"d":"M748 -92L748 890L913 890L913 -92ZM138 121L138 815L298 815L298 264L324 264Q480 264 680 288L680 153Q476 121 190 121Z"},{"ch":"다","w":1044,"d":"M693 -92L693 890L859 890L859 523L1000 523L1000 364L859 364L859 -92ZM117 112L117 804L572 804L572 665L275 665L275 251L297 251Q467 251 640 272L640 142Q430 112 160 112Z"},{"ch":".","w":398,"d":"M101 0L101 178L298 178L298 0Z"}],"go":[{"x":0,"d":"M36 410Q36 597 138.5 717Q241 837 413 837Q480 837 537 814.5Q594 792 630.5 756Q667 720 689 689Q711 658 723 628L580 583Q564 607 553 621Q542 635 521 655Q500 675 473.5 684.5Q447 694 414 694Q317 694 262 617Q207 540 207 410Q207 280 264 202Q321 124 408 124Q481 124 524.5 162Q568 200 577 264Q581 290 581 325L399 325L399 467L742 467L742 0L629 0L614 62Q547 -18 402 -18Q247 -18 141.5 98.5Q36 215 36 410Z"},{"x":788,"d":"M195 301Q195 202 232 160Q269 118 314 118Q333 118 351.5 126.5Q370 135 389 153.5Q408 172 420 210.5Q432 249 432 301Q432 354 420.5 392Q409 430 389.5 449Q370 468 351.5 476Q333 484 314 484Q269 484 232 442.5Q195 401 195 301ZM31 301Q31 363 47 418.5Q63 474 95.5 520Q128 566 184.5 593Q241 620 314 620Q387 620 443 593Q499 566 531.5 520Q564 474 580 418.5Q596 363 596 301Q596 261 589 221.5Q582 182 562.5 137.5Q543 93 513 59.5Q483 26 431.5 4Q380 -18 314 -18Q249 -18 198 3Q147 24 116 56.5Q85 89 65.5 132.5Q46 176 38.5 217Q31 258 31 301Z"}],"goW":1414};
  function Thru(root) {
    const cv = root.querySelector('canvas'), g = cv.getContext('2d'), G = THRU_GLYPH;
    const BG = '#F6F1E7', INK = '#1C1C1F', MOUTH = '#CC4052', BACK = '#8C1F33', TONGUE = '#FF8F9E', TEETH = '#FFFFF8', DARK = '#0D080A', GOLD = '#FFD43B', GOSH = '#E84759';
    const cl = (x, a = 0, b = 1) => Math.max(a, Math.min(b, x)), seg = (t, a, b) => cl((t - a) / (b - a)), lerp = (a, b, k) => a + (b - a) * k;
    const eio = k => k * k * (3 - 2 * k), eo3 = k => 1 - (1 - k) ** 3, ei3 = k => k * k * k, eio5 = k => k < .5 ? 16 * k ** 5 : 1 - (-2 * k + 2) ** 5 / 2;
    const back = (k, s = 1.9) => { k -= 1; return 1 + (s + 1) * k ** 3 + s * k ** 2; };
    const elastic = k => k <= 0 ? 0 : k >= 1 ? 1 : 2 ** (-10 * k) * Math.sin((k * 10 - .75) * 2 * Math.PI / 3) + 1;
    // 글자 배치(글꼴 단위)
    let ax = 0; const CH = G.chars.map(c => { const o = Object.assign({}, c, { x0: ax, p: new Path2D(c.d) }); ax += c.w; return o; }); const TW = ax;
    const M = CH[1], pairs = a => { const r = []; for (let i = 0; i < a.length; i += 2) r.push([a[i] + M.x0, a[i + 1]]); return r; };
    const MO = pairs(M.mo), MI = pairs(M.mi), xs = MO.map(p => p[0]), ys = MO.map(p => p[1]);
    const MC = [(Math.min(...xs) + Math.max(...xs)) / 2, (Math.min(...ys) + Math.max(...ys)) / 2], MH = Math.max(...ys) - Math.min(...ys), K = MH / 422;
    const TC = [TW / 2 - 40, 400], FC = [MC[0], MC[1] + 120 * K], THR = [MC[0], MC[1] - 30 * K];
    // ㅁ(네모) → 입: 가운데에서 같은 각도로 잰 거리끼리 섞는다
    const N = 180, ANG = Array.from({ length: N }, (_, i) => 2 * Math.PI * i / N);
    const ray = (P, a) => { const dx = Math.cos(a), dy = Math.sin(a); let best = Infinity;
      for (let i = 0; i < P.length; i++) { const [x1, y1] = P[i], [x2, y2] = P[(i + 1) % P.length], ex = x2 - x1, ey = y2 - y1, den = dx * ey - dy * ex; if (Math.abs(den) < 1e-9) continue;
        const t = ((x1 - MC[0]) * ey - (y1 - MC[1]) * ex) / den, u = ((x1 - MC[0]) * dy - (y1 - MC[1]) * dx) / den; if (t > 0 && u >= -1e-6 && u <= 1 + 1e-6) best = Math.min(best, t); }
      return best; };
    const mouth = Array.from({ length: 600 }, (_, i) => { const t = 2 * Math.PI * i / 600, c = Math.cos(t), s = Math.sin(t);
      return [MC[0] + 215 * K * Math.sign(c) * Math.abs(c) ** .92, MC[1] + 40 * K + (s >= 0 ? 70 * K * s : -210 * K * Math.abs(s) ** .85)]; });
    const RO0 = ANG.map(a => ray(MO, a)), RI0 = ANG.map(a => ray(MI, a)), RI1 = ANG.map(a => ray(mouth, a)), RO1 = RI1.map(r => r + 30 * K);
    // 별(늘 같은 자리)
    let sd = 7; const rnd = () => (sd = (sd * 16807) % 2147483647) / 2147483647;
    const STARS = Array.from({ length: 90 }, () => [rnd() * 2 * Math.PI, .15 + rnd() * .85, 14 + rnd() * 20, rnd() * 6.28, rnd()]);
    let W, H, S0, S1, SF, S2;
    const build = () => { [W, H] = fitCanvas(root, cv, g);
      S0 = Math.min(W * .76 / TW, H * .5 / 970); S1 = Math.min(H * .7 / MH, W * .6 / MH); SF = Math.min(H / (964 * K), W / (1000 * K)); S2 = S1 * 34; };
    const cam = t => {
      const k1 = eio5(seg(t, 1.25, 2.75)), kf = eio5(seg(t, 2.55, 3.35)), k2 = ei3(seg(t, 3.95, 5.05)), kp = eo3(seg(t, 1.25, 2.4));
      let s = Math.exp(lerp(Math.log(S0), Math.log(S1), k1)) * (1 - .035 * Math.sin(Math.PI * seg(t, .95, 1.4)));
      s = Math.exp(lerp(Math.log(s), Math.log(SF), kf)) * (1 + .02 * Math.sin(Math.PI * seg(t, 3.35, 3.95)));
      s = Math.exp(lerp(Math.log(s), Math.log(S2), k2));
      let fx = lerp(TC[0], MC[0], kp), fy = lerp(TC[1], MC[1], kp);
      fx = lerp(fx, FC[0], kf); fy = lerp(fy, FC[1], kf);
      return [s, lerp(fx, THR[0], k2), lerp(fy, THR[1], k2)];
    };
    const poly = (P, ccw) => { g.moveTo(P[0][0], P[0][1]); for (let i = 1; i < P.length; i++) g.lineTo(P[i][0], P[i][1]); g.closePath(); };
    const star = (x, y, r, rot) => { g.beginPath(); for (let i = 0; i < 8; i++) { const a = rot + i * Math.PI / 4, rr = i % 2 ? r * .38 : r; g.lineTo(x + rr * Math.cos(a), y + rr * Math.sin(a)); } g.closePath(); };
    const words = t => {
      g.fillStyle = BG; g.fillRect(0, 0, W, H);
      const [s, fx, fy] = cam(t), suck = ei3(seg(t, 1.3, 2.35)), morph = seg(t, 2.45, 3.25), mk = morph > 0 ? back(morph, 1.4) : 0;
      g.save(); g.translate(W / 2, H / 2); g.scale(s, -s); g.translate(-fx, -fy);
      // 다른 글자: ㅁ 쪽으로 돌며 빨려 들어감
      const pulled = (p, x0, cx, delay) => {
        let k = suck > delay ? cl((suck - delay) / (1 - delay)) : 0; if (k >= 1) return; k = ei3(k);
        g.save(); g.translate(MC[0], MC[1]); g.rotate(k * .9 * (cx > MC[0] ? 1 : -1)); g.scale(1 - k, 1 - k); g.translate(-MC[0] + (MC[0] - cx) * k * .6 + x0, -MC[1]);
        g.globalAlpha = 1 - k; g.fillStyle = INK; g.fill(p); g.restore();
      };
      CH.forEach((c, i) => {
        const k = seg(t, .05 + i * .07, .6 + i * .07); if (k <= 0) return;
        g.save(); g.translate(0, (1 - back(k)) * -260);
        pulled(c.p, c.x0, c.x0 + c.w * (c === M ? .65 : .5), c === M ? .25 : 0); g.restore();
      });
      // ㅁ → 입
      const k0 = seg(t, .12, .67); if (k0 > 0) {
        const dy = k0 < 1 ? (1 - back(k0)) * -260 : 0, cx = MC[0], cy = MC[1] + dy;
        const jp = seg(t, 3.25, 3.85), jaw = 1 + .1 * Math.sin(2 * Math.PI * jp) * (1 - jp);
        const outer = ANG.map((a, i) => { const r = lerp(RO0[i], RO1[i], mk); return [cx + r * Math.cos(a), cy + r * Math.sin(a)]; });
        const inner = ANG.map((a, i) => { const r = lerp(RI0[i], RI1[i], mk), sy = Math.sin(a); return [cx + r * Math.cos(a), cy + r * sy * (sy < 0 ? jaw : 1)]; });
        const ia = eio(seg(t, 2.45, 2.95)), m = Math.max(mk, .01);
        if (ia > 0) {
          g.save(); g.beginPath(); poly(inner); g.clip(); g.globalAlpha = ia;
          g.fillStyle = MOUTH; g.fill();
          const R = 150 * K * mk + 1, gr = g.createRadialGradient(THR[0], THR[1] + dy, 0, THR[0], THR[1] + dy, R);
          gr.addColorStop(0, BACK); gr.addColorStop(.45, BACK); gr.addColorStop(1, 'rgba(204,64,82,0)'); g.fillStyle = gr; g.fillRect(THR[0] - R, THR[1] + dy - R, R * 2, R * 2);
          g.beginPath(); g.ellipse(cx, cy - 150 * K * m, 150 * K * m, 90 * K * m, 0, 0, 2 * Math.PI); g.fillStyle = TONGUE; g.fill();
          g.globalAlpha = ia * .35; g.strokeStyle = MOUTH; g.lineWidth = 10 * K; g.lineCap = 'round';
          g.beginPath(); g.moveTo(cx, cy - 100 * K * mk); g.lineTo(cx, cy - 145 * K * mk); g.stroke(); g.globalAlpha = ia;
          const tw = 54 * K, th = 52 * K * mk, r = Math.min(14 * K, th), top = cy + 130 * K; g.fillStyle = TEETH;
          [-1, 1].forEach(sx => { const x0 = cx + (sx > 0 ? 4 * K : -4 * K - tw); g.beginPath(); g.moveTo(x0, top); g.lineTo(x0, top - th + r); g.quadraticCurveTo(x0, top - th, x0 + r, top - th);
            g.lineTo(x0 + tw - r, top - th); g.quadraticCurveTo(x0 + tw, top - th, x0 + tw, top - th + r); g.lineTo(x0 + tw, top); g.closePath(); g.fill(); });
          g.restore();
        }
        g.beginPath(); poly(outer); poly(inner); g.fillStyle = INK; g.fill('evenodd');
        // 눈 · 볼
        const ek = seg(t, 2.85, 3.45); if (ek > 0) {
          const es = elastic(ek), blink = 1 - .9 * Math.sin(Math.PI * seg(t, 3.62, 3.76));
          [-1, 1].forEach(sx => { g.save(); g.translate(cx + sx * 175 * K, cy + 330 * K); g.scale(es, es * blink);
            g.beginPath(); g.ellipse(0, 0, 50 * K, 62.5 * K, 0, 0, 2 * Math.PI); g.fillStyle = INK; g.fill();
            g.fillStyle = '#fff'; g.beginPath(); g.arc(-16 * K, 22 * K, 17 * K, 0, 2 * Math.PI); g.arc(14 * K, -18 * K, 8 * K, 0, 2 * Math.PI); g.fill(); g.restore(); });
          const bk = eo3(seg(t, 3, 3.5));
          [-1, 1].forEach(sx => { g.beginPath(); g.ellipse(cx + sx * 330 * K, cy + 190 * K, 70 * K * (.6 + .4 * bk), 42 * K * (.6 + .4 * bk), 0, 0, 2 * Math.PI); g.fillStyle = 'rgba(255,140,153,' + .55 * bk + ')'; g.fill(); });
        }
      }
      g.restore();
      const v = ei3(seg(t, 4.8, 5.05)); if (v > 0) { g.globalAlpha = v; g.fillStyle = DARK; g.fillRect(0, 0, W, H); g.globalAlpha = 1; }
    };
    const goScene = lt => {
      g.fillStyle = DARK; g.fillRect(0, 0, W, H);
      const u = H / 1080, warp = eo3(cl(lt / 1.1));
      STARS.forEach(([a, d0, r, rot, ph]) => {
        const dist = lerp(.02, d0, warp) * 1150 * u, x = W / 2 + dist * Math.cos(a) * 1.15 * Math.max(1, W / H / 1.78), y = H / 2 + dist * Math.sin(a) * .75;
        let rr = r * u * lerp(.2, 1, warp) * (.65 + .35 * Math.sin(lt * 5 + ph * 6.28));
        if (lt > .6 && Math.abs(x - W / 2) < 330 * u && Math.abs(y - H / 2) < 200 * u) rr = 0;
        if (rr <= 0) return; star(x, y, rr, rot + lt * .6); g.globalAlpha = cl(lt * 3) * (.55 + .45 * ph); g.fillStyle = GOLD; g.fill(); });
      g.globalAlpha = 1;
      const k = seg(lt, .3, 1); if (k <= 0) return;
      const sc = elastic(k) * (1 + .02 * Math.sin(Math.max(0, lt - 1) * 3)), gs = Math.min(.74 * u, W * .6 / G.goW) * sc;
      g.save(); g.translate(W / 2, H * .52); g.rotate((1 - eo3(k)) * -.5); g.scale(gs, -gs); g.translate(-G.goW / 2, -360);
      G.go.forEach(c => { c.p = c.p || new Path2D(c.d); });
      [[34, -34, GOSH], [0, 0, GOLD]].forEach(([ox, oy, col]) => { g.save(); g.translate(ox, oy); g.fillStyle = col; G.go.forEach(c => { g.save(); g.translate(c.x, 0); g.fill(c.p); g.restore(); }); g.restore(); });
      g.restore();
    };
    const draw = t => t < 5.05 ? words(t) : goScene(t - 5.05);
    return Loop(build, draw, 7.8, []);
  }

  // 비포/애프터 끌기
  document.querySelectorAll('.d-ba').forEach(el => {
    const move = e => { const r = el.getBoundingClientRect(); el.style.setProperty('--x', Math.max(0, Math.min(100, (e.clientX - r.left) / r.width * 100)) + '%'); };
    el.addEventListener('pointerdown', e => { el.classList.add('drag'); el.setPointerCapture(e.pointerId); move(e); });
    el.addEventListener('pointermove', e => { if (el.hasPointerCapture(e.pointerId)) move(e); });
  });

  const play = (s, end) => {
    s.classList.remove('play'); void s.offsetWidth; s.classList.add('play');
    s.querySelectorAll('.d-ba').forEach(el => { el.classList.remove('drag'); el.style.removeProperty('--x'); });
    s.querySelectorAll('[data-js]').forEach(el => DEMOS[el.dataset.js](el, end));
  };
  const count = document.getElementById('count');
  // 크게 보기(화면 전체 재생)
  const fv = document.getElementById('fullv') || document.createElement('div'), ENG = { pop: Fireworks, asm: Assembly, train: Train, thud: Thud }, TAG = { pop: '⑥ 팡! 터뜨리기 · 크게 보기', asm: '⑥ 타이포 조립 · 크게 보기', train: '⑥ 칙칙폭폭 지나가기 · 크게 보기', thud: '⑥ 쿵! 내려앉기 · 크게 보기' };
  let fvk = null; const fvEl = () => fv.querySelector('[data-kind=' + fvk + ']');
  const openFull = kind => {
    slides[cur].querySelectorAll('.demo [data-js]').forEach(e => e._e && e._e.stop());
    fvk = kind; fv.className = 'fullv open'; fv.querySelectorAll('[data-kind]').forEach(e => e.classList.toggle('on', e.dataset.kind === kind)); document.getElementById('fvtag').textContent = TAG[kind];
    const el = fvEl(); el._e = el._e || ENG[kind](el); el._e.run();
  };
  const closeFull = () => { if (!fv.classList.contains('open')) return; const el = fvEl(); el._e && el._e.stop(); fv.className = 'fullv'; };
  const replayFull = () => fvEl()._e.run();
  document.querySelectorAll('[data-open]').forEach(b => b.addEventListener('click', () => openFull(b.dataset.open)));
  (fv.querySelector('[data-fv=replay]') || {}).onclick = replayFull;
  (fv.querySelector('[data-fv=close]') || {}).onclick = closeFull;
  const go = i => {
    i = Math.max(0, Math.min(slides.length - 1, i));
    closeFull(); slides[cur].querySelectorAll('[data-js]').forEach(e => e._e && e._e.stop());
    slides[cur].classList.remove('on', 'play'); cur = i; slides[cur].classList.add('on'); play(slides[cur]);
    count.textContent = (cur + 1) + ' / ' + slides.length;
    history.replaceState(null, '', '#' + (cur + 1));
  };
  document.getElementById('prev').onclick = () => go(cur - 1);
  document.getElementById('next').onclick = () => go(cur + 1);
  document.getElementById('replay').onclick = () => fv.classList.contains('open') ? replayFull() : play(slides[cur]);
  document.querySelectorAll('[data-go]').forEach(a => a.addEventListener('click', () => go(+a.dataset.go - 1)));
  addEventListener('keydown', e => {
    if (e.altKey || e.ctrlKey || e.metaKey) return;
    const k = e.key;
    if (fv.classList.contains('open')) {
      if (k === 'Escape') closeFull(); else if (k === 'r' || k === 'R' || k === ' ') replayFull(); else return;
      e.preventDefault(); return;
    }
    if (k === 'ArrowRight' || k === 'PageDown' || k === ' ') { go(cur + 1); e.preventDefault(); }
    else if (k === 'ArrowLeft' || k === 'PageUp') { go(cur - 1); e.preventDefault(); }
    else if (k === 'Home') go(0); else if (k === 'End') go(slides.length - 1);
    else if (k === 'r' || k === 'R') play(slides[cur]);
  });
  // 인쇄: 모든 장을 끝 화면으로
  addEventListener('beforeprint', () => slides.forEach(s => { s.classList.add('play'); s.querySelectorAll('[data-js]').forEach(el => DEMOS[el.dataset.js](el, true)); }));
  addEventListener('afterprint', () => slides.forEach((s, i) => { if (i !== cur) s.classList.remove('play'); }));
  go((parseInt(location.hash.slice(1), 10) || 1) - 1);
})();
