# 와우 포인트 32 줌 스루: '고맙습니다.' · 'Go' 글자 윤곽을 Gothic A1 Black(fonts/GothicA1-900.woff2)에서 뽑아
# src/wow/page.html 의 THRU_GLYPH 상수(JS) 한 줄로 찍는다. '맙'은 ㅁ(바깥·안쪽 윤곽)과 나머지(ㅏ·ㅂ)로 나눈다.
# 좌표는 글꼴 단위(1024, y 위로). 실행: python3 scripts/thru_glyphs.py  (fontTools · brotli 필요)
import json, os
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
f = TTFont(os.path.join(ROOT, 'fonts', 'GothicA1-900.woff2'))
gs, cm = f.getGlyphSet(), f.getBestCmap()

def contours(ch):
    p = DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(p)
    out, cur = [], None
    for op, args in p.value:
        if op == 'moveTo': cur = [('M', args)]; out.append(cur)
        elif op == 'closePath' or op == 'endPath': pass
        else: cur.append((op, args))
    return out, gs[cm[ord(ch)]].width

def d_of(cs):
    s = []
    for c in cs:
        start = c[0][1][0]; s.append('M%d %d' % start); prev = start
        for op, a in c[1:]:
            if op == 'lineTo': s.append('L%d %d' % a[0]); prev = a[0]
            elif op == 'qCurveTo':      # TrueType: 이어진 제어점 사이에 중간점을 넣어 Q 로 푼다
                pts = list(a)
                if pts[-1] is None: pts = pts[:-1]
                for i in range(len(pts) - 1):
                    c1 = pts[i]; e = pts[i + 1] if i == len(pts) - 2 else ((pts[i][0] + pts[i + 1][0]) / 2, (pts[i][1] + pts[i + 1][1]) / 2)
                    s.append('Q%d %d %g %g' % (c1[0], c1[1], e[0], e[1])); prev = e
        s.append('Z')
    return ''.join(s)

def poly(c, n=8):
    """윤곽 하나를 꺾은선 점으로(곡선은 n 조각)"""
    pts = [c[0][1][0]]
    for op, a in c[1:]:
        if op == 'lineTo': pts.append(a[0])
        elif op == 'qCurveTo':
            q = [x for x in a if x is not None]; p0 = pts[-1]
            for i in range(len(q) - 1):
                c1 = q[i]; e = q[i + 1] if i == len(q) - 2 else ((q[i][0] + q[i + 1][0]) / 2, (q[i][1] + q[i + 1][1]) / 2)
                for k in range(1, n + 1):
                    t = k / n; pts.append(((1 - t) ** 2 * p0[0] + 2 * (1 - t) * t * c1[0] + t * t * e[0], (1 - t) ** 2 * p0[1] + 2 * (1 - t) * t * c1[1] + t * t * e[1]))
                p0 = e
    return [round(v) for p in pts for v in p]

def bbox(c):
    xs = [p[0] for op, a in c for p in a if p is not None]; ys = [p[1] for op, a in c for p in a if p is not None]
    return min(xs), max(xs), min(ys), max(ys)

chars = []
for ch in '고맙습니다.':
    cs, w = contours(ch)
    if ch == '맙':
        # ㅁ = 왼쪽 위에서 서로 포개진 두 윤곽(큰 것이 바깥)
        tl = sorted([c for c in cs if bbox(c)[1] < w * .62 and bbox(c)[2] > 300], key=lambda c: -(bbox(c)[1] - bbox(c)[0]))
        assert len(tl) == 2, len(tl)
        rest = [c for c in cs if c not in tl]
        chars.append({'ch': ch, 'w': w, 'd': d_of(rest), 'mo': poly(tl[0]), 'mi': poly(tl[1])})
    else:
        chars.append({'ch': ch, 'w': w, 'd': d_of(cs)})
go, gw = [], 0
for ch in 'Go':
    cs, w = contours(ch); go.append({'x': gw, 'd': d_of(cs)}); gw += w
print('const THRU_GLYPH = ' + json.dumps({'chars': chars, 'go': go, 'goW': gw}, ensure_ascii=False, separators=(',', ':')) + ';')
