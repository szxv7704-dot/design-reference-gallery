// 와우 포인트 목록 썸네일 wow/thumbs/{번호}-2.jpg (640 × 360)
// 장 전체(머리글 · 단계 줄 포함)의 끝 화면 대신, 크게 보기의 **데모 상자만** 잘라 기법이 드러나는 순간을 담는다.
//   장면 둘: '처음 → 결정적 순간'을 나란히(가운데 화살표). 움직임이 핵심인 기법은 끝 화면 한 장으로는 무슨 효과인지 모른다.
//   장면 하나: 거의 정지인 기법(13), 또는 16:9 영상형(꽉 채움)
// 시각은 크게 보기(#2)에서 R(다시 재생)을 누른 뒤의 밀리초. 데모를 고치면 그 번호의 시각이 맞는지 다시 본다.
// 실행: node scripts/wow_thumbs.js           (전부)
//       node scripts/wow_thumbs.js 15 33     (그 번호만)
//       CHROME=/usr/bin/google-chrome node scripts/wow_thumbs.js   (Playwright 브라우저 대신 설치된 크롬)
const { chromium } = require('playwright'); const path = require('path');
const ROOT = path.resolve(__dirname, '..');
const PICK = {
  '01': [600, 3000],   // 닫힌 문 → 열린 장면
  '02': [600, 3000],   // 비전 하나 → 다 펼친 체계
  '03': [600, 3000],   // 전체 + 고른 곳 → 확대
  '04': [600, 3000],   // 허브 → 고른 칸이 화면 가득
  '05': [400, 2000],   // 전 → 후
  '06': [400, 6200],   // 한 덩어리 → 한 줄 · 1.8조
  '07': [1200, 4000],  // 도는 중 → 처음 자리로 돌아옴
  '08': [900, 3000],   // 셋이 같은 크기 → 하나만 크게, 둘은 회색 조연
  '09': [400, 7000],   // 채우는 중 → 41칸
  '10': [400, 7000],   // 2,070 → 10,000
  '11': [400, 7000],   // 2021 순위 → 2025 순위
  '12': [400, 7000],   // 사물 하나 → 부분마다 뜻
  '13': [2000],        // 탑승권(정지)
  '14': [600, 3000],   // 퀘스트 창 → STAGE CLEAR
  '15': [900, 2600],   // 떨어짐 → 튕겨 나감
  '16': [600, 2600],   // 글자가 떨어지는 중 → 다 선 제목
  '17': [600, 3000],   // 매끈한 기본 화면 → 재질 바탕 · 종이 조각 제목
  '18': [400, 2000],   // 층이 내려오는 중 → 네 겹
  '19': [600, 3300],   // 빽빽한 장표 → 제목 한 줄과 사물 하나
  '20': [2000],        // 불꽃이 가장 많은 순간(16:9)
  '21': [1200],        // 글자 열차가 들어오는 중(16:9)
  '22': [900, 4000],   // 한 방울 → 네 단계
  '23': [1500],        // 쿵 내려앉아 먼지(16:9)
  '24': [900, 3200],   // 획 조각 → 맞춰진 글자
  '25': [900, 3500],   // 띠가 갈라지는 중 → 다 갈라짐
  '26': [2200, 4000],  // 섞인 점 → 무리로 갈라짐
  '27': [1800, 3500],  // 2번만 밝음 → 3번만 밝음
  '28': [800, 5000],   // 3월 → 1년
  '29': [400, 4000],   // 지금 값 → 바뀐 값
  '30': [400, 2600],   // 표 → 동그라미 · 손글씨
  '31': [600, 5000],   // 질문 → 답
  '32': [2200, 6500],  // ㅁ 속으로 들어감 → Go
  '33': [600, 1500],   // 첫 판 → 사선 판이 쓸고 지나가는 중
  '34': [900, 4000],   // 선이 모이는 중 → 한 창구
  '35': [300, 3000],   // 흩어진 카드 → 부채
  '36': [1800, 4300],  // 쌓인 학교 → 한 장의 제목(주황 원은 점으로)
  '37': [400, 4000],   // 지금 문구 → 돌고 난 뒷면 문구
  '38': [300, 4000],   // 흐린 낱말 → 렌즈 속 아이 2,140명
  '39': [4000],        // 뒷장이 줄지어 지나가는 중(16:9)
};
const W = 640, H = 360, PAD = 18, GAP = 46;
const layout = (shots, ar) => {
  if (shots.length === 1 && ar > 1.7) return { w: W, h: H, pad: 0 };               // 16:9 영상형: 꽉 채움
  const n = shots.length, maxW = (W - PAD * 2 - GAP * (n - 1)) / n, maxH = H - PAD * 2;
  const w = Math.min(maxW, maxH * ar); return { w, h: w / ar, pad: PAD };
};
const page = (shots, ar) => {
  const { w, h, pad } = layout(shots, ar);
  const arrow = '<svg width="' + GAP + '" height="28" viewBox="0 0 46 28"><path d="M9 14h24M25 6l8 8-8 8" fill="none" stroke="#7A7F88" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const img = s => '<img src="data:image/png;base64,' + s.toString('base64') + '" style="width:' + w + 'px;height:' + h + 'px;' +
    (pad ? 'border-radius:10px;box-shadow:0 10px 22px -12px rgba(0,0,0,.45),0 0 0 1px rgba(0,0,0,.06)' : '') + '">';
  return '<!doctype html><html><body style="margin:0;width:' + W + 'px;height:' + H + 'px;background:#E9E5DD;display:flex;align-items:center;justify-content:center">' +
    shots.map(img).join(arrow) + '</body></html>';
};
(async () => {
  const only = process.argv.slice(2).map(n => String(n).padStart(2, '0'));
  const nums = Object.keys(PICK).filter(n => !only.length || only.includes(n));
  const b = await chromium.launch(process.env.CHROME ? { executablePath: process.env.CHROME } : {});
  const out = await b.newPage({ viewport: { width: W, height: H } });
  for (const n of nums) {
    const p = await b.newPage({ viewport: { width: 1600, height: 956 } });
    await p.route('**/*', r => /^(file|data|blob):/.test(r.request().url()) ? r.continue() : r.abort());
    await p.goto('file://' + path.join(ROOT, 'wow', n + '.html') + '#2');
    const el = p.locator('.slide.w2 .stagebox .demo').first();
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
    const shots = [];   // 장면마다 R(다시 재생)로 처음부터 돌려 그 시각에 찍는다: 앞 장면 찍는 시간이 뒤 장면을 밀지 않게
    for (const ms of PICK[n]) { await p.keyboard.press('r'); await p.waitForTimeout(ms); shots.push(await el.screenshot()); }
    const bb = await el.boundingBox(); await p.close();
    await out.setContent(page(shots, bb.width / bb.height)); await out.waitForTimeout(50);
    await out.screenshot({ path: path.join(ROOT, 'wow', 'thumbs', n + '-2.jpg'), type: 'jpeg', quality: 85 });
    process.stdout.write(n + ' ');
  }
  await b.close(); console.log('\nwow/thumbs/{번호}-2.jpg', nums.length);
})();
