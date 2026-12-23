# 선과 글자 장표(단정한 분위기의 세부 분위기: 정중한 · 신뢰감 · 약간 귀여운 · 재밌는) — 표지 + 본문 한 쌍 = 참고 장표 한 회차
#  원본: src/linetype/{번호}.html (장표 CSS · 표지 · 본문, 손으로 쓴다) + data/linetype.json (설명 · 색 · 글꼴 · 쓰는 법)
#        src/linetype/frame.css (참고 장표 페이지 틀, #96 과 같은 틀)
#  만드는 것: src/{번호}/page.html · src/{번호}/build.json → 이어서 build.py(refs/) · light.py(light/) · thumb.js(thumbs/)
#  장표 CSS 약속: '.@P' = 이 회차의 접두어(lt번호), '24u' = 가상 화면 1600 × 900 기준 24단위(calc(var(--u)*24)).
#               등장은 e-up · e-fade · e-dx(왼쪽부터 긋기) · e-dxc(가운데부터) · e-dy(위부터) · e-dyb(아래부터) · e-clip(가운데부터 열림)
#               · e-clipd(위부터 열림) · e-clipr(왼쪽부터 열림) · e-draw(SVG 선, pathLength="1") · e-grow(아래 기준으로 커짐), 늦춤은 style="--d:.4s"
# 실행: python3 scripts/linetype.py [번호 …]   (없으면 전부) · 갤러리에 올리기는 맨 아래 --rounds
import html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E = lambda s: html.escape(str(s), quote=True)
META = json.load(open(os.path.join(ROOT, 'data', 'linetype.json'), encoding='utf-8'))
SUBS = META['subtones']; PAIRS = META['pairs']
FRAME = open(os.path.join(ROOT, 'src', 'linetype', 'frame.css'), encoding='utf-8').read()
BASE = 'https://szxv7704-dot.github.io/design-reference-gallery/'

def units(css):
    return re.sub(r'(?<![\w#.-])(-?(?:\d*\.)?\d+)u\b', lambda m: 'calc(var(--u)*%s)' % m.group(1), css)

COMMON = '''
.@P{position:relative;width:100%;max-width:100%;aspect-ratio:16/9;container-type:inline-size;overflow:hidden;background:var(--bg);color:var(--ink);word-break:keep-all;line-height:1.35;-webkit-font-smoothing:antialiased;cursor:pointer}
.@P *{box-sizing:border-box;margin:0;padding:0}
.@P-s{position:absolute;inset:0;--u:calc(100cqw / 1600);display:none}
.@P-s.on{display:block}
.@P .a{position:absolute}
.@P i,.@P em{font-style:normal}
.@P .e-dx{transform-origin:left center}.@P .e-dxc{transform-origin:center}.@P .e-dy{transform-origin:center top}.@P .e-dyb,.@P .e-grow{transform-origin:center bottom}
.@P-s .e-up,.@P-s .e-fade,.@P-s .e-dx,.@P-s .e-dxc,.@P-s .e-dy,.@P-s .e-dyb,.@P-s .e-clip,.@P-s .e-clipd,.@P-s .e-clipr,.@P-s .e-grow{opacity:0}
.@P-s .e-draw{stroke-dasharray:1;stroke-dashoffset:1}
.@P-s.run .e-up{animation:@P-up .8s cubic-bezier(.2,.7,.2,1) var(--d,0s) both}
.@P-s.run .e-fade{animation:@P-fade .8s ease var(--d,0s) both}
.@P-s.run .e-dx,.@P-s.run .e-dxc{animation:@P-dx .7s cubic-bezier(.45,0,.2,1) var(--d,0s) both}
.@P-s.run .e-dy,.@P-s.run .e-dyb{animation:@P-dy .8s cubic-bezier(.45,0,.2,1) var(--d,0s) both}
.@P-s.run .e-grow{animation:@P-grow .9s cubic-bezier(.2,.7,.2,1) var(--d,0s) both}
.@P-s.run .e-clip{animation:@P-clip 1.1s cubic-bezier(.45,0,.2,1) var(--d,0s) both}
.@P-s.run .e-clipd{animation:@P-clipd .9s cubic-bezier(.45,0,.2,1) var(--d,0s) both}
.@P-s.run .e-clipr{animation:@P-clipr .8s cubic-bezier(.45,0,.2,1) var(--d,0s) both}
.@P-s.run .e-draw{animation:@P-draw .9s cubic-bezier(.45,0,.2,1) var(--d,0s) both}
@keyframes @P-up{from{opacity:0;transform:translateY(calc(var(--u)*18))}to{opacity:1;transform:none}}
@keyframes @P-fade{from{opacity:0}to{opacity:1}}
@keyframes @P-dx{from{opacity:1;transform:scaleX(0)}to{opacity:1;transform:none}}
@keyframes @P-dy{from{opacity:1;transform:scaleY(0)}to{opacity:1;transform:none}}
@keyframes @P-grow{from{opacity:0;transform:scale(.72)}to{opacity:1;transform:none}}
@keyframes @P-clip{from{opacity:1;clip-path:inset(50% 50%)}to{opacity:1;clip-path:inset(0)}}
@keyframes @P-clipd{from{opacity:1;clip-path:inset(0 0 100% 0)}to{opacity:1;clip-path:inset(0)}}
@keyframes @P-clipr{from{opacity:1;clip-path:inset(0 100% 0 0)}to{opacity:1;clip-path:inset(0)}}
@keyframes @P-draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
/* 움직임 줄이기: 등장 없이 끝 화면 */
@media (prefers-reduced-motion:reduce){.@P-s *,.@P-s *::before,.@P-s *::after{animation:none!important;opacity:1!important;stroke-dashoffset:0!important}}
'''

RUN_JS = '''(function(){
  // 표지 ↔ 본문: @PShow('body') · 장표를 누르면 바뀐다. 주소에 ?v=body 또는 #body 면 본문부터
  var R = document.getElementById('@P'), S = R.querySelectorAll('.@P-s'), ready = false, cur = '';
  function show(v){
    cur = v; R.setAttribute('data-cur', v);
    S.forEach(function(s){ var on = s.getAttribute('data-v') === v; s.classList.toggle('on', on); s.classList.remove('run');
      if (on && ready){ void s.offsetWidth; s.classList.add('run'); } });
    try { R.dispatchEvent(new CustomEvent('lt:show', { detail: v })); } catch (e) {}
  }
  window.@PShow = show;
  R.addEventListener('click', function(){ show(cur === 'cover' ? 'body' : 'cover'); });
  var q = new URLSearchParams(location.search);
  show(q.get('v') === 'body' || location.hash === '#body' ? 'body' : 'cover');
  // 글꼴이 다 온 뒤에 한 번 등장(글꼴이 바뀌며 흔들리지 않게)
  (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(function(){ ready = true; show(cur); });
})();'''

def parts(no):
    s = open(os.path.join(ROOT, 'src', 'linetype', '%d.html' % no), encoding='utf-8').read()
    css = re.search(r'<style>(.*?)</style>', s, re.S).group(1).strip('\n')
    sec = {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(r'<section data-v="(\w+)" aria-label="([^"]*)">(.*?)</section>', s, re.S)}
    return css, sec

def slide_css(no, css):
    P = 'lt%d' % no
    return units((COMMON + '\n' + css).replace('@P', P)).strip()

def slides_html(no, sec):
    P = 'lt%d' % no
    out = []
    for v in ('cover', 'body'):
        label, body = sec[v]
        body = re.sub(r'style="([^"]*)"', lambda m: 'style="%s"' % units(m.group(1)), body.strip('\n').replace('@P', P))   # 인라인 style 의 u 단위도
        out.append('<div class="%s-s" data-v="%s" aria-label="%s">%s</div>' % (P, v, E(label), body))
    return '<div class="%s" id="%s" data-slide>\n%s\n</div>' % (P, P, '\n'.join(out))

def gf_link(m):
    return '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?%s&display=swap">' % '&'.join('family=' + f for f in m['gf'])

def page(m):
    no = m['no']; P = 'lt%d' % no; sub = SUBS[m['sub']]
    css, sec = parts(no); scss = slide_css(no, css); sh = slides_html(no, sec); js = RUN_JS.replace('@P', P)
    pal = ' · '.join('<span class="sw" style="background:%s"></span>%s %s' % (h, h, E(n)) for h, n in m['palette'])
    notes = ''.join('<div><b>%s</b><p>%s</p></div>' % (E(h), E(p)) for h, p in m['notes'])
    uses = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(E(x) for x in u) for u in m['uses'])
    ppt = ''.join('<li>%s</li>' % x for x in m['ppt'])   # 손으로 쓴 글(굵게 <b> 허용)
    pair = [x for x in PAIRS if x['sub'] == m['sub'] and x['no'] != no]
    return '''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>레퍼런스 #%(no)d %(name)s</title>
<style>
/*@@FONTS@@*/
%(frame)s
.lt-tag{display:inline-block;font-size:12px;font-weight:700;padding:2px 10px;border-radius:999px;border:1px solid var(--pg-line);margin-right:6px;background:var(--pg-panel)}
.pick .btn[data-v]{min-width:64px}
.stage-frame [data-slide]{display:block}
</style>
<style id="%(P)s-css">
%(scss)s
</style>
</head>
<body>
<main class="pg">
  <header class="pg-top">
    <div class="pg-kicker">REFERENCE %(no)d · 표지 + 본문 · 선과 글자 · 단정한 › %(subname)s · 등장 1회 · 가상 예시</div>
    <h1>%(name)s</h1>
    <p class="pg-lead">%(lead)s</p>
    <p><span class="lt-tag">단정한 › %(subname)s</span><span class="lt-tag">바탕 + 글자색 + 포인트 1색</span><span class="lt-tag">그림 없음</span></p>
  </header>
  <section class="stage" aria-label="표지와 본문">
    <p class="stage-hint">좁은 화면에서는 장표를 옆으로 밀어 보세요.</p>
    <div class="stage-frame">%(slides)s</div>
    <div class="pick" role="group" aria-label="보기"><span>보기</span><button class="btn" type="button" data-v="cover" aria-pressed="true">표지</button><button class="btn" type="button" data-v="body" aria-pressed="false">본문</button><span>%(motion)s</span><button class="btn btn-replay" type="button" id="replay">다시 보기</button></div>
  </section>

  <section>
    <h2>설계 메모 <small>NOTES</small></h2>
    <div class="cover-note">%(notes)s</div>
  </section>

  <section class="panel">
    <h2>다른 내용에 쓰기 <small>COPY VARIANTS</small></h2>
    <p>%(uses_lead)s</p>
    <table class="slog"><thead><tr><th>쓰는 자리</th><th>표지 문구</th><th>본문 제목</th></tr></thead><tbody>%(uses)s</tbody></table>
  </section>

  <section class="panel">
    <h2>HTML로 가져다 쓰기 <small>COPY</small></h2>
    <ol class="steps">
      <li>아래 코드는 표지와 본문 두 장을 떼어 낸 완결 코드입니다. 빈 HTML 파일에 붙여 넣으면 같은 장표가 그려지고, 장표를 누르면 표지 ↔ 본문이 바뀝니다(글꼴은 구글 폰트에서 불러옵니다).</li>
      <li>문구는 <code>&lt;div class="%(P)s-s" …&gt;</code> 안의 글자만 바꾸면 됩니다. 크기 · 위치는 CSS의 <code>calc(var(--u)*숫자)</code> — 가상 화면 1600 × 900 기준 숫자입니다.</li>
      <li>색은 맨 위 <code>.%(P)s{--bg · --ink · --acc}</code> 세 개뿐입니다. 포인트 색 <code>--acc</code>는 한 장에 한 곳에만 씁니다.</li>
      <li>등장은 장이 열릴 때 한 번(약 1.5초). 움직임 줄이기 설정이면 바로 끝 화면입니다. AI 채팅에는 링크 대신 이 코드를 붙여 넣고 "이 장표처럼"이라고 요청하세요.</li>
    </ol>
    <div class="code-bar" style="margin-top:14px"><button class="btn" type="button" id="copy">코드 복사</button><span class="msg" id="copy-msg" aria-live="polite"></span></div>
    <pre class="code" id="code" tabindex="0"></pre>
  </section>

  <section class="panel">
    <h2>PPT로 옮기기 <small>POWERPOINT</small></h2>
    <ol class="steps">%(ppt)s<li><b>등장</b>: 선은 [닦아내기](방향은 선이 그어지는 쪽) 0.7초, 글자는 [나타내기 → 떠오르기] 0.8초를 0.1초씩 늦춰 겁니다. 한 장에서 한 번만.</li></ol>
  </section>

  <section class="panel">
    <h2>스펙 <small>SPEC</small></h2>
    <div class="meta">
      <div><b>색</b>%(pal)s</div>
      <div><b>글꼴</b>%(fonts_desc)s. 이 페이지는 쓰인 글자만 내장</div>
      <div><b>세부 분위기</b>단정한 › %(subname)s — %(subdesc)s</div>
      <div><b>난이도</b>%(diff)s</div>
      <div><b>짝</b>같은 세부 분위기의 다른 한 쌍: %(pair)s · 묶음 전체는 컨셉 정하기의 표현 방식 '선과 글자'</div>
    </div>
  </section>
</main>
<script id="%(P)s-js">
%(js)s
</script>
<script>
(function(){
  var css = document.getElementById('%(P)s-css').textContent.replace(/^\\n+|\\s+$/g, '');
  var js = document.getElementById('%(P)s-js').textContent.replace(/^\\n+|\\s+$/g, '');
  var R = document.getElementById('%(P)s'), html = R.outerHTML.replace(/ class="%(P)s-s on( run)?"/g, ' class="%(P)s-s"').replace(/ data-cur="\\w+"/, '');
  var code = '<!-- 레퍼런스 #%(no)d %(name)s — 표지 + 본문(누르면 바뀜) -->\\n<meta charset="utf-8">\\n' + %(gf)s + '\\n<style>\\n' + css + '\\n</style>\\n\\n' + html + '\\n\\n<script>\\n' + js + '\\n</scr' + 'ipt>\\n';
  var pre = document.getElementById('code'); pre.textContent = code;
  var msg = document.getElementById('copy-msg');
  function sel(){ var r = document.createRange(); r.selectNodeContents(pre); var s = getSelection(); s.removeAllRanges(); s.addRange(r); msg.textContent = '복사가 막혀 전체 선택했습니다. Ctrl+C로 복사하세요.'; }
  document.getElementById('copy').addEventListener('click', function(){ try { navigator.clipboard.writeText(code).then(function(){ msg.textContent = '복사했습니다.'; }, sel); } catch(e){ sel(); } });
  var B = document.querySelectorAll('.pick .btn[data-v]');
  function mark(v){ B.forEach(function(b){ b.setAttribute('aria-pressed', b.getAttribute('data-v') === v); }); }
  B.forEach(function(b){ b.addEventListener('click', function(){ window.%(P)sShow(b.getAttribute('data-v')); }); });
  R.addEventListener('lt:show', function(e){ mark(e.detail); });
  mark(R.getAttribute('data-cur'));
  document.getElementById('replay').addEventListener('click', function(){ window.%(P)sShow(R.getAttribute('data-cur') || 'cover'); });
  window.%(P)sCode = code;
})();
</script>
</body></html>
''' % dict(no=no, P=P, name=E(m['name']), frame=FRAME.strip(), scss=scss, subname=E(sub['name']), subdesc=E(sub['desc']), lead=E(m['lead']), slides=sh,
           motion=E(m['motion']), notes=notes, uses_lead=E(m['uses_lead']), uses=uses, ppt=ppt, pal=pal, fonts_desc=E(m['fonts_desc']), diff=E(m['difficulty']),
           pair=' · '.join('<a href="%d.html">#%d %s</a>' % (x['no'], x['no'], E(x['name'])) for x in pair) or '—', js=js, gf=json.dumps(gf_link(m)))

def write(m):
    d = os.path.join(ROOT, 'src', str(m['no'])); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'page.html'), 'w', encoding='utf-8').write(page(m))
    open(os.path.join(d, 'build.json'), 'w', encoding='utf-8').write(json.dumps({'fonts': m['fonts'], 'assets': {}, 'vendor': []}, ensure_ascii=False, indent=1) + '\n')

if __name__ == '__main__' and '--rounds' not in sys.argv:
    want = {int(a) for a in sys.argv[1:]}
    for m in PAIRS:
        if want and m['no'] not in want: continue
        write(m); print(m['no'], m['name'])

# ── 갤러리에 올리기: data/rounds.json 에 회차를 넣거나 고친다(표지 + 본문 한 쌍 = 한 회차, 역할은 '표지') ──
#  python3 scripts/linetype.py --rounds   (build.py · light.py · 썸네일을 만든 뒤에. v = md5(원본 + 썸네일) 앞 8자리)
def token(m):
    """표지별 덱(deck.html?cover=번호)에서 공용 본문에 입힐 색 · 글꼴 — light.py 가 covers.json 과 같은 방식으로 푼다"""
    fams = list(dict.fromkeys(f for f, w in m['fonts']))
    return {'bg': m['palette'][0][0], 'ink': m['palette'][1][0], 'base': m['palette'][1][0], 'accent': m['palette'][2][0],
            'title': fams[0], 'body': fams[1] if len(fams) > 1 else fams[0], 'num': fams[-1]}
def register(date):
    import hashlib
    rp = os.path.join(ROOT, 'data', 'rounds.json'); rounds = json.load(open(rp, encoding='utf-8'))
    for m in PAIRS:
        no = m['no']; f = os.path.join(ROOT, 'refs', '%d.html' % no); t = os.path.join(ROOT, 'thumbs', '%d.jpg' % no)
        old = next((r for r in rounds if int(r['no']) == no), None)
        e = {'no': no, 'date': (old or {}).get('date', date), 'type': '선과 글자', 'role': '표지', 'use': '발표 덱', 'motion': '모션', 'domain': m['domain'],
             'title': '레퍼런스 #%d %s' % (no, m['name']), 'topic': m['topic'], 'summary': m['lead'], 'takeaway': m['takeaway'],
             'style': m['style'], 'tone': m['tone'], 'palette': [h for h, n in m['palette']], 'fonts': m['fonts_desc'], 'difficulty': m['difficulty'],
             'series': '선과 글자', 'mood': '단정한', 'subtone': SUBS[m['sub']]['name'], 'pair_body': True,
             'file': 'refs/%d.html' % no, 'thumb': 'thumbs/%d.jpg' % no, 'body_thumb': 'thumbs/%d-body.jpg' % no,
             'v': hashlib.md5(open(f, 'rb').read() + (open(t, 'rb').read() if os.path.exists(t) else b'')).hexdigest()[:8]}
        if old: rounds[rounds.index(old)] = e
        else: rounds.append(e)
    rounds.sort(key=lambda r: int(r['no']))
    open(rp, 'w', encoding='utf-8').write(json.dumps(rounds, ensure_ascii=False, indent=1) + '\n')
    print('rounds.json', len(PAIRS), '회차')
if __name__ == '__main__' and '--rounds' in sys.argv:
    import datetime
    register(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d'))
