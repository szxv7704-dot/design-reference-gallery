// 표지 #38 열섬 육각 지형: 표지 렌더러(refs/38.html)의 SVG 지형을 단계마다(0 열섬 지도 · 1 공백 지형 · 2 현행 18곳 · 3 6곳 옮기기 · 4 4곳 신설) 그대로 떠낸다.
// 그림을 새로 그리지 않는다. 움직임 줄이기로 열어 '한 단계씩'을 누를 때마다 끝 상태를 저장하고, 안 보이는 요소 · 높이 0인 옆면을 덜어 낸다.
//   covers/img/38-s{0..4}.svg
// 실행: node scripts/cover38_states.js → python3 scripts/covers.py
const { chromium } = require('playwright'); const path = require('path'); const fs = require('fs');
const ROOT = path.resolve(__dirname, '..'), IMG = path.join(ROOT, 'covers', 'img');
const slim = s => s
  .replace(/(\d+\.\d)\d+/g, '$1')
  .replace(/<circle[^>]*\br="0"[^>]*><\/circle>/g, '')
  .replace(/<g[^>]*style="opacity: 0;"[^>]*>.*?<\/g>/g, '')
  .replace(/<(path|circle)[^>]*style="opacity: 0;"[^>]*><\/\1>/g, '')
  .replace(/<polygon fill="(#[0-9A-F]+)" points="([^"]+)"><\/polygon>/g, (m, f, p) => { const q = p.split(' '); return q.length === 4 && q[0] === q[3] && q[1] === q[2] ? '' : m; })
  .replace(/<g>(<polygon[^>]*><\/polygon>)<\/g>/g, '$1')
  .replace(/stroke="#FFFFFF" stroke-opacity="0.7" stroke-width="0.7"/g, 'class="t"')
  .replace('class="hx-map" preserveAspectRatio="xMidYMid meet"', 'xmlns="http://www.w3.org/2000/svg"')
  .replace(/><\/(polygon|circle|path|ellipse)>/g, '/>')
  .replace(/^(<svg[^>]*>)/, '$1<style>.t{stroke:#fff;stroke-opacity:.75;stroke-width:.7}</style>');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1600, height: 1000 } });
  await p.emulateMedia({ reducedMotion: 'reduce' });
  await p.goto('file://' + path.join(ROOT, 'refs', '38.html')); await p.waitForTimeout(1500);
  for (let i = 0; i <= 4; i++) {
    await p.click('#hx-step'); await p.waitForTimeout(600);   // 처음 누르면 0단계, 이어서 1 · 2 · 3 · 4
    const r = await p.evaluate(() => ({ chip: document.querySelector('.hx-stepchip').textContent, pct: document.querySelector('.hx-num').textContent, svg: document.querySelector('.hx-map').outerHTML }));
    const out = slim(r.svg); fs.writeFileSync(path.join(IMG, '38-s' + i + '.svg'), out);
    console.log('38-s' + i + '.svg', r.chip, r.pct + '%', Math.round(out.length / 1024) + ' KB');
  }
  await b.close();
})();
