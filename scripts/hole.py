# 줌 스루(와우 32) 재료 손질: 그림 속 마젠타(#FF00FF) 구멍을 투명하게 뚫고, 16:9 로 자르고, 구멍 자리(%)를 잰다.
#   python3 scripts/hole.py 원본.png 결과.webp [--crop 위쪽px] [--key-bg "#1C2554"] [--pad]
#   --crop N    : 1536×1024 같은 3:2 그림을 위에서 N px 내려 16:9(높이 = 폭 × 9/16)로 자른다. 생략하면 가운데로 자름
#   --key-bg C  : 바탕색 C 도 투명하게(바탕이 단색인 앞 겹을 다음 겹 위에 얹을 때)
#   --pad       : 정사각 그림(1024×1024 등)을 16:9 화면 가운데에 놓는다(시계 · 해처럼 사물 하나짜리)
#   --bg C      : 투명한 바탕을 색 C 로 채운다. 가운데 겹은 꼭 채울 것(비어 있으면 그 너머 깊은 겹이 미리 비친다)
# 출력: 엔진에 그대로 넣을 hole 값 → { x, y, w, h } (구멍 중심 · 크기, 그림 기준 %)
import sys, argparse
from PIL import Image

ap = argparse.ArgumentParser()
ap.add_argument('src'); ap.add_argument('out')
ap.add_argument('--crop', type=int); ap.add_argument('--key-bg'); ap.add_argument('--pad', action='store_true'); ap.add_argument('--bg')
ap.add_argument('--tol', type=int, default=90, help='마젠타로 볼 거리(색 차이 합). 가장자리 분홍 테가 남으면 키운다')
a = ap.parse_args()

im = Image.open(a.src).convert('RGBA')
W, H = im.size
if a.pad:
    h2 = H; w2 = round(h2 * 16 / 9)
    c = Image.new('RGBA', (w2, h2), (0, 0, 0, 0)); c.paste(im, ((w2 - W) // 2, 0)); im = c
elif abs(W / H - 16 / 9) > .01:
    h2 = round(W * 9 / 16); y0 = a.crop if a.crop is not None else (H - h2) // 2
    im = im.crop((0, y0, W, y0 + h2))
W, H = im.size

def hexrgb(s): s = s.lstrip('#'); return tuple(int(s[i:i + 2], 16) for i in (0, 2, 4))
bg = hexrgb(a.key_bg) if a.key_bg else None
if a.bg:
    base = Image.new('RGBA', im.size, hexrgb(a.bg) + (255,)); base.alpha_composite(im); im = base
px = im.load(); xs = []; ys = []
for y in range(H):
    for x in range(W):
        r, g, b, al = px[x, y]
        d = abs(r - 255) + g + abs(b - 255)          # 마젠타와의 거리
        if d < a.tol or (r > 150 and b > 150 and g < 110 and abs(r - b) < 70):   # 잉크선과 섞인 분홍 테까지
            px[x, y] = (0, 0, 0, 0); xs.append(x); ys.append(y)
        elif bg and abs(r - bg[0]) + abs(g - bg[1]) + abs(b - bg[2]) < 40:
            px[x, y] = (0, 0, 0, 0)
im.save(a.out, quality=90) if a.out.endswith('.webp') else im.save(a.out)
if xs:
    # 구멍 = 가장 큰 마젠타 덩어리의 둘레 상자(구멍 하나만 칠하게 그림을 받는다)
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    print('hole: { x: %.2f, y: %.2f, w: %.2f, h: %.2f }   // %s, %d×%d' % ((x0 + x1) / 2 / W * 100, (y0 + y1) / 2 / H * 100, (x1 - x0) / W * 100, (y1 - y0) / H * 100, a.out, W, H))
else:
    print('구멍(마젠타) 없음 — 마지막 겹이면 정상', a.out, W, H)
