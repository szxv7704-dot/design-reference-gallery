// ── ZT-ENGINE ── 줌 스루 엔진(와우 포인트 32). 그대로 복사해 쓸 수 있는 독립 코드, 외부 라이브러리 없음.
// 원리: 겹 i 의 "구멍" 안에 겹 i+1 을 미리 넣어 두고(중첩), 카메라 하나가 구멍들을 차례로 통과한다.
//   · 겹은 모두 16:9 그림. 앞 겹은 구멍 자리가 투명(PNG/WebP 알파)이어야 그 너머가 보인다.
//   · 겹 i+1 은 겹 i 의 구멍 중심에, 구멍 안에 꼭 들어가는 크기로 놓인다(타원 구멍이면 내접 사각형). 남는 구멍 자리는 fill 색.
//   · 카메라는 배율을 로그로 보간해 일정한 속도로 다가간다(확대가 끝으로 갈수록 빨라 보이지 않게).
//     두 겹 사이의 고정점(앞 구멍의 중심이 화면에서 머무는 점)을 계산해 직선으로 파고든다.
//   · 겹은 형제로 두고 매 순간 화면 위 자리를 계산해 놓으므로 아무리 확대해도 흐려지지 않는다.
//   · 다음 겹이 화면을 다 덮으면 앞 겹은 숨긴다. 움직임 줄이기에서는 끝 화면으로 바로 간다.
// 쓰는 법:
//   <div class="zt" id="z"></div>
//   ZoomThrough(document.getElementById('z'), {
//     layers: [ { img: 'a.webp', hole: { x: 41.4, y: 45.8, w: 14, h: 29.6 } },   // x · y = 구멍 중심, w · h = 구멍 크기(모두 그림 기준 %), shape: 'rect' 이면 네모 구멍
//               { img: 'b.webp', fill: '#D9453B', hole: { x: 50, y: 54, w: 17, h: 30 } },   // fill = 이 겹 가장자리 색(구멍 안 빈자리를 메움)
//               { img: 'c.webp', fill: '#1C2554' } ],                            // 마지막 겹은 구멍 없음
//     hold: .8, per: 1.3, inset: .97,           // 처음 멈춤(초) · 겹 하나 지나는 시간(초) · 구멍 안쪽 여유
//     onLayer(i, el) {}, onEnd(el) {}           // 겹 i 가 화면 주인공이 될 때 · 끝났을 때(도착 장면 연출을 붙이는 자리)
//   }).play();                                  // .end() = 끝 화면으로, .stop() = 멈춤
function ZoomThrough(root, o) {
  o = Object.assign({ hold: .8, per: 1.3, inset: .97, ease: t => t < .5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2 }, o);
  const L = o.layers, N = L.length;
  root.classList.add('zt'); root.innerHTML = '';
  // 겹마다 "그림 전체 화면 기준 위치"(x, y, s)를 구한다. 겹 i+1 은 겹 i 구멍 중심에, 구멍을 덮는 크기로
  const R = [{ x: 0, y: 0, s: 1 }], els = [];
  for (let i = 1; i < N; i++) {
    // 다음 겹은 구멍 "안에 꼭 들어가는" 크기: 다음 겹이 화면을 채울 때 구멍은 이미 화면 밖까지 커져 있어 앞 겹이 끊김 없이 사라진다.
    // 구멍과 그림 사이 빈자리는 다음 겹의 fill 색(그림 가장자리 색)으로 메운다.
    const h = L[i - 1].hole, p = R[i - 1];
    const s = (h.shape === 'rect' ? Math.min(h.w, h.h) : 2 / Math.sqrt(4 / (h.w * h.w) + 4 / (h.h * h.h))) * o.inset / 100;
    R.push({ x: p.x + p.s * (h.x / 100 - s / 2), y: p.y + p.s * (h.y / 100 - s / 2), s: p.s * s });
  }
  // 겹은 모두 형제로 두고(깊은 겹이 아래), 매 순간 화면 위 자리를 직접 계산해 놓는다 → 아무리 확대해도 그림이 흐려지지 않음
  for (let i = N - 1; i >= 0; i--) {
    const el = document.createElement('div'); el.className = 'zt-layer zt-l' + i;
    if (L[i].img) el.style.backgroundImage = 'url("' + L[i].img + '")';
    if (L[i].css) el.style.backgroundImage = L[i].css;
    if (L[i].fill) el.style.boxShadow = '0 0 0 100vmax ' + L[i].fill;   // 이 겹 바깥(= 앞 겹 구멍 안 빈자리)만 메운다. 겹 안은 그림 그대로(투명 구멍 유지)
    if (L[i].html) el.innerHTML = L[i].html;       // 겹 위에 얹는 것(움직이는 바늘 등). 겹 기준 % 로 배치
    root.appendChild(el); els[i] = el;
  }
  // 깊이 t(0 ~ N-1, 실수)에서의 화면 = 직사각형(x, y, s). 두 겹 사이는 고정점 기준 로그 보간
  const view = t => {
    if (N < 2) return R[0];
    const d = Math.min(N - 2, Math.floor(t)), u = t - d;
    const a = R[d], b = R[d + 1], s = Math.pow(a.s, 1 - u) * Math.pow(b.s, u);
    const fx = (b.x * a.s - a.x * b.s) / (a.s - b.s), fy = (b.y * a.s - a.y * b.s) / (a.s - b.s);
    return { x: fx - (fx - a.x) * s / a.s, y: fy - (fy - a.y) * s / a.s, s };
  };
  let cur = -1;
  const draw = t => {
    const v = view(t);
    els.forEach((el, i) => {
      const r = R[i], s = r.s / v.s;
      const covered = i < N - 1 && R[i + 1].s / v.s >= 1 && (R[i + 1].x - v.x) / v.s <= 0 && (R[i + 1].y - v.y) / v.s <= 0
        && (R[i + 1].x - v.x) / v.s + R[i + 1].s / v.s >= 1 && (R[i + 1].y - v.y) / v.s + R[i + 1].s / v.s >= 1;
      el.style.display = covered || s < .004 ? 'none' : '';   // 다음 겹이 화면을 다 덮었거나 너무 작으면 숨김
      Object.assign(el.style, { left: (r.x - v.x) / v.s * 100 + '%', top: (r.y - v.y) / v.s * 100 + '%', width: s * 100 + '%', height: s * 100 + '%' });
    });
    const k = Math.round(t);
    if (k !== cur) { cur = k; root.dataset.layer = k; o.onLayer && o.onLayer(k, root); }
    root.style.setProperty('--zt', t.toFixed(4));
  };
  let raf = 0, t0 = 0;
  const T = o.hold + o.per * (N - 1);
  const api = {
    play() {
      cancelAnimationFrame(raf); root.classList.remove('zt-done'); cur = -1; draw(0);
      if (matchMedia('(prefers-reduced-motion: reduce)').matches) return api.end();
      t0 = performance.now();
      const step = now => {
        const e = (now - t0) / 1000;
        if (e < o.hold) { draw(0); raf = requestAnimationFrame(step); return; }
        const p = Math.min(1, (e - o.hold) / (T - o.hold));
        draw(o.ease(p) * (N - 1));
        if (p < 1) raf = requestAnimationFrame(step); else { root.classList.add('zt-done'); o.onEnd && o.onEnd(root); }
      };
      raf = requestAnimationFrame(step); return api;
    },
    end() { cancelAnimationFrame(raf); draw(N - 1); root.classList.add('zt-done'); o.onEnd && o.onEnd(root); return api; },
    stop() { cancelAnimationFrame(raf); return api; }
  };
  draw(0);
  return api;
}
// 필요한 CSS(복사해 쓸 것):
// .zt{position:relative;aspect-ratio:16/9;overflow:hidden;background:#000}
// .zt-layer{position:absolute;background:center/100% 100% no-repeat}
// ── /ZT-ENGINE ──
