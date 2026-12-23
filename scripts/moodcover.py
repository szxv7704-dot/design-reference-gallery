# 분위기 표지(#134~): 주제가 아니라 분위기로 고르는 발표 첫 장. 어떤 업무 주제에도 쓰도록 표지 한 장만 만든다(본문 짝 없음)
#  원본: src/moodcover/{번호}.html (표지 CSS + <section data-v="cover">, 손으로 쓴다) + data/moodcover.json (설명 · 색 · 글꼴 · 쓰는 법)
#        페이지 틀은 선과 글자와 같은 src/linetype/frame.css
#  만드는 것: src/{번호}/page.html · src/{번호}/build.json → 이어서 build.py(refs/) · light.py(light/) · thumb.js(thumbs/)
#  CSS 약속: '.@P' = 이 회차의 접두어(mc번호), '24u' = 가상 화면 1600 × 900 기준 24단위(calc(var(--u)*24)).
#           무대 안 요소는 모두 absolute. 등장은 class="a" + --an(키프레임 @P-이름) · --du · --ez · --d(늦춤)
# 실행: python3 scripts/moodcover.py [번호 …]   (없으면 전부)
#       python3 scripts/moodcover.py --all     (원본 → refs · light · 썸네일 → rounds.json → 화면까지 한 번에. 브라우저 · fontTools 가 있는 PC에서)
#       python3 scripts/moodcover.py --rounds  (썸네일을 만든 뒤 rounds.json 에 올리기)
import html, json, os, re, subprocess, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from linetype import units, FRAME, BASE
E = lambda s: html.escape(str(s), quote=True)
META = json.load(open(os.path.join(ROOT, 'data', 'moodcover.json'), encoding='utf-8'))
MOODS = META['moods']; COVERS = META['covers']
SERIES = '분위기 표지'

COMMON = '''
.@P{position:relative;width:100%;max-width:100%;aspect-ratio:16/9;container-type:inline-size;overflow:hidden;word-break:keep-all;line-height:1.35;-webkit-font-smoothing:antialiased;cursor:pointer}
.@P *{box-sizing:border-box}
.@P-s{position:absolute;inset:0;--u:calc(100cqw / 1600)}
.@P-s *{position:absolute;margin:0}
.@P-s br,.@P-s b,.@P-s em,.@P-s span.in{position:static}
.@P-s i,.@P-s em{font-style:normal}
.@P-s.run .a{animation:var(--an) var(--du,.7s) var(--ez,cubic-bezier(.2,.7,.2,1)) var(--d,0s) both}
@keyframes @P-fade{from{opacity:0}}
/* 움직임 줄이기: 등장 없이 끝 화면 */
@media (prefers-reduced-motion:reduce){.@P-s *{animation:none!important}}
'''

RUN_JS = '''(function(){
  // 표지 한 장: 글꼴이 다 온 뒤 한 번 등장, 누르면 다시 등장(@PPlay())
  var R = document.getElementById('@P'), S = R.querySelector('.@P-s');
  function play(){ S.classList.remove('run'); void S.offsetWidth; S.classList.add('run'); }
  window.@PPlay = play;
  R.addEventListener('click', play);
  (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(play);
})();'''

def parts(no):
    s = open(os.path.join(ROOT, 'src', 'moodcover', '%d.html' % no), encoding='utf-8').read()
    css = re.search(r'<style>(.*?)</style>', s, re.S).group(1).strip('\n')
    m = re.search(r'<section data-v="cover" aria-label="([^"]*)">(.*?)</section>', s, re.S)
    return css, m.group(1), m.group(2)

def slide(no, css, label, body):
    P = 'mc%d' % no
    scss = units((COMMON + '\n' + css).replace('@P', P)).strip()
    body = re.sub(r'style="([^"]*)"', lambda m: 'style="%s"' % units(m.group(1)), body.strip('\n').replace('@P', P))
    return scss, '<div class="%s" id="%s" data-slide>\n<div class="%s-s" data-v="cover" aria-label="%s">%s</div>\n</div>' % (P, P, P, E(label), body)

def gf_link(m):
    return '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?%s&display=swap">' % '&'.join('family=' + f for f in m['gf'])

def page(m):
    no = m['no']; P = 'mc%d' % no
    css, label, body = parts(no); scss, sh = slide(no, css, label, body); js = RUN_JS.replace('@P', P)
    pal = ' · '.join('<span class="sw" style="background:%s"></span>%s %s' % (h, h, E(n)) for h, n in m['palette'])
    notes = ''.join('<div><b>%s</b><p>%s</p></div>' % (E(h), E(p)) for h, p in m['notes'])
    uses = ''.join('<tr><td>%s</td><td>%s</td><td>%s</td></tr>' % tuple(E(x) for x in u) for u in m['uses'])
    ppt = ''.join('<li>%s</li>' % x for x in m['ppt'])   # 손으로 쓴 글(굵게 <b> 허용)
    same = [x for x in COVERS if x['mood'] == m['mood'] and x['no'] != no]
    return '''<!doctype html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>레퍼런스 #%(no)d %(name)s</title>
<style>
/*@@FONTS@@*/
%(frame)s
.mc-tag{display:inline-block;font-size:12px;font-weight:700;padding:2px 10px;border-radius:999px;border:1px solid var(--pg-line);margin-right:6px;background:var(--pg-panel)}
.stage-frame [data-slide]{display:block}
</style>
<style id="%(P)s-css">
%(scss)s
</style>
</head>
<body>
<main class="pg">
  <header class="pg-top">
    <div class="pg-kicker">REFERENCE %(no)d · 표지 · 분위기 표지 · %(mood)s › %(tag)s · 등장 1회 · 가상 예시</div>
    <h1>%(name)s</h1>
    <p class="pg-lead">%(lead)s</p>
    <p><span class="mc-tag">%(mood)s › %(tag)s</span><span class="mc-tag">바탕 + 글자색 + 포인트 1색</span><span class="mc-tag">어떤 주제에도</span></p>
  </header>
  <section class="stage" aria-label="표지">
    <p class="stage-hint">좁은 화면에서는 장표를 옆으로 밀어 보세요.</p>
    <div class="stage-frame">%(slides)s</div>
    <div class="pick" role="group" aria-label="보기"><span>%(motion)s</span><button class="btn btn-replay" type="button" id="replay">다시 보기</button></div>
  </section>

  <section>
    <h2>설계 메모 <small>NOTES</small></h2>
    <div class="cover-note">%(notes)s</div>
  </section>

  <section class="panel">
    <h2>다른 내용에 쓰기 <small>COPY VARIANTS</small></h2>
    <p>%(uses_lead)s</p>
    <table class="slog"><thead><tr><th>쓰는 자리</th><th>제목</th><th>작은 줄</th></tr></thead><tbody>%(uses)s</tbody></table>
  </section>

  <section class="panel">
    <h2>HTML로 가져다 쓰기 <small>COPY</small></h2>
    <ol class="steps">
      <li>아래 코드는 표지 한 장을 떼어 낸 완결 코드입니다. 빈 HTML 파일에 붙여 넣으면 같은 표지가 그려지고, 표지를 누르면 등장이 다시 재생됩니다(글꼴은 구글 폰트에서 불러옵니다).</li>
      <li>문구는 <code>&lt;div class="%(P)s-s" …&gt;</code> 안의 글자만 바꾸면 됩니다. 크기 · 위치는 CSS의 <code>calc(var(--u)*숫자)</code> — 가상 화면 1600 × 900 기준 숫자입니다.</li>
      <li>이 표지 뒤 본문은 <a href="../deck.html?cover=%(no)d">표지별 덱</a>처럼 공용 본문에 이 표지의 색 · 글꼴을 입혀 이어 갑니다.</li>
      <li>등장은 장이 열릴 때 한 번. 움직임 줄이기 설정이면 바로 끝 화면입니다. AI 채팅에는 링크 대신 이 코드를 붙여 넣고 "이 표지처럼"이라고 요청하세요.</li>
    </ol>
    <div class="code-bar" style="margin-top:14px"><button class="btn" type="button" id="copy">코드 복사</button><span class="msg" id="copy-msg" aria-live="polite"></span></div>
    <pre class="code" id="code" tabindex="0"></pre>
  </section>

  <section class="panel">
    <h2>PPT로 옮기기 <small>POWERPOINT</small></h2>
    <ol class="steps">%(ppt)s</ol>
  </section>

  <section class="panel">
    <h2>스펙 <small>SPEC</small></h2>
    <div class="meta">
      <div><b>색</b>%(pal)s</div>
      <div><b>글꼴</b>%(fonts_desc)s. 이 페이지는 쓰인 글자만 내장</div>
      <div><b>분위기</b>%(mood)s › %(tag)s — %(mooddesc)s</div>
      <div><b>난이도</b>%(diff)s</div>
      <div><b>같은 분위기</b>%(same)s · 묶음 전체는 컨셉 정하기의 갖춘 범위 '표지'</div>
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
  var R = document.getElementById('%(P)s'), html = R.outerHTML.replace(/ class="%(P)s-s run"/g, ' class="%(P)s-s"');
  var code = '<!-- 레퍼런스 #%(no)d %(name)s — 표지(누르면 다시 등장) -->\\n<meta charset="utf-8">\\n' + %(gf)s + '\\n<style>\\n' + css + '\\n</style>\\n\\n' + html + '\\n\\n<script>\\n' + js + '\\n</scr' + 'ipt>\\n';
  var pre = document.getElementById('code'); pre.textContent = code;
  var msg = document.getElementById('copy-msg');
  function sel(){ var r = document.createRange(); r.selectNodeContents(pre); var s = getSelection(); s.removeAllRanges(); s.addRange(r); msg.textContent = '복사가 막혀 전체 선택했습니다. Ctrl+C로 복사하세요.'; }
  document.getElementById('copy').addEventListener('click', function(){ try { navigator.clipboard.writeText(code).then(function(){ msg.textContent = '복사했습니다.'; }, sel); } catch(e){ sel(); } });
  document.getElementById('replay').addEventListener('click', function(){ window.%(P)sPlay(); });
  window.%(P)sCode = code;
})();
</script>
</body></html>
''' % dict(no=no, P=P, name=E(m['name']), frame=FRAME.strip(), scss=scss, mood=E(m['mood']), tag=E(m['tag']), mooddesc=E(MOODS[m['mood']]), lead=E(m['lead']), slides=sh,
           motion=E(m['motion']), notes=notes, uses_lead=E(m['uses_lead']), uses=uses, ppt=ppt, pal=pal, fonts_desc=E(m['fonts_desc']), diff=E(m['difficulty']),
           same=' · '.join('<a href="%d.html">#%d %s</a>' % (x['no'], x['no'], E(x['name'])) for x in same) or '—', js=js, gf=json.dumps(gf_link(m)))

def write(m):
    d = os.path.join(ROOT, 'src', str(m['no'])); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'page.html'), 'w', encoding='utf-8').write(page(m))
    open(os.path.join(d, 'build.json'), 'w', encoding='utf-8').write(json.dumps({'fonts': m['fonts'], 'assets': {}, 'vendor': []}, ensure_ascii=False, indent=1) + '\n')

def token(m):
    """표지별 덱(deck.html?cover=번호)에서 공용 본문에 입힐 색 · 글꼴 — light.py · site.py 가 covers.json 과 같은 방식으로 푼다"""
    fams = list(dict.fromkeys(f for f, w in m['fonts']))
    return {'bg': m['palette'][0][0], 'ink': m['palette'][1][0], 'base': m['palette'][1][0], 'accent': m['palette'][2][0],
            'title': fams[0], 'body': fams[1] if len(fams) > 1 else fams[0], 'num': fams[-1]}

# ── 갤러리에 올리기: data/rounds.json 에 회차를 넣거나 고친다(표지 한 장 = 한 회차) ──
def register(date):
    import hashlib
    rp = os.path.join(ROOT, 'data', 'rounds.json'); rounds = json.load(open(rp, encoding='utf-8'))
    for m in COVERS:
        no = m['no']; f = os.path.join(ROOT, 'refs', '%d.html' % no); t = os.path.join(ROOT, 'thumbs', '%d.jpg' % no)
        if not os.path.exists(f) or not os.path.exists(t): raise SystemExit('refs/%d.html · thumbs/%d.jpg 를 먼저 만드세요(build.py · thumb.js)' % (no, no))
        old = next((r for r in rounds if int(r['no']) == no), None)
        e = {'no': no, 'date': (old or {}).get('date', date), 'type': SERIES, 'role': '표지', 'use': '발표 덱', 'motion': '모션', 'domain': m['domain'],
             'title': '레퍼런스 #%d %s' % (no, m['name']), 'topic': m['topic'], 'summary': m['lead'], 'takeaway': m['takeaway'],
             'style': m['style'], 'tone': m['tone'], 'palette': [h for h, n in m['palette']], 'fonts': m['fonts_desc'], 'difficulty': m['difficulty'],
             'series': SERIES, 'mood': m['mood'], 'subtone': m['tag'],
             'file': 'refs/%d.html' % no, 'thumb': 'thumbs/%d.jpg' % no,
             'v': hashlib.md5(open(f, 'rb').read() + open(t, 'rb').read()).hexdigest()[:8]}
        if old: rounds[rounds.index(old)] = e
        else: rounds.append(e)
    rounds.sort(key=lambda r: int(r['no']))
    open(rp, 'w', encoding='utf-8').write(json.dumps(rounds, ensure_ascii=False, indent=1) + '\n')
    print('rounds.json', len(COVERS), '회차')

def run_all():
    """원본 → 완성본 · 가벼운 코드 · 썸네일 → rounds.json → 화면 · 검사. playwright(크로미움) 와 fontTools 가 있는 PC에서"""
    nos = [str(m['no']) for m in COVERS]; py = sys.executable
    for m in COVERS: write(m)
    steps = [[py, 'scripts/build.py'] + nos, [py, 'scripts/light.py'] + nos] + \
            [['node', 'scripts/thumb.js', 'refs/%s.html' % n, 'thumbs/%s.jpg' % n] for n in nos] + \
            [[py, 'scripts/moodcover.py', '--rounds'], [py, 'scripts/light.py'], [py, 'scripts/triage.py'], [py, 'scripts/site.py'], [py, 'scripts/gallery.py'],
             ['node', 'scripts/check.js', 'refs'] + nos]
    for c in steps:
        print('▶', ' '.join(c)); subprocess.run(c, cwd=ROOT, check=True)

if __name__ == '__main__':
    import datetime
    if '--all' in sys.argv: run_all()
    elif '--rounds' in sys.argv: register(datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=9))).strftime('%Y-%m-%d'))
    else:
        want = {int(a) for a in sys.argv[1:]}
        for m in COVERS:
            if want and m['no'] not in want: continue
            write(m); print(m['no'], m['name'])
