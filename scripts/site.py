# 참고 장표 모음(refs.html) · 참고 목록(catalog/) · 표지별 덱 순서(data/decks.json) 만들기. 첫 화면과 스타일 화면은 scripts/gallery.py 가 만든다.
# 첫 화면은 참고용 목록이다: 기존 장표를 분위기별로 모으고(표지 → 목차·간지·맺음 → 본문), 공용 본문은 자리 순서로 묶는다.
# 내용은 모두 HTML 안에 미리 들어 있어 채팅 AI가 주소만으로 글로 읽는다(스크립트는 빠르게 보기만 한다).
# 재료: data/rounds.json · data/triage.json(본문의 '내용의 모양') · scripts/kit.py 의 계열 이름
# 실행: python3 scripts/site.py     (triage.py · light.py 다음에)
import html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import kit
import axes   # 표지 분류의 두 축(분위기 · 표현 방식), 원천은 data/axes.json
BASE = kit.BASE
E = lambda s: html.escape(str(s), quote=True)
J = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding='utf-8'))
from refsel import rounds, tri, FAMS, SECTIONS, SEC_NAME, SEC_ORDER, MO, vis, name, shape, light, ver, one, fits, by, body_ok, shared, own, sec_sort, REPS, SHAPES   # 나누는 기준은 scripts/refsel.py
slide = lambda r, f='': '%s?slide=%s' % (light(r), f)

def card(r, tag=''):
    bits = [x for x in (tag or (shape(r) if r['role'] == '본문' else axes.label(axes.of(r['no'])) if r['role'] == '표지' else ''), MO.get(r.get('motion'), '')) if x]
    # 표지는 썸네일을 누르면 그 표지로 엮은 덱이 열린다(원본은 아래 '원본')
    th = '<a class="th" href="deck.html?cover=%d">' % r['no'] if r['role'] == '표지' else '<a class="th" href="%s%s" data-ql data-code="%s">' % (E(r['file']), ver(r), light(r))
    return ('<article class="c">' + th + '<img src="%s%s" alt="" loading="lazy" width="640" height="360"></a>'
            '<h4>%s <small>#%d</small></h4>%s<p>%s</p><p class="lk">%s<a href="%s%s" data-ql data-code="%s">원본</a> · <a href="%s">가벼운 코드</a></p></article>') % (
        E(r['thumb']), ver(r), E(name(r)), r['no'],
        ('<p class="tg">%s</p>' % ' · '.join(E(b) for b in bits)) if bits else '', E(one(r)),
        ('<a class="dk" href="deck.html?cover=%d">이 표지로 덱 보기</a> · ' % r['no']) if r['role'] == '표지' else '', E(r['file']), ver(r), light(r), light(r))
grid = lambda rs, tag='': '<div class="g">%s</div>' % ''.join(card(r, tag) for r in rs)

H = []
H.append('''<header>
  <p class="jump"><a href="index.html">← 발표 디자인 라이브러리(전체 스타일)</a></p>
  <h1>참고 장표 모음</h1>
  <p class="lead">발표 덱을 만들 때 참고하는 장표 모음입니다. 장표 %d개를 <b>본문 계열 여덟</b>(덱에 이어 붙이는 목차 · 간지 · 본문 묶음)으로 묶었고, <b>표지 하나가 덱 한 벌</b>입니다: 표지를 누르면 그 표지의 색 · 글꼴을 입힌 본문까지 한 덱으로 넘겨 봅니다.
  모든 기관명 · 수치는 가상 예시이고, 사진은 AI로 만든 것입니다.</p>
  <p class="ai">AI가 읽을 때: 이 페이지는 글로 된 목록입니다. 장표마다 <b>가벼운 코드</b>(<code>light/번호.html</code>, 글꼴 · 그림을 박지 않아 평균 50KB)가 있고, <b>원본</b>(<code>refs/번호.html</code>)은 인터넷 없이 도는 완성본이라 큽니다.
  색 · 글꼴 · 설명까지 적은 글 목록은 <a href="catalog/refs.md">catalog/refs.md</a>(본문 계열별로 <code>catalog/A.md</code>~<code>H.md</code>, 공용 본문 <code>catalog/body.md</code>)입니다.</p>
  <nav class="moods">%s</nav>
  <p class="note">표지를 고를 때는 <b>분위기</b>(어떤 자리 · 청중에게 어떤 인상)와 <b>표현 방식</b>(무엇으로 그렸나) 두 축을 봅니다. 표지 카드마다 두 축을 적었고, 두 축으로 거르는 화면은 <a href="concept.html#covers">컨셉 정하기</a>에 있습니다.</p>
  <p class="jump">바로 가기: <a href="#lt">선과 글자</a> · %s<a href="#body">본문 모음</a> · <a href="#icons">아이콘 세트</a> · <a href="#extra">와우 포인트 · 덱 키트</a> · <a href="#more">그 밖</a></p>
</header>''' % (len(vis), '<a href="#mc">분위기 표지</a> · ' if any(r.get('series') == '분위기 표지' for r in vis) else '', ''.join('<a href="#m-%s"><img src="%s" alt="" loading="lazy" width="640" height="360"><b>%s %s</b><span>%s</span></a>' % (
    f, E(next((r['thumb'] + ver(r) for r in by('표지') if r.get('family') == f), 'kit/thumbs/%s-1.jpg' % f)), f, E(kit.NAMES[f]),
    '표지 %d개 = 덱 %d벌' % ((sum(1 for r in by('표지') if r.get('family') == f),) * 2)) for f in FAMS)))

# ── 덱: 표지 하나 = 덱 한 벌. 표지 → (그 분위기의) 목차·간지·맺음 → 대표 본문(표지의 색 · 글꼴을 입힘) → 그 분위기 전용 본문
COVER_TOK = J('data', 'covers.json')['covers']
import linetype   # 선과 글자 장표(표지 + 본문 한 쌍): 표지별 덱의 색 · 글꼴은 data/linetype.json 에서
COVER_TOK.update({str(m['no']): linetype.token(m) for m in linetype.PAIRS})
LT = [r for r in vis if r.get('series') == '선과 글자']
import moodcover   # 분위기 표지(표지 한 장): 표지별 덱의 색 · 글꼴은 data/moodcover.json 에서
COVER_TOK.update({str(m['no']): moodcover.token(m) for m in moodcover.COVERS})
MC = [r for r in vis if r.get('series') == moodcover.SERIES]
reps = sec_sort([r for r in shared if r['no'] in REPS])
decks = {}
def deck_of(c):
    f = c.get('family')
    kits = [r for r in by('목차·간지') if f and r.get('family') == f]
    mine = [r for r in sec_sort(own(f)) if tri.get(str(r['no']), {}).get('judge') != '영감'] if f else []
    tok = 'c%d' % c['no'] if str(c['no']) in COVER_TOK else ''
    d = [(c, '표지', '')] + ([(c, '같은 쌍의 본문', '&v=body')] if c.get('pair_body') else []) + [(r, '목차·간지·맺음', '') for r in kits] + [(r, '본문 · ' + SEC_NAME.get(r.get('section'), '그 밖'), tok) for r in reps] + [(r, '이 분위기 전용 본문', '') for r in mine]
    return [{'no': r['no'], 'title': name(r) + (' — 본문' if t == '&v=body' else ''), 'group': g, 'file': slide(r, t), 'orig': r['file'] + ver(r) + ('&v=body' if t == '&v=body' and ver(r) else '?v=body' if t == '&v=body' else ''),
             'code': light(r) + ('?v=body' if t == '&v=body' else '')} for r, g, t in d]
for c in by('표지'):
    decks[str(c['no'])] = {'name': name(c), 'family': c.get('family') or '', 'slides': deck_of(c)}
missing_tok = [c['no'] for c in by('표지') if str(c['no']) not in COVER_TOK]
if missing_tok: print('data/covers.json 에 색 · 글꼴이 없는 표지(본문이 중립 색으로 나온다):', missing_tok)
for f in FAMS:
    covers = [r for r in by('표지') if r.get('family') == f]; kits = [r for r in by('목차·간지') if r.get('family') == f]
    mine = sec_sort(own(f)); extra = [r for r in vis if r['role'] in ('발표 틀', '인쇄·홍보물') and r.get('family') == f]
    H.append('<section class="mood" id="m-%s"><h2>%s %s <small>본문 계열 — %s</small></h2>' % (f, f, E(kit.NAMES[f]), E(kit.META[f]['desc'])))
    H.append('<p class="note">표지 하나가 덱 한 벌입니다: <b>표지 → 목차·간지·맺음 → 본문 %d장</b>(모양마다 고른 대표에 그 표지의 색 · 글꼴을 입힘)%s. 뼈대만 따로: <a href="kit/%s.html">덱 키트 %s 예시 덱</a></p>' % (
        len(reps), ' → 이 계열 전용 본문' if any(tri.get(str(r['no']), {}).get('judge') != '영감' for r in mine) else '', f, f))
    if covers: H.append('<h3>표지 <small>%d개 — 덱의 첫 장. 누르면 그 표지로 엮은 덱이 열린다</small></h3>%s' % (len(covers), grid(covers)))
    if kits: H.append('<h3>목차 · 간지 · 맺음 <small>세 장이 한 벌</small></h3>%s' % grid(kits))
    else: H.append('<p class="note">이 계열의 목차 · 간지 · 맺음 장표는 제작 기준에 걸려 숨겼습니다. 덱 키트 %s의 뼈대를 씁니다.</p>' % f)
    if mine: H.append('<h3>이 계열 전용 본문 <small>%d개</small></h3>%s' % (len(mine), grid(mine)))
    if extra: H.append('<h3>같은 계열의 발표 틀 · 인쇄물 <small>%d개 — 넘기는 덱은 아님</small></h3>%s' % (len(extra), grid(extra)))
    H.append('</section>')

# 선과 글자 장표: 그림 없이 선과 글자만으로 정돈한 표지 + 본문 한 쌍. 단정한 분위기의 세부 분위기(정중한 · 신뢰감 · 약간 귀여운 · 재밌는)로 묶는다
def lt_card(r):
    return ('<article class="c"><a class="th" href="deck.html?cover=%d"><img src="%s%s" alt="" loading="lazy" width="640" height="360"></a>'
            '<a class="th" href="%s%s%s" data-ql data-code="%s?v=body"><img src="%s%s" alt="" loading="lazy" width="640" height="360"></a>'
            '<h4>%s <small>#%d</small></h4><p class="tg">단정한 › %s · 선과 글자 · 표지 + 본문 · %s</p><p>%s</p><p class="lk"><a class="dk" href="deck.html?cover=%d">이 표지로 덱 보기</a> · <a href="%s%s" data-ql data-code="%s">원본</a> · <a href="%s">가벼운 코드</a></p></article>') % (
        r['no'], E(r['thumb']), ver(r), E(r['file']), ver(r), '&v=body' if ver(r) else '?v=body', light(r), E(r['body_thumb']), ver(r),
        E(name(r)), r['no'], E(r['subtone']), E(MO.get(r.get('motion'), '') or '정지'), E(one(r)), r['no'], E(r['file']), ver(r), light(r), light(r))
if LT:
    H.append('<section id="lt"><h2>선과 글자 <small>%d쌍 — 그림 · 사진 없이 선과 글자만으로 정돈한 표지 + 본문. 단정한 분위기를 넷으로 나눴다(바탕 + 글자색 + 포인트 1색)</small></h2>' % len(LT))
    for k, v in linetype.SUBS.items():
        rs = [r for r in LT if r.get('subtone') == v['name']]
        if rs: H.append('<h3>%s <small>%s</small></h3><div class="g">%s</div>' % (E(v['name']), E(v['desc']), ''.join(lt_card(r) for r in rs)))
    H.append('</section>')

# 분위기 표지: 주제가 아니라 분위기로 고르는 발표 첫 장(표지 한 장, 본문 짝 없음). 갤러리 분위기(단정한 · 경쾌한 · 감성적인 · 몰입감 있는)로 묶는다
def mc_card(r):
    return ('<article class="c"><a class="th" href="deck.html?cover=%d"><img src="%s%s" alt="" loading="lazy" width="640" height="360"></a>'
            '<h4>%s <small>#%d</small></h4><p class="tg">%s › %s · %s · 표지 · %s</p><p>%s</p><p class="lk"><a class="dk" href="deck.html?cover=%d">이 표지로 덱 보기</a> · <a href="%s%s" data-ql data-code="%s">원본</a> · <a href="%s">가벼운 코드</a></p></article>') % (
        r['no'], E(r['thumb']), ver(r), E(name(r)), r['no'], E(r['mood']), E(r['subtone']), E((axes.of(r['no']) or {}).get('form', '')), E(MO.get(r.get('motion'), '') or '정지'), E(one(r)), r['no'], E(r['file']), ver(r), light(r), light(r))
if MC:
    H.append('<section id="mc"><h2>분위기 표지 <small>%d개 — 주제가 아니라 분위기로 고르는 발표 첫 장. 어떤 업무 주제에도 쓰고, 본문은 공용 본문에 이 표지의 색 · 글꼴을 입힌다</small></h2>' % len(MC))
    for k, v in moodcover.MOODS.items():
        rs = [r for r in MC if r.get('mood') == k]
        if rs: H.append('<h3>%s <small>%s</small></h3><div class="g">%s</div>' % (E(k), E(v), ''.join(mc_card(r) for r in rs)))
    H.append('</section>')

H.append('<section id="body"><h2>본문 모음 <small>공용 %d개 — 색 · 글꼴을 변수로 받아 여러 분위기에 갈아 끼우는 장표. 모양별로 묶었고, 맨 앞이 덱에 넣은 대표</small></h2>' % len(shared))
for sh in SHAPES:
    rs = sorted([r for r in shared if shape(r) == sh], key=lambda r: (r['no'] not in REPS, -r['no']))
    if rs: H.append('<h3>%s <small>%d개</small></h3><div class="g">%s</div>' % (E(sh), len(rs), ''.join(
        card(r, ('덱 대표 · ' if r['no'] in REPS else '') + SEC_NAME.get(r.get('section'), '')) for r in rs)))
rest = [r for r in shared if shape(r) not in SHAPES]
if rest: H.append('<h3>그 밖의 모양 <small>%d개</small></h3>%s' % (len(rest), grid(rest)))
H.append('</section>')

rest_cover = [r for r in by('표지') if not r.get('family') and r.get('series') not in ('선과 글자', moodcover.SERIES)]
rest_frame = [r for r in by('발표 틀') if not r.get('family')]
rest_print = [r for r in by('인쇄·홍보물') if not r.get('family')]
rest_body = [r for r in by('본문') if r not in shared and not any(fits(r, f) for f in FAMS) or r.get('deck_ok') is False]
H.append('<section id="more"><h2>그 밖 <small>본문 계열에 묶이지 않은 것</small></h2>')
for label, rs in (('표지', rest_cover), ('본문 — 덱에 그대로 넣기 어려운 것(눌러서 조작 · 재질 질감)', rest_body), ('발표 틀 — 넘기는 덱이 아니라 자체 진행 방식', rest_frame), ('인쇄 · 홍보물', rest_print)):
    if rs: H.append('<h3>%s <small>%d개</small></h3>%s' % (label, len(rs), grid(rs)))
hidden = [r for r in rounds if r.get('hidden')]
H.append('<p class="note">제작 기준에 걸려 숨긴 장표 %d개(%s).</p></section>' % (len(hidden), ' · '.join('#%d' % r['no'] for r in hidden)))

# ── 아이콘 세트: 본문 묶음 머리에 붙이는 아이콘 85개. 이름과 그림을 첫 화면에 그대로 싣는다(AI는 icons/icons.json 에서 SVG 를 읽는다)
icons = J('icons', 'icons.json'); groups = {}
for ic in icons: groups.setdefault(ic['group'], []).append(ic)
svg = lambda ic: '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % ic['svg']
H.append('<section id="icons"><h2>아이콘 세트 <small>%d개 · %d묶음 — 본문 묶음 머리에 붙인다. 24 × 24, 선 1.75, 색은 글자색을 따른다</small></h2>' % (len(icons), len(groups)))
H.append('<p class="note"><a class="btn" href="icons/icons.html">아이콘 세트 열기 · 복사하기</a> <span>SVG 원본은 <a href="icons/icons.json">icons/icons.json</a>(id · 이름 · 찾는 말 · svg). 원본 Tabler Icons(MIT). 쓴 장표: %s</span></p>' % (
    ' '.join('#%d' % r['no'] for r in vis if r.get('icons'))))
for g, ics in groups.items():
    H.append('<h3>%s <small>%d개</small></h3><ul class="ic">%s</ul>' % (E(g), len(ics), ''.join('<li>%s<b>%s</b><code>%s</code></li>' % (svg(ic), E(ic['ko']), E(ic['id'])) for ic in ics)))
H.append('</section>')
wow = ['thumbs/hub-wow-1.jpg', 'thumbs/hub-wow-2.jpg', 'thumbs/hub-wow-3.jpg']
H.append('''<section id="extra"><h2>곁들이는 것 <small>발표 연출 · 덱 뼈대</small></h2><div class="g x">
<article class="c"><a class="th" href="wow/wow.html"><img src="%s" alt="" loading="lazy" width="640" height="360"></a><h4>와우 포인트 24</h4><p>청중이 "와" 하는 순간을 만드는 발표 연출 기법 24가지(드러내기 · 대비 · 숫자 체감 · 은유 · 감각 · 소리가 보이는 모션). 9장 덱, 장마다 실제로 움직인다</p><p class="lk"><a href="wow/wow.html">열기</a></p></article>
<article class="c"><a class="th" href="kit/index.html"><img src="kit/thumbs/E-plan-6.jpg" alt="" loading="lazy" width="640" height="360"></a><h4>덱 키트</h4><p>분위기 여덟의 뼈대(표지 · 목차 · 간지 · 맺음)와 공용 부품, 예시 덱 둘. 새 덱을 한 규격으로 짤 때 쓴다</p><p class="lk"><a href="kit/index.html">열기</a></p></article>
</div></section>''' % wow[0])
# '그 밖'은 맨 뒤로(아이콘 · 곁들이는 것이 먼저 보이게)
_i = next(k for k, x in enumerate(H) if x.startswith('<section id="more">')); _j = next(k for k, x in enumerate(H) if '제작 기준에 걸려 숨긴 장표' in x)
H = H[:_i] + H[_j + 1:] + H[_i:_j + 1]
shown = set(); [shown.add(int(m)) for m in re.findall(r'<small>#(\d+)</small>', '\n'.join(H))]
missing = [r['no'] for r in vis if r['no'] not in shown]
if missing: raise SystemExit('목록에서 빠진 장표: %s' % missing)

CSS = r'''
:root{--bg:#F5F4F0;--card:#FFFFFF;--ink:#1C1E22;--soft:#5E626A;--line:#E2E0DA;--key:#2563A8;--chip:#ECEAE4;
  --f:"Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;--m:ui-monospace,SFMono-Regular,Consolas,monospace}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:12px}
html,body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--f);word-break:keep-all;line-height:1.6}
a{color:inherit}
img{max-width:100%;height:auto;display:block;background:var(--chip)}
.wrap{max-width:1280px;margin:0 auto;padding:40px 16px 80px}
h1{font-size:clamp(26px,4vw,40px);font-weight:900;letter-spacing:-.02em;margin:0}
h2{font-size:24px;font-weight:900;margin:64px 0 6px;letter-spacing:-.01em;padding-top:18px;border-top:2px solid var(--ink)}
h3{font-size:16px;margin:26px 0 10px}
h2 small,h3 small{margin-left:8px;font-size:13.5px;font-weight:400;color:var(--soft);letter-spacing:0}
.lead{margin:10px 0 0;color:var(--soft);max-width:74ch}.lead b{color:var(--ink)}
.ai{margin:10px 0 0;font-size:13.5px;color:var(--soft);max-width:90ch}.ai b{color:var(--ink)}
code{font-family:var(--m);font-size:.92em;background:var(--chip);padding:1px 5px;border-radius:4px}
.moods{margin:22px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.moods a{background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;text-decoration:none;font-size:13px;color:var(--soft)}
.moods a:hover{border-color:var(--ink)}
.moods img{aspect-ratio:16/9;object-fit:cover}
.moods b{display:block;padding:8px 12px 0;font-size:15px;color:var(--ink)}.moods span{display:block;padding:0 12px 10px}
.jump{margin:14px 0 0;font-size:14px}
.deckline{margin:8px 0 0;font-size:13.5px;color:var(--soft);display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}
.btn{display:inline-flex;align-items:center;min-height:40px;padding:6px 16px;border-radius:999px;background:var(--ink);color:#fff;font-weight:700;font-size:14px;text-decoration:none}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,230px),1fr));gap:14px}
.c{background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden;font-size:12.5px;display:flex;flex-direction:column}
.c .th img{aspect-ratio:16/9;object-fit:cover;border-bottom:1px solid var(--line)}
.c h4{margin:9px 11px 0;font-size:14.5px;line-height:1.4}.c h4 small{font-weight:400;color:var(--soft);font-size:12px}
.c p{margin:3px 11px 0;color:var(--soft);line-height:1.5;display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.c .tg{color:var(--key);font-weight:700}
.c .lk{margin-top:auto;padding:8px 0 10px;color:var(--ink);display:block;overflow:visible;-webkit-line-clamp:unset}
.c .dk{font-weight:700;color:var(--key)}
.note{margin:14px 0 0;font-size:13.5px;color:var(--soft)}
p.note:has(.btn){display:flex;flex-wrap:wrap;gap:8px 14px;align-items:center}
.ic{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:8px}
.ic li{display:grid;grid-template-columns:36px 1fr;gap:0 10px;align-items:center;padding:9px 11px;background:var(--card);border:1px solid var(--line);border-radius:10px;font-size:13px}
.ic svg{width:30px;height:30px;grid-row:1 / 3;color:var(--ink)}
.ic b{font-size:13.5px;line-height:1.3}.ic code{background:none;padding:0;color:var(--soft);font-size:11.5px}
.g.x{grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr))}.g.x .c p{-webkit-line-clamp:4}
footer{margin-top:48px;font-size:13px;color:var(--soft)}
dialog.ql{width:min(1280px,calc(100vw - 32px));padding:0;border:0;border-radius:14px;background:#111;box-shadow:0 30px 80px -20px rgba(0,0,0,.5)}
dialog.ql::backdrop{background:rgba(20,22,26,.6)}
.ql iframe{display:block;width:100%;height:min(76vh,760px);border:0;background:#fff}
.ql .acts{display:flex;gap:8px;justify-content:flex-end;padding:8px 10px}
.ql .acts a,.ql .acts button{padding:7px 14px;border-radius:999px;border:1px solid #555;background:none;color:#fff;font:700 13px var(--f);text-decoration:none;cursor:pointer}
:focus-visible{outline:2px solid var(--key);outline-offset:2px}
@media (max-width:820px){.moods{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''
JS = r'''
const $ = s => document.querySelector(s), ql = $('#ql'), fr = $('#qlFrame');
// 빠르게 보기: 장표를 그 자리에서 띄운다(새 탭 · 가운데 단추는 그대로 원본)
document.addEventListener('click', e => {
  const a = e.target.closest('a[data-ql]'); if (!a || e.ctrlKey || e.metaKey || e.shiftKey || e.button) return;
  e.preventDefault(); fr.src = a.href; $('#qlOpen').href = a.href; $('#qlCode').href = a.dataset.code; ql.showModal(); $('#qlClose').focus();
});
fr.addEventListener('load', () => { try { fr.contentWindow.addEventListener('keydown', e => { if (e.key === 'Escape') ql.close(); }); } catch (e) {} });
ql.addEventListener('close', () => { fr.src = 'about:blank'; });
ql.addEventListener('click', e => { if (e.target.id === 'qlClose' || e.target === ql) ql.close(); });
'''
page = '''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>참고 장표 모음 — 발표 디자인 라이브러리</title>
<meta name="description" content="발표 덱을 만들 때 참고하는 장표 모음. 본문 계열 여덟으로 묶은 표지 · 목차·간지 · 본문. 모든 내용은 가상 예시입니다.">
<link rel="alternate" type="text/markdown" href="catalog/refs.md" title="참고 장표 목록(글)">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap">
<style>%s</style>
</head>
<body>
<!-- 이 파일은 scripts/site.py 가 만든다. 손으로 고치지 말 것 -->
<div class="wrap">
%s
<footer>글꼴은 모두 SIL Open Font License 1.1(<a href="fonts/LICENSES.md">저작권 고지</a>). 분류 기준은 <a href="docs/patterns.md">docs/patterns.md</a>.</footer>
</div>
<dialog class="ql" id="ql" aria-label="미리보기"><iframe id="qlFrame" title="미리보기"></iframe><div class="acts"><a id="qlCode" target="_blank" rel="noopener">가벼운 코드</a><a id="qlOpen" target="_blank" rel="noopener">새 창으로 열기</a><button type="button" id="qlClose">닫기</button></div></dialog>
<script>%s</script>
</body>
</html>
''' % (CSS, '\n'.join(H), JS)
open(os.path.join(ROOT, 'refs.html'), 'w', encoding='utf-8').write(page)
open(os.path.join(ROOT, 'data', 'decks.json'), 'w', encoding='utf-8').write(json.dumps(decks, ensure_ascii=False, indent=1) + '\n')

# ── catalog.md: 같은 목록을 글로(색 · 글꼴 · 설명까지). AI가 한 번에 읽는 파일
def entry(r):
    L = ['### #%d %s' % (r['no'], name(r)),
         '- 쓰임: %s%s%s%s' % (r['role'], ' · 모양 ' + shape(r) if r['role'] == '본문' and shape(r) else '', ' · 자리 ' + SEC_NAME[r['section']] if r.get('section') else '', ' · ' + r['motion'] if r.get('motion') else ''),
         '- 본문 계열: %s' % (('%s %s' % (r['family'], kit.NAMES[r['family']])) if r.get('family') else (' · '.join(r.get('families') or []) + ' 에 갈아 끼움' if r.get('families') else '없음'))]
    if r['role'] == '표지' and axes.of(r['no']): L.append('- 분위기: %s › %s · 표현 방식: %s' % tuple(axes.of(r['no'])[k] for k in ('mood', 'sub', 'form')))
    if r.get('takeaway'): L.append('- 가져갈 장치: %s' % r['takeaway'])
    cut = lambda t, n: t if len(t) <= n else t[:n].rstrip() + '…'
    if r.get('summary'): L.append('- 설명: %s' % cut(r['summary'], 220))
    if r.get('style'): L.append('- 겉모습: %s' % cut(r['style'], 160))
    if r.get('palette'): L.append('- 색: %s' % ' '.join(r['palette']))
    if r.get('fonts'): L.append('- 글꼴: %s' % r['fonts'])
    L.append('- 코드: %s%s · 원본: %s%s' % (BASE, light(r), BASE, r['file']))
    return '\n'.join(L)
def write(path, lines):
    os.makedirs(os.path.dirname(os.path.join(ROOT, path)), exist_ok=True); open(os.path.join(ROOT, path), 'w', encoding='utf-8').write('\n'.join(lines) + '\n'); return os.path.getsize(os.path.join(ROOT, path)) // 1024
HEAD = '> 디자인 레퍼런스(%s)의 장표 목록입니다. 모든 기관명 · 수치는 가상 예시입니다. **코드**는 글꼴 · 그림을 박지 않은 가벼운 판, **원본**은 인터넷 없이 도는 완성본입니다. `scripts/site.py`가 만든 파일입니다.' % BASE
sizes = {}
C = ['# 디자인 레퍼런스 — 장표 목록', '', HEAD, '',
     '장표 %d개를 본문 계열 여덟(덱에 이어 붙이는 목차 · 간지 · 본문 묶음)으로 묶었습니다. 자세한 목록은 계열별 파일에 있습니다. 표지를 고르는 기준은 따로 두 축(분위기 · 표현 방식)이며 %scatalog.md 의 "표지 분류 — 두 축"에 정의가 있습니다.' % (len(vis), BASE), '',
     '| 계열 | 겉모습 | 표지 | 목차·간지·맺음 | 전용 본문 | 자세한 목록 |', '|---|---|---|---|---|---|']
for f in FAMS:
    C.append('| %s %s | %s | %s | %s | %s | %scatalog/%s.md |' % (f, kit.NAMES[f], kit.META[f]['desc'], ' '.join('#%d' % r['no'] for r in by('표지') if r.get('family') == f) or '—',
                                             ' '.join('#%d' % r['no'] for r in by('목차·간지') if r.get('family') == f) or '—', ' '.join('#%d' % r['no'] for r in own(f)) or '—', BASE, f))
    rs = [r for r in vis if r.get('family') == f and r['role'] in ('표지', '목차·간지')] + own(f) + [r for r in vis if r['role'] in ('발표 틀', '인쇄·홍보물') and r.get('family') == f]
    sizes[f] = write('catalog/%s.md' % f, ['# %s %s — 장표 목록' % (f, kit.NAMES[f]), '', HEAD, '', kit.META[f]['desc'] + '.', '',
        '표지 하나가 덱 한 벌입니다(표지 → 목차·간지·맺음 → 본문). 본문에 표지의 색 · 글꼴을 입힌 장표는 `light/번호.html?slide=c표지번호`로 엽니다.', ''] +
        ['- #%s %s 덱: %s' % (k, d['name'], ' → '.join('#%d' % x['no'] for x in d['slides'])) for k, d in decks.items() if d['family'] == f] + [''] + [entry(r) + '\n' for r in rs])
C += ['', '한 덱은 `표지 → 목차·간지·맺음 → 본문(배경 · 현황 → 목표 · 지표 → 세부 과제 → 추진 체계 → 일정 · 예산)` 순서입니다.',
      '공용 본문은 색 · 글꼴을 변수(`--ds-*`)로 받아 여러 분위기에 갈아 끼웁니다. 덱에는 모양마다 하나씩 고른 대표(%s)가 들어갑니다.' % ' '.join('#%d' % n for n in REPS), '',
      '- 공용 본문(모양별): %scatalog/body.md' % BASE, '- 그 밖(발표 틀 · 인쇄 · 홍보물 · 계열 없는 것): %scatalog/etc.md' % BASE,
      '- 표지별 덱 넘겨 보기: %sdeck.html?cover=17 (장표만: `light/번호.html?slide=c17` — 그 표지의 색 · 글꼴을 입힌 본문)' % BASE, '']
B_ = ['# 공용 본문 — 모양별 목록', '', HEAD, '']
for sh in SHAPES:
    rs = sorted([r for r in shared if shape(r) == sh], key=lambda r: (r['no'] not in REPS, -r['no']))
    if rs: B_ += ['## %s (%d)' % (sh, len(rs)), ''] + [entry(r) + ('\n- 덱 대표' if r['no'] in REPS else '') + '\n' for r in rs]
sizes['body'] = write('catalog/body.md', B_)
sizes['linetype'] = write('catalog/linetype.md', ['# 선과 글자 — 장표 목록', '', HEAD, '',
    '그림 · 사진 없이 선과 글자만으로 정돈한 표지 + 본문 한 쌍입니다(한 회차 = 두 장, 본문은 `?v=body`). 색은 바탕 + 글자색 + 포인트 1색, 포인트는 한 장에 한 곳.', ''] +
    sum([['## 단정한 › %s' % v['name'], '', v['desc'] + '.', ''] + [entry(r) + '\n- 본문: %s%s?v=body · 표지로 엮은 덱: %sdeck.html?cover=%d\n' % (BASE, light(r), BASE, r['no']) for r in LT if r.get('subtone') == v['name']] for v in linetype.SUBS.values()], []))
if MC: sizes['moodcover'] = write('catalog/moodcover.md', ['# 분위기 표지 — 표지 목록', '', HEAD, '',
    '주제가 아니라 분위기로 고르는 발표 첫 장입니다(표지 한 장, 본문 짝 없음). 어떤 업무 주제에도 쓰고, 뒤 본문은 공용 본문에 이 표지의 색 · 글꼴을 입힙니다(`deck.html?cover=번호`).', ''] +
    sum([['## %s' % k, '', v + '.', ''] + [entry(r) + '\n- 표지로 엮은 덱: %sdeck.html?cover=%d\n' % (BASE, r['no']) for r in MC if r.get('mood') == k] for k, v in moodcover.MOODS.items()], []))
i = C.index('| 계열 | 겉모습 | 표지 | 목차·간지·맺음 | 전용 본문 | 자세한 목록 |')
C[i:i] = ['따로 묶은 것 — 선과 글자(그림 없이 선과 글자만, 단정한 › 정중한 · 신뢰감 · 약간 귀여운 · 재밌는, 표지 + 본문 %d쌍): %scatalog/linetype.md' % (len(LT), BASE), '',
          ] + (['따로 묶은 것 — 분위기 표지(주제가 아니라 분위기로 고르는 첫 장: %s, 표지 %d개): %scatalog/moodcover.md' % (' · '.join('%s(%s)' % (r['subtone'], r['mood']) for r in MC), len(MC), BASE), ''] if MC else [])
taken = {r['no'] for r in LT} | {r['no'] for r in MC} | {r['no'] for r in shared} | {r['no'] for f in FAMS for r in own(f)} | {r['no'] for r in vis if r.get('family') and r['role'] in ('표지', '목차·간지', '발표 틀', '인쇄·홍보물')}
sizes['etc'] = write('catalog/etc.md', ['# 그 밖 — 본문 계열에 묶이지 않은 장표', '', HEAD, ''] + [entry(r) + '\n' for r in vis if r['no'] not in taken])
I_ = ['# 아이콘 세트 — 이름 목록', '', HEAD, '', '본문 묶음 머리에 붙이는 아이콘 %d개입니다. 24 × 24, 선 1.75, 둥근 끝, `currentColor`. SVG 는 %sicons/icons.json 의 `svg`(path 묶음)를 아래 틀에 넣습니다.' % (len(icons), BASE), '',
      '```html', '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">…svg…</svg>', '```', '',
      '쓰는 법: 한 묶음에 하나, 묶음 머리에만 · 머리말 단어와 뜻이 맞을 때만 · 늘 글자와 함께 · 색은 한 가지. 원본 Tabler Icons(MIT).', '']
for g, ics in groups.items(): I_ += ['## %s' % g, ''] + ['- `%s` %s — %s' % (ic['id'], ic['ko'], ' · '.join(ic.get('keys') or [])) for ic in ics] + ['']
# 교육청 비전 · 슬로건 · 기관 로고(투명 PNG, scripts/ci_cut.py)
ci = J('icons', 'ci.json')
I_ += ['## 교육청 비전 · 슬로건 · 기관 로고 (투명 PNG)', '',
       '사용자가 "교육청 로고 · 비전 · 슬로건을 넣어 달라"고 할 때 쓴다. `<img>`로 넣고 비율을 바꾸지 않는다(높이만 정하고 `width:auto`). 색을 바꾸지 않는다. `_하양`은 어두운 바탕에만. 화면 캡처에서 오린 것이라 작게 쓴다(높이 40~80px).', '',
       '| 종류 | 이름 | 주소 | 크기 | 쓰는 곳 |', '|---|---|---|---|---|']
I_ += ['| %s | %s | %sicons/%s | %d × %d | %s |' % ({'CI': '기관 로고'}.get(c['kind'], c['kind']), c['name'], BASE, c['file'], c['w'], c['h'], '어두운 바탕' if c['white'] else '밝은 바탕') for c in ci] + ['',
       '```html', '<img src="%sicons/ci/국문좌우조합1.png" alt="전북특별자치도교육청" style="height:56px;width:auto">' % BASE, '```', '']
sizes['icons'] = write('catalog/icons.md', I_)
C += ['- 아이콘 세트(이름 목록): %scatalog/icons.md · 열어 보기 %sicons/icons.html' % (BASE, BASE), '']
write('catalog/refs.md', C)
text = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', '', page, flags=re.S)))
print('refs.html', len(page.encode('utf-8')) // 1024, 'KB · 글', len(text), '자 · catalog/ KB', sizes, '· 덱', len(decks), '벌, 장 수', sorted({len(d['slides']) for d in decks.values()}))
