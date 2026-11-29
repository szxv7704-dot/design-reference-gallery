// 표지 #10 안개 걷는 영토도: 표지 렌더러가 단계를 0 → 1 → 2 → 3 으로 올릴 때 안개가 걷히는 모습을 낱장(12장/초)으로 떠낸다.
// 그림을 새로 그리지 않고 표지(refs/10.html)의 캔버스를 그대로 옮긴다. 시간을 손으로 흘려(가짜 시계) 늘 같은 낱장이 나온다.
//   covers/img/10-fog-map.png   큰 지도(280 × 168 낱장을 세로로 이어 붙임, 화면에서 정수배로 키움) — 마무리 장
//   covers/img/10-fog-mini.png  미니맵(70 × 42 낱장) — 오른쪽 지역 진척 패널
//   낱장 번호(단계 0 · 1 · 2 · 3 이 끝나는 자리)를 찍어 준다 → src/covers/10.css 의 @keyframes 숫자와 맞춘다
// 실행: node scripts/cover10_fog.js   (Playwright · Python Pillow) → python3 scripts/covers.py
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs'); const { execFileSync } = require('child_process');
const ROOT = path.resolve(__dirname, '..'), IMG = path.join(ROOT, 'covers', 'img'), FPS = 12;
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1920, height: 1080 }, deviceScaleFactor: 1 });
  await p.addInitScript(() => {   // 가짜 시계: performance.now 와 requestAnimationFrame 을 손으로 흘린다
    let t = 0, q = []; performance.now = () => t; window.requestAnimationFrame = cb => { q.push(cb); return q.length; };
    window.__step = dt => { t += dt; const run = q; q = []; run.forEach(cb => cb(t)); };
  });
  await p.goto('file://' + path.join(ROOT, 'refs', '10.html')); await p.waitForTimeout(3200);   // 글꼴 · 첫 그림
  const res = await p.evaluate(async ({ FPS }) => {
    const scr = document.getElementById('screen'), N = scr.width / 384, sg = scr.getContext('2d');
    const R = { map: [0, 27, 280, 168], mini: [286, 40, 70, 42] }, shots = { map: [], mini: [] };
    const grab = () => { const full = sg.getImageData(0, 0, scr.width, scr.height).data;
      for (const k in R) { const [x0, y0, w, h] = R[k], d = new ImageData(w, h);
        for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const s = (((y0 + y) * N) * scr.width + (x0 + x) * N) * 4, o = (y * w + x) * 4;
          d.data[o] = full[s]; d.data[o + 1] = full[s + 1]; d.data[o + 2] = full[s + 2]; d.data[o + 3] = 255; }
        shots[k].push(d); } };
    const btn = i => document.getElementById('s' + i), busy = () => document.getElementById('status').innerHTML;
    const dt = 1000 / FPS, at = [];
    btn(0).click(); for (let i = 0; i < 60; i++) __step(dt);   // 0단계에 자리 잡기(2 → 0)
    __step(dt); grab(); at.push(0);
    for (let s = 1; s <= 3; s++) {
      btn(s).click(); __step(1);
      // 깃발이 꽂히고 안개가 걷히는 동안 낱장을 뜬다. 끝난 뒤 두 장 더(정지 화면)
      let still = 0, prev = null;
      for (let i = 0; i < 80 && still < 2; i++) { __step(dt); grab();
        const sig = shots.map[shots.map.length - 1].data.filter((v, j) => j % 97 === 0).join(); still = (i > 10 && sig === prev) ? still + 1 : 0; prev = sig; }
      at.push(shots.map.length - 1);
    }
    const sheet = (list) => { const w = list[0].width, h = list[0].height, c = document.createElement('canvas'); c.width = w; c.height = h * list.length;
      const g = c.getContext('2d'); list.forEach((d, i) => g.putImageData(d, 0, i * h)); return c.toDataURL('image/png'); };
    return { at, n: shots.map.length, map: sheet(shots.map), mini: sheet(shots.mini) };
  }, { FPS });
  await b.close();
  for (const k of ['map', 'mini']) fs.writeFileSync(path.join(IMG, `10-fog-${k}.png`), Buffer.from(res[k].split(',')[1], 'base64'));
  // 20색 팔레트 그림이라 팔레트 PNG 로 줄인다(색은 그대로)
  execFileSync('python3', ['-c', `
import sys
from PIL import Image
for f in sys.argv[1:]:
    im = Image.open(f).convert('RGB'); cols = [c for _, c in (im.getcolors(1 << 16) or [])]
    if not 0 < len(cols) <= 256: continue
    pal = Image.new('P', (1, 1)); pal.putpalette([v for c in cols for v in c] + [0] * (768 - 3 * len(cols)))
    q = im.quantize(palette=pal, dither=Image.Dither.NONE)
    assert list(q.convert('RGB').getdata()) == list(im.getdata()), f
    q.save(f, optimize=True)
`, ...['map', 'mini'].map(k => path.join(IMG, `10-fog-${k}.png`))]);
  console.log('낱장', res.n, '· 단계 0 · 1 · 2 · 3 이 끝나는 낱장 번호', res.at.join(' '), `(${FPS}장/초)`);
})();
