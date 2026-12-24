# 갤러리 화면 만들기: 사람이 고르고, AI가 그것을 읽어 적용하게 하는 화면들.
#   index.html        첫 화면: 카드 넷(발표자료 고르기 · 인쇄 · 홍보물 고르기 · 아이콘 고르기 · AI에게 맡기기)
#   present.html      발표자료 고르기: 컨셉 정하기(concept.html) · 제목 글자 고르기(type.html) · 본문 지정하기(body.html) · 와우 포인트 적용하기(wow.html)
#   concept.html      컨셉 전부를 분위기 구역 하나로(표현 방식 · 갖춘 범위로 거르기) · styles/{id}.html 스타일 하나
#   type.html         제목 글자 고르기: 표지 제목 글자 스타일 27(data/type.json · 견본은 손으로 쓴 type/type.css · type/type.js가 그 자리에서 그린다)
#   wow.html          와우 포인트 39(기법 하나 = 덱 하나, wow/{번호}.html — scripts/wow.py) · 완성 덱에 한 줄로 넣는 기법(apply)은 wow/parade.html 로 이어 줌
#   print.html · icons.html · ai.html
#   catalog.md        AI가 읽는 차례: 적용 순서 · 스타일 목록 · 구성 목록
# 원천: data/styles.json · data/roles.json · data/patterns.json · data/kit_slides.json · data/rounds.json. 화면과 AI용 목록이 같은 데이터에서 나온다.
# 실행: python3 scripts/gallery.py     (kit.py · kit_thumbs.js · site.py 다음에)
import html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import kit
import refsel as RS   # 참고 장표를 나누는 기준(site.py 와 같다)
import axes          # 표지 분류의 두 축(분위기 · 표현 방식), 원천은 data/axes.json
BASE = kit.BASE
E = lambda s: html.escape(str(s), quote=True)
J = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding='utf-8'))
SD = J('data', 'styles.json'); STYLES = SD['styles']; MOODS = SD['moods']
ROLES = J('data', 'roles.json')['roles']; PAT = {p['id']: p for p in kit.PATTERNS}
slides = J('data', 'kit_slides.json'); rounds = J('data', 'rounds.json')
for r in rounds: r['no'] = int(r['no'])
vis = [r for r in rounds if not r.get('hidden')]
name = lambda r: re.sub(r'^레퍼런스\s*#\d+\s*', '', r['title'])
ver = lambda r: ('?v=' + r['v']) if r.get('v') else ''
VAR = kit.VAR; RN = {r['id']: r for r in ROLES}
SETS = {f: [s for s in slides if s['id'] == 'set' and s.get('fam') == f] for f in kit.FAMS}; SET2 = [s for s in slides if s['id'] == 'set2']
VARN = {(s['role'], s['var']): s['n'] for s in slides if s['id'] == 'var'}   # 구성 모음(kit/{ID}-var.html)의 장 번호
def users(role, v): return [s for s in STYLES if kit.pick(s['id'], role) == v]   # 그 구성을 10장 예시에 쓴 스타일
th = lambda f, deck, n: 'kit/thumbs/%s%s-%d.jpg' % (f, deck, n)
def status(s): return '검증된 세트' if s.get('verified') else '확장 중'
STATUS_NOTE = {'검증된 세트': '10장 예시 · 다른 주제 시험 · 넘침 검사를 통과', '확장 중': '10장 예시는 있으나 검증이 끝나지 않음', '표지 덱': '표지의 색 · 글꼴을 입힌 10장. 표지의 고유한 특징까지 본문에 이어받지는 않음'}
def role_slide(rid, f='B'):   # 그 역할을 맡은 10장 예시의 장 번호
    return next((s['n'] for s in SETS[f] if s.get('role') == rid), None)

NAV = [('present.html', '발표자료'), ('print.html', '인쇄 · 홍보물'), ('icons.html', '아이콘'), ('ai.html', 'AI에게 맡기기')]   # 첫 화면의 카드 넷과 같다
CSS = r'''
:root{--bg:#F7F6F3;--card:#FFFFFF;--ink:#1B1E24;--soft:#5C616B;--line:#E3E1DB;--key:#1F5FD0;--keybg:#E8EFFC;--chip:#EDEBE5;--ok:#1E7B4F;--warn:#9A6400;
  --f:"Noto Sans KR","Apple SD Gothic Neo","Malgun Gothic",sans-serif;--m:ui-monospace,SFMono-Regular,Consolas,monospace}
*{box-sizing:border-box}
[hidden]{display:none!important}
html{scroll-behavior:smooth;scroll-padding-top:76px}
html,body{margin:0;background:var(--bg);color:var(--ink);font-family:var(--f);word-break:keep-all;line-height:1.6}
a{color:inherit}img{max-width:100%;height:auto;display:block;background:var(--chip)}
button{font-family:var(--f);cursor:pointer}
.top{position:sticky;top:0;z-index:10;background:rgba(247,246,243,.94);backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}
.top div{max-width:1280px;margin:0 auto;padding:0 16px;display:flex;align-items:center;gap:8px 26px;flex-wrap:wrap}
.brand{font-weight:900;font-size:18px;text-decoration:none;padding:14px 0;margin-right:10px}
.top nav{display:flex;gap:4px 22px;flex-wrap:wrap}
.top nav a{padding:16px 2px 13px;text-decoration:none;font-size:15px;font-weight:500;border-bottom:3px solid transparent}
.top nav a[aria-current=page]{color:var(--key);border-bottom-color:var(--key);font-weight:700}
.wrap{max-width:1280px;margin:0 auto;padding:28px 16px 80px}
h1{font-size:clamp(28px,4.4vw,44px);font-weight:900;letter-spacing:-.02em;line-height:1.25;margin:0}
h2{font-size:26px;font-weight:900;margin:52px 0 6px;letter-spacing:-.01em}
h3{font-size:17px;margin:28px 0 10px}
h2 small,h3 small{margin-left:10px;font-size:14px;font-weight:400;color:var(--soft);letter-spacing:0}
.lead{margin:10px 0 0;font-size:17px;color:var(--soft);max-width:60ch}
.hero{display:grid;grid-template-columns:1fr auto;gap:20px 40px;align-items:start}
.ask{background:var(--keybg);border-radius:14px;padding:20px 22px;display:flex;gap:14px 20px;align-items:center;flex-wrap:wrap;font-weight:700;font-size:17px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:44px;padding:8px 18px;border-radius:10px;border:2px solid var(--key);background:var(--card);color:var(--key);font:700 15px var(--f);text-decoration:none}
.btn.fill{background:var(--key);color:#fff}
.btn.small{min-height:36px;padding:4px 12px;font-size:14px;border-width:1.5px}
.steps{list-style:none;margin:28px 0 0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:12px;counter-reset:s;font-weight:700}
.steps a{counter-increment:s;display:grid;grid-template-columns:34px 1fr;align-items:center;gap:0 14px;min-height:64px;padding:12px 18px;background:var(--card);border:1px solid var(--line);border-radius:12px;text-decoration:none;font-size:17px}
.steps a::before{content:counter(s);grid-row:1 / 3;width:34px;height:34px;border-radius:50%;background:var(--keybg);color:var(--key);display:grid;place-items:center}
.steps a small{grid-column:2;display:block;font-size:13.5px;font-weight:400;color:var(--soft)}
.steps a:hover,.more a:hover,.short a:hover{border-color:var(--key)}
.more{margin:12px 0 0;display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.more a{display:flex;flex-direction:column;gap:2px;padding:14px 18px;border-radius:12px;background:var(--chip);border:1px solid transparent;text-decoration:none}
.more a b{font-size:16px;white-space:nowrap}.more a b::after{content:" ›";color:var(--soft)}.more a span{font-size:13.5px;color:var(--soft)}
.main4{margin:34px 0 0;display:grid;grid-template-columns:repeat(2,1fr);gap:22px}
.main4 > a{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;text-decoration:none;transition:border-color .15s,box-shadow .15s}
.main4 > a:hover{border-color:var(--key);box-shadow:0 18px 40px -28px rgba(27,30,36,.5)}
.main4 .vis{aspect-ratio:16/8;background:var(--chip);display:grid;grid-template-columns:1fr 1fr;grid-template-rows:1fr 1fr;gap:3px;overflow:hidden}
.main4 .vis img{width:100%;height:100%;object-fit:cover}
.main4 .vis.one{display:block}.main4 .vis.one img{width:100%;height:100%;object-fit:cover}
.main4 .tx{padding:20px 24px 22px;display:grid;grid-template-columns:44px 1fr auto;align-items:center;gap:2px 16px}
.main4 .tx i{grid-row:1 / 3;width:44px;height:44px;border-radius:50%;background:var(--keybg);color:var(--key);display:grid;place-items:center;font:900 20px var(--f);font-style:normal}
.main4 .tx b{font-size:24px;font-weight:900}.main4 .tx span{grid-column:2;font-size:15px;color:var(--soft)}
.main4 .tx::after{content:"›";grid-row:1 / 3;grid-column:3;font-size:34px;color:var(--soft)}
.icons-vis{display:grid!important;grid-template-columns:repeat(6,1fr)!important;grid-template-rows:repeat(2,1fr)!important;place-items:center;padding:18px 28px;background:#EEF2FB!important;color:#1F5FD0}
.icons-vis svg{width:56%;height:auto}
.ai-vis{display:flex!important;flex-direction:column;justify-content:center;gap:12px;padding:22px 28px;background:linear-gradient(135deg,#E8EFFC,#F3EEFB)!important}
.ai-vis p{margin:0;padding:14px 18px;border-radius:12px;background:#fff;font:13.5px/1.6 var(--m);color:var(--ink);box-shadow:0 10px 24px -18px rgba(27,30,36,.5)}
.ai-vis p:nth-child(2){align-self:flex-end;background:#1F5FD0;color:#fff;font-family:var(--f);font-weight:700}
.path{margin:30px 0 0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:20px;counter-reset:pt}
.path .vis .tsv{aspect-ratio:auto;height:100%;border-radius:0}
@media (max-width:1100px) and (min-width:821px){.path{grid-template-columns:repeat(2,minmax(0,1fr))}}
.path > a{counter-increment:pt;display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:16px;overflow:hidden;text-decoration:none}
.path > a:hover{border-color:var(--key)}
.path .vis{aspect-ratio:16/10;display:grid;grid-template-columns:1fr 1fr;gap:3px;background:var(--chip)}.path .vis img{width:100%;height:100%;object-fit:cover}
.path .tx{padding:18px 22px 22px}.path .tx b{display:flex;align-items:center;gap:12px;font-size:21px;font-weight:900}
.path .tx b::before{content:counter(pt);width:34px;height:34px;border-radius:50%;background:var(--keybg);color:var(--key);display:grid;place-items:center;font-size:16px}
.path .tx span{display:block;margin-top:8px;font-size:15px;color:var(--soft)}
.crumb{margin:0 0 10px;font-size:14.5px}.crumb a{color:var(--soft);text-decoration:none}.crumb a:hover{color:var(--key)}
.wowg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,280px),1fr));gap:16px}
.wowg a{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;text-decoration:none}
.wowg a:hover{border-color:var(--key)}.wowg img{aspect-ratio:16/9;object-fit:cover;border-bottom:1px solid var(--line)}
.wowg b{margin:12px 14px 0;font-size:18px}.wowg b small{margin-left:8px;font-size:13.5px;font-weight:500;color:var(--soft)}
.wowg p{margin:4px 14px 0;font-size:14.5px;color:var(--soft);line-height:1.5}.wowg p.w{margin:8px 14px 14px;font-size:13px;color:var(--key)}
.citabs{display:flex;gap:8px;margin:0 0 14px}.citabs button{padding:9px 20px;border-radius:10px;border:1.5px solid var(--line);background:var(--card);font:700 15px var(--f);color:var(--soft)}
.citabs button[aria-pressed=true]{border-color:var(--key);background:var(--keybg);color:var(--key)}
.cig{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:14px}
.cig > div{display:flex;flex-direction:column;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden}
.cig > div:hover{border-color:var(--key)}
.cig .cp{display:flex;flex-direction:column;align-items:stretch;padding:0;border:0;background:none;text-align:left;font:inherit;color:inherit;cursor:pointer}
.cig .cp.ok .pv{outline:3px solid var(--ok);outline-offset:-3px}
.cig .acts2{display:flex;gap:6px;padding:0 14px 14px}.cig .acts2 > *{flex:1;display:inline-flex;justify-content:center;align-items:center;min-height:36px;border-radius:8px;border:1.5px solid var(--line);background:var(--card);font:600 13.5px var(--f);color:var(--ink);text-decoration:none;cursor:pointer}
.cig .acts2 > *:hover{border-color:var(--key);color:var(--key)}.cig .acts2 > .ok{border-color:var(--ok);color:var(--ok)}
.toast{position:fixed;left:50%;bottom:24px;transform:translateX(-50%);z-index:30;padding:12px 20px;border-radius:999px;background:var(--ink);color:#fff;font-size:14.5px;font-weight:700;box-shadow:0 12px 30px -10px rgba(0,0,0,.5)}.toast[hidden]{display:none}
.cig .pv{height:190px;display:grid;place-items:center;padding:18px;background:repeating-conic-gradient(#ECEDEF 0 25%,#fff 0 50%) 0 0/18px 18px}
.cig .pv.dk{background:repeating-conic-gradient(#2A3A55 0 25%,#33465F 0 50%) 0 0/18px 18px}
.cig .pv{overflow:hidden}.cig .pv img{max-width:100%;max-height:154px;width:auto;height:auto;object-fit:contain;background:none}
.cig b{display:block;padding:12px 14px 2px;font-size:15.5px}.cig .cp span{display:block;padding:0 14px 10px;font-size:13px;color:var(--soft)}
.ico{display:grid;grid-template-columns:repeat(auto-fill,minmax(112px,1fr));gap:10px}
.ico button{display:flex;flex-direction:column;align-items:center;gap:8px;padding:16px 8px 12px;background:var(--card);border:1px solid var(--line);border-radius:12px;font:500 13px/1.35 var(--f);color:var(--ink);text-align:center}
.ico button:hover{border-color:var(--key);color:var(--key)}.ico svg{width:34px;height:34px}
.ico button.ok{border-color:var(--ok);color:var(--ok)}
.aisteps{margin:18px 0 0;padding:0;list-style:none;display:grid;grid-template-columns:repeat(5,1fr);gap:10px;counter-reset:ai}
.aisteps li{counter-increment:ai;padding:16px;background:var(--card);border:1px solid var(--line);border-radius:12px;font-size:15px;line-height:1.5}
.aisteps li::before{content:counter(ai);display:grid;place-items:center;width:30px;height:30px;margin-bottom:10px;border-radius:50%;background:var(--keybg);color:var(--key);font-weight:900}
.aisteps b{display:block;font-size:16.5px}
.finder{margin:40px 0 0;padding:24px;border-radius:16px;background:var(--card);border:1px solid var(--line)}
.finder h2{margin:0 0 4px}.finder .note{margin:0 0 16px}
.tools{display:flex;flex-wrap:wrap;gap:10px 14px;align-items:center;margin:14px 0 18px}
.chips{display:flex;flex-wrap:wrap;gap:8px}
.chips button{border:1px solid #C9C6BE;background:var(--card);font:500 15px var(--f);padding:8px 18px;border-radius:999px;color:var(--ink)}
.chips button[aria-pressed=true]{background:var(--ink);border-color:var(--ink);color:#fff}
.tools input[type=search]{flex:1 1 220px;min-width:0;font:15px var(--f);padding:10px 14px;border:1px solid #C9C6BE;border-radius:10px;background:var(--card);color:var(--ink)}
.tools label{display:inline-flex;align-items:center;gap:8px;font-size:15px}
.tools input[type=checkbox],.cmp input{width:20px;height:20px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,380px),1fr));gap:20px}
.sc{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:10px;display:flex;flex-direction:column}
.sc .cv img{border-radius:8px;aspect-ratio:16/9;object-fit:cover}
.tri{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;margin-top:6px}.mc .tri{gap:1px;margin:0;border-bottom:1px solid var(--line)}.mc .tri img{border:0}
.sc .tri img{border-radius:6px;aspect-ratio:16/9;object-fit:cover;border:1px solid var(--line)}
.sc h3{margin:12px 6px 0;font-size:20px}
.sc p{margin:2px 6px 0;font-size:14.5px;color:var(--soft)}
.sc .ft{margin:12px 6px 4px;display:flex;flex-wrap:wrap;gap:8px 12px;align-items:center}
.badge{display:inline-block;padding:3px 10px;border-radius:999px;background:var(--chip);font-size:13px;font-weight:500;color:var(--soft)}
.badge.ok{background:#E2F2E9;color:var(--ok)}.badge.wip{background:#FBF0D9;color:var(--warn)}
.cmp{margin-left:auto;display:inline-flex;align-items:center;gap:6px;font-size:14px}
.minis{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,210px),1fr));gap:14px}
.mc{background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden;font-size:13px;display:flex;flex-direction:column}
.mc img{aspect-ratio:16/9;object-fit:cover;border-bottom:1px solid var(--line)}
.mc b{display:block;margin:8px 10px 0;font-size:14.5px;line-height:1.4}.mc small{font-weight:400;color:var(--soft)}
.mc p{margin:3px 10px 0;color:var(--soft);line-height:1.5}
a.mc{text-decoration:none}.mc > b:last-child{margin-bottom:10px}
.mc .lk{margin-top:auto;padding:8px 10px 10px;color:var(--ink)}
.mc .tg,.sc .tg{color:var(--key);font-weight:700}
.sc .tg{margin:0 0 4px;font-size:14px}
.axf{display:grid;gap:8px;margin:10px 0 16px}.axf .chips{align-items:center}.axf .chips span{font-size:14px;color:var(--soft);min-width:70px}
.axf .chips button{padding:6px 14px}.axf .chips i{font-style:normal;opacity:.6;font-size:13px}.axf .zero{opacity:.4}
.scd{font-size:14px;color:var(--soft)}.scd summary{cursor:pointer}.scd dl{display:grid;grid-template-columns:max-content 1fr;gap:4px 14px;margin:8px 0}.scd dt{font-weight:700;color:var(--ink)}.scd dd{margin:0}
.ccg{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,290px),1fr));gap:18px}
.cc{background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;display:flex;flex-direction:column}.cc[hidden],.ccs[hidden]{display:none}
.cc .cv{display:block}.cc .cv img{display:block;width:100%;aspect-ratio:16/9;object-fit:cover}
.cc .st{display:grid;grid-template-columns:repeat(3,1fr);gap:1px;background:var(--line);border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.cc .bd{padding:12px 14px 0}.cc .tg{margin:0;font-size:13.5px;color:var(--key);font-weight:700}.cc h3{margin:2px 0 0;font-size:17px;line-height:1.4}.cc h3 small{font-weight:400;color:var(--soft);font-size:13px}
.cc .ds{margin:4px 0 0;font-size:14px;line-height:1.5;color:var(--soft);display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.cc .ft{margin-top:auto;padding:10px 14px 12px;display:flex;flex-wrap:wrap;gap:6px 10px;align-items:center;font-size:13.5px}
.cc .st.n1{background:var(--card)}.cc .st.n1 img{border-right:1px solid var(--line)}.scd{margin:0}.axf .note{margin:0}#mood-1 h2,.ccs:first-of-type h2{margin-top:28px}
.brs[hidden],.way[hidden],.bd1[hidden],.brn a[hidden]{display:none}.way h3{margin:16px 0 8px}.brs .way+.way{margin-top:20px}.brs{scroll-margin-top:16px}
.badge.sc0{background:#1F2328;color:#fff}.badge.sc1{background:#DCE6F8;color:#1D3F7A}
.lt2{display:grid;grid-template-columns:1fr 1fr;gap:1px;background:var(--line);border-bottom:1px solid var(--line)}.lt2 img{border-bottom:0}
.ltg{grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr))}.ltf{margin:4px 0 16px}
.short{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.short a{display:grid;grid-template-columns:1fr auto;align-items:center;gap:0 8px;padding:14px 16px;background:var(--bg);border:1px solid var(--line);border-radius:10px;text-decoration:none;font-weight:700}
.short a small{grid-column:1;font-size:13px;font-weight:400;color:var(--soft);line-height:1.45}
.short a::after{grid-row:1 / 3;grid-column:2}
.short a::after{content:"›";color:var(--soft);font-size:20px}
.var3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.vc{text-decoration:none;background:var(--card);border:1px solid var(--line);border-radius:12px;overflow:hidden;display:flex;flex-direction:column;font-size:14px}
.vc img{aspect-ratio:16/9;object-fit:cover;border-bottom:1px solid var(--line);width:100%}
.vc b{display:block;margin:10px 12px 0;font-size:16.5px}.vc p{margin:4px 12px 0;color:var(--soft);line-height:1.55}.vc p:last-child{margin-bottom:12px}
.vc p.w{color:var(--ink)}.vc.on{border-color:var(--key);box-shadow:0 0 0 2px var(--key)}
.sw{position:sticky;top:58px;z-index:5;background:var(--bg);padding:10px 0;margin:18px 0 0;display:flex;gap:8px 12px;align-items:center;flex-wrap:wrap;font-size:14px;border-bottom:1px solid var(--line)}
.sw .chips button{padding:6px 14px;font-size:14px}
@media (max-width:820px){.main4,.path{grid-template-columns:1fr}.main4 .tx b{font-size:20px}.aisteps{grid-template-columns:1fr 1fr}.steps{grid-template-columns:1fr;gap:8px}.steps a{min-height:0;padding:10px 14px;font-size:16px}.steps a small{display:none}.steps a::before{width:28px;height:28px;grid-row:auto}.more{grid-template-columns:1fr 1fr 1fr;gap:8px}.more a{padding:10px 12px}.more a span{display:none}.more a b{font-size:14px;white-space:nowrap}.finder{padding:16px}.short{grid-template-columns:1fr 1fr}.short a{padding:10px 12px;font-size:14px}.var3{grid-template-columns:1fr}.sw{top:0}.sw .chips{flex-wrap:nowrap;overflow-x:auto;scrollbar-width:none;max-width:100%}.sw .chips button{white-space:nowrap}}
.note{margin:12px 0 0;font-size:14px;color:var(--soft)}
.empty{padding:40px 0;text-align:center;color:var(--soft)}
table{border-collapse:collapse;width:100%;font-size:14px;background:var(--card);border-radius:10px;overflow:hidden}
th,td{padding:10px 12px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}th{white-space:nowrap;background:var(--chip);font-weight:700}
.tw{overflow-x:auto}
.view{background:#111;border-radius:12px;overflow:hidden}.view iframe{display:block;width:100%;aspect-ratio:16/9;border:0;background:#111}
.two{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:24px;align-items:start}
.kv{margin:0;display:grid;grid-template-columns:92px 1fr;gap:8px 12px;font-size:14.5px}.kv dt{color:var(--soft)}.kv dd{margin:0}
.kv ul{margin:0;padding-left:1.1em}
.acts{display:flex;flex-wrap:wrap;gap:8px;margin-top:14px}
pre.req{white-space:pre-wrap;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:14px;font:13.5px/1.6 var(--m);margin:10px 0 0;overflow-wrap:anywhere}
details{background:var(--card);border:1px solid var(--line);border-radius:10px;margin:10px 0;padding:0 14px}
summary{padding:12px 0;font-weight:700;cursor:pointer}
.tray{position:fixed;left:50%;bottom:16px;transform:translateX(-50%);z-index:20;background:var(--ink);color:#fff;border-radius:999px;padding:8px 10px 8px 18px;display:flex;gap:12px;align-items:center;font-size:14.5px;box-shadow:0 12px 30px -10px rgba(0,0,0,.5)}
.tray[hidden]{display:none}.tray button{border:0;border-radius:999px;padding:8px 16px;font:700 14px var(--f);background:#fff;color:var(--ink)}
dialog{width:min(1240px,calc(100vw - 24px));max-height:calc(100vh - 24px);padding:18px;border:0;border-radius:14px;background:var(--bg);color:var(--ink)}
dialog::backdrop{background:rgba(20,22,26,.6)}
.cmpgrid{display:grid;gap:14px}.cmpgrid .row{display:grid;grid-template-columns:140px repeat(5,1fr);gap:6px;align-items:center}
.cmpgrid .row b{font-size:15px}.cmpgrid img{border-radius:6px;aspect-ratio:16/9;object-fit:cover;border:1px solid var(--line)}
:focus-visible{outline:3px solid var(--key);outline-offset:2px}
footer{margin-top:56px;font-size:13px;color:var(--soft)}
@media (max-width:820px){.top{position:static}.top div{flex-wrap:nowrap;gap:0 14px}.brand{font-size:15px;padding:10px 0;margin-right:0;white-space:nowrap}
  .top nav{flex-wrap:nowrap;gap:0 16px;overflow-x:auto;scrollbar-width:none;white-space:nowrap;min-width:0}.top nav::-webkit-scrollbar{display:none}.top nav a{padding:12px 2px 9px;font-size:14px}
  html{scroll-padding-top:12px}.hero,.two{grid-template-columns:1fr}.cmpgrid .row{grid-template-columns:repeat(3,1fr)}.cmpgrid .row b{grid-column:1 / -1}}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''
COPY_JS = r'''
document.addEventListener('click', async e => {
  const b = e.target.closest('[data-copy]'); if (!b) return;
  const t = document.getElementById(b.dataset.copy).textContent, old = b.textContent;
  try { await navigator.clipboard.writeText(t); b.textContent = '요청문을 복사했습니다 — AI 대화창에 붙여 넣으세요'; }
  catch (err) { const r = document.createRange(); r.selectNodeContents(document.getElementById(b.dataset.copy)); getSelection().removeAllRanges(); getSelection().addRange(r); b.textContent = '아래 글을 직접 복사하세요'; }
  setTimeout(() => { b.textContent = old; }, 2600);
});
'''
def page(path, title, desc, cur, body, js='', up='', head=''):
    nav = ''.join('<a href="%s%s"%s>%s</a>' % (up, h, ' aria-current="page"' if h == cur else '', E(t)) for h, t in NAV)
    s = '''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title>
<meta name="description" content="%s">
<link rel="alternate" type="text/markdown" href="%scatalog.md" title="AI가 읽는 목록">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;900&display=swap">
<style>%s</style>%s
</head>
<body>
<!-- 이 파일은 scripts/gallery.py 가 만든다. 손으로 고치지 말 것 -->
<header class="top"><div><a class="brand" href="%sindex.html">발표 디자인 라이브러리</a><nav aria-label="메뉴">%s</nav></div></header>
<main class="wrap">
%s
<footer>모든 기관명 · 수치 · 사례는 가상 예시입니다. 새 발표에 그대로 가져오지 마세요. 사진은 AI로 만든 것이고, 글꼴은 모두 SIL Open Font License 1.1(<a href="%sfonts/LICENSES.md">저작권 고지</a>).</footer>
</main>
<script>%s%s</script>
</body>
</html>
''' % (E(title), E(desc), up, CSS, head, up, nav, body, up, COPY_JS, js)
    os.makedirs(os.path.dirname(os.path.join(ROOT, path)) or ROOT, exist_ok=True)
    open(os.path.join(ROOT, path), 'w', encoding='utf-8').write(s)
    return len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', re.sub(r'<(script|style).*?</\1>', '', s, flags=re.S))))

# ── AI 요청문 두 가지 ──
RULES = '''지킬 것:
- 자료를 실제로 열어 읽은 뒤에 적용해 주세요. 주소를 열 수 없으면 읽은 척하지 말고 열 수 없다고 말해 주세요.
- 먼저 장마다 "전하려는 것 · 고른 구성 · 제목"을 표로 보여 주고, 제가 확인하면 만들어 주세요.
- 스타일은 하나만 쓰고, 장마다 내용에 맞는 구성을 고릅니다. 한 장에 구성 하나.
- 예시에 들어 있는 기관명 · 수치 · 사례는 가상입니다. 제 발표에 가져오지 마세요. 제가 주지 않은 숫자를 지어내지 마세요.
- 내용이 많으면 글자를 줄이지 말고 장을 나눠 주세요. 제 핵심 내용을 임의로 빼지 마세요.'''
REQ_PICK = '''제가 올린 발표 내용에 어울리는 디자인을 아래 갤러리에서 골라 적용해 주세요.

1. 목록 읽기: %scatalog.md
2. 제 발표의 내용과 자리(누구에게, 몇 분)를 보고 목록의 '스타일 세트'나 '완성 덱' 가운데 하나를 고르고, 이유를 한 줄로 말해 주세요.
3. 고른 디자인의 적용 안내(목록에 적힌 주소)를 읽고, 10장 안팎의 발표 HTML 파일 하나로 만들어 주세요.
4. 표지나 결론처럼 꼭 기억시킬 한두 장에는 목록의 '와우 포인트' 가운데 어울리는 것을 하나 골라 써 주세요. 고른 기법과 이유도 알려 주세요.

%s''' % (BASE, RULES)
def req_apply(s):
    return '''제가 올린 발표 내용에 '%s' 스타일(ID: %s)을 적용해 발표 HTML 파일 하나로 만들어 주세요.

1. 적용 안내 읽기: %skit/%s.md  (디자인 규칙 · 구성별 코드 · HTML 뼈대가 들어 있습니다)
2. 완성 예시 보기: %skit/%s-set.html  (10장: 표지 · 흐름 · 개념 · 비교 · 절차 · 사례 · 실습 · 수치 · 요약 · 마무리)
   구성 모음: %skit/%s-var.html  (역할마다 배치가 다른 구성 셋. 예시의 조합을 따라 하지 말고 제 내용에 맞는 구성을 골라 주세요)
3. 유지할 것: %s
4. 바꿔도 되는 것: %s
5. 피할 것: %s

%s''' % (s['name'], s['id'], BASE, s['id'], BASE, s['id'], BASE, s['id'], ' / '.join(s['keep']), ' / '.join(s['change']), ' / '.join(s['avoid']), RULES)

# ── 표지 레퍼런스(이어지는 본문이 없는 디자인) ──
covers = sorted([r for r in vis if r['role'] == '표지' and r.get('series') not in ('분위기 표지', '선과 글자')], key=lambda r: r['no'])   # 분위기 표지 · 선과 글자는 아래 따로 묶는다
CDECK = {m['no']: m for m in J('data', 'cover_decks.json')}   # scripts/covers.py 가 만든 표지별 10장 덱
_ap = axes.problems([r['no'] for r in vis if r['role'] == '표지'])
if _ap: sys.exit('data/axes.json 확인:\n' + '\n'.join(_ap))
def cover_card(r, up=''):
    f = r.get('family'); no = r['no']; d = CDECK.get(no)
    if not d: return ''
    ax = axes.of(no) or {}
    return ('<article class="mc item" data-kind="cover" data-mood="%s" data-form="%s" data-q="%s"><a href="%scovers/%d.html" target="_blank" rel="noopener"><img src="%s%s%s" alt="%s 표지" loading="lazy" width="640" height="360">'
            '<span class="tri">%s</span></a>'
            '<b>%s <small>#%d</small></b><p class="tg">%s</p><p>%s</p>'
            '<p class="lk"><a href="%scovers/%d.html" target="_blank" rel="noopener">10장 넘겨 보기</a> · <a href="%s%s%s">원본 표지</a></p></article>') % (
        E(ax.get('mood', '')), E(ax.get('form', '')), E(name(r) + ' ' + axes.label(ax)), up, no, up, E(r['thumb']), ver(r), E(name(r)),
        ''.join('<img src="%scovers/thumbs/%d-%d.jpg" alt="%s 본문 예" loading="lazy" width="640" height="360">' % (up, no, k, E(name(r))) for k in (2, 4, 8)),
        E(name(r)), no, E(axes.label(ax)), ('<span class="badge ok">표지의 장치를 본문까지</span> %s' % E(d['device'])) if d.get('bespoke') else
        ('<span class="badge">색 · 글꼴만 맞춤</span> 배치는 <a href="%sstyles/%s.html">%s</a>에서' % (up, d['base'], E(kit.NAMES[d['base']]))), up, no, up, E(r['file']), ver(r))

# ── concept.html: 컨셉 정하기 — 모두 한 목록. 구역은 분위기 하나로만 나누고, 표현 방식으로 좁히고, 갖춘 범위는 카드 표시로 알린다(2026-12-23 재정비) ──
import linetype, moodcover
LT = [r for r in vis if r.get('series') == '선과 글자']
LT_SUB = [v['name'] for v in linetype.SUBS.values()]
MC = [r for r in vis if r.get('series') == moodcover.SERIES]
MC_MOOD = [k for k in moodcover.MOODS if any(r.get('mood') == k for r in MC)]
DECKS = sorted([r for r in vis if r.get('show_in') == 'concept'], key=lambda r: r['no'])   # 표지부터 본문까지 직접 만든 덱(rounds.json 의 show_in: concept)
_ap = axes.problems([r['no'] for r in DECKS])
if _ap: sys.exit('data/axes.json 확인:\n' + '\n'.join(_ap))
SCOPE = list(axes.SCOPES)   # 스타일 세트 · 완성 덱 · 표지+본문 · 표지
IMG = lambda src, alt: '<img src="%s" alt="%s" loading="lazy" width="640" height="360">' % (E(src), E(alt))
A = lambda href, t, new=True: '<a href="%s"%s>%s</a>' % (E(href), ' target="_blank" rel="noopener"' if new else '', t)
def concepts():
    """컨셉 정하기에 놓을 것 전부를 같은 모양으로: 두 축 · 갖춘 범위 · 표지 · 미리보기 · 설명 · 링크"""
    out = []
    for s in STYLES:
        page_ = 'styles/%s.html' % s['id']
        out.append(dict(key='s' + s['id'], no='', name=s['name'], ax=axes.of_style(s['id']), scope='스타일 세트', href=page_, tab=False, cover=th(s['id'], '-set', 1),
            strip=[th(s['id'], '-set', role_slide(k, s['id'])) for k in ('flow', 'compare', 'numbers')], desc=s['use'], wip=not s.get('verified'),
            links=[A(page_, '전체 장표 보기', False)], cmp=s['id']))
    for r in covers:
        no = r['no']; d = CDECK.get(no)
        if d: out.append(dict(key='c%d' % no, no=no, name=name(r), ax=axes.of(no), scope='완성 덱', href='covers/%d.html' % no, cover=r['thumb'] + ver(r),
            strip=['covers/thumbs/%d-%d.jpg' % (no, k) for k in (2, 4, 8)], desc=d['device'] if d.get('bespoke') else '표지의 색 · 글꼴을 본문에 맞춤',
            links=[A('covers/%d.html' % no, '10장 넘겨 보기'), A(r['file'] + ver(r), '원본 표지', False)]))
    for r in DECKS:
        out.append(dict(key='c%d' % r['no'], no=r['no'], name=name(r), ax=axes.of(r['no']), scope='완성 덱', href=r['file'] + ver(r), cover=r['thumb'] + ver(r), strip=[],
            desc=(r.get('takeaway') or r.get('topic') or '').split(': ')[0], links=[A(r['file'] + ver(r), '넘겨 보기 · 코드 복사')]))
    for r in LT + MC:
        no = r['no']; f = r['file'] + ver(r); pair = r in LT; body = f + ('&' if ver(r) else '?') + 'v=body'
        out.append(dict(key='c%d' % no, no=no, name=name(r), ax=axes.of(no), scope='표지+본문' if pair else '표지', href=f, cover=r['thumb'] + ver(r),
            strip=[r['body_thumb'] + ver(r)] if pair else [], desc=r.get('takeaway') or '',
            links=[A(f, '표지')] + ([A(body, '본문')] if pair else []) + [A('deck.html?cover=%d' % no, '본문까지 넘겨 보기'), A(RS.light(r), '가벼운 코드')]))
    # 분위기 → 어디에나 무난한 것 먼저 → 세부 분위기 → 갖춘 것이 많은 순 → 번호
    return sorted(out, key=lambda c: (axes.MOOD_ORDER.index(c['ax']['mood']), not c['ax'].get('general'), axes.SUB_ORDER.index(c['ax']['sub']), SCOPE.index(c['scope']), bool(c.get('wip')), c['no'] or 0, c['key']))
def concept_card(c):
    ax = c['ax']; tab = '' if c.get('tab') is False else ' target="_blank" rel="noopener"'
    return ('<article class="cc" id="%s" data-mood="%s" data-form="%s" data-scope="%s"><a class="cv" href="%s"%s>%s%s</a>'
            '<div class="bd"><p class="tg">%s · %s%s</p><h3>%s%s</h3><p class="ds">%s</p></div>'
            '<div class="ft"><span class="badge sc%d" title="%s">%s</span>%s<span class="lk">%s</span>%s</div></article>') % (
        c['key'], E(ax['mood']), E(ax['form']), E(c['scope']), E(c['href']), tab, IMG(c['cover'], c['name'] + ' 표지'),
        '<span class="st n%d">%s</span>' % (len(c['strip']), ''.join(IMG(t, c['name'] + ' 본문 예') for t in c['strip'])) if c['strip'] else '',
        E(ax['sub']), E(ax['form']), ' · <b>어디에나 무난</b>' if ax.get('general') else '', E(c['name']), ' <small>#%d</small>' % c['no'] if c['no'] else '', E(c['desc']),
        SCOPE.index(c['scope']), E(axes.SCOPES[c['scope']]), E(c['scope']), '<span class="badge wip" title="%s">확장 중</span>' % E(STATUS_NOTE['확장 중']) if c.get('wip') else '', ' · '.join(c['links']),
        '<label class="cmp"><input type="checkbox" class="cmpbox" value="%s" aria-label="%s 비교에 담기"> 비교</label>' % (c['cmp'], E(c['name'])) if c.get('cmp') else '')
CC = concepts()
def cc_chips(lab, key, order, get):
    return '<div class="chips" role="group" aria-label="%s"><span>%s</span><button type="button" data-ax="%s" data-v="" aria-pressed="true">전체</button>%s</div>' % (
        E(lab), E(lab), key, ''.join('<button type="button" data-ax="%s" data-v="%s" aria-pressed="false">%s <i>%d</i></button>' % (key, E(v), E(v), n) for v in order for n in [sum(1 for c in CC if get(c) == v)] if n))
H = ['<p class="crumb"><a href="present.html">← 발표자료 고르기</a></p><h1>컨셉 정하기</h1>'
     '<p class="lead">발표 전체의 겉모습을 정합니다. <b>어떤 자리인지(분위기)</b>로 먼저 고르고, <b>무엇으로 그렸는지(표현 방식)</b>로 좁히세요.</p>'
     '<div class="axf" id="axf">' + cc_chips('분위기', 'mood', axes.MOOD_ORDER, lambda c: c['ax']['mood']) + cc_chips('표현 방식', 'form', axes.FORM_ORDER, lambda c: c['ax']['form'])
     + cc_chips('갖춘 범위', 'scope', SCOPE, lambda c: c['scope'])
     + '<details class="scd"><summary>갖춘 범위란?</summary><p class="note">고르면 무엇이 함께 오는지입니다. 디자인 종류가 아닙니다.</p><dl>%s</dl></details>' % ''.join('<dt>%s</dt><dd>%s</dd>' % (E(k), E(v)) for k, v in axes.SCOPES.items())
     + '<p class="note" id="axn" aria-live="polite">%d개</p></div>' % len(CC)]
for m in axes.MOOD_ORDER:
    cs = [c for c in CC if c['ax']['mood'] == m]
    if cs: H.append('<section class="ccs" id="mood-%d"><h2>%s <small><span class="n">%d</span>개 — %s</small></h2><div class="ccg">%s</div></section>' % (
        axes.MOOD_ORDER.index(m) + 1, E(m), len(cs), E(axes.MOODS[m]['desc']), '\n'.join(concept_card(c) for c in cs)))
H.append('<p class="note" id="axz" hidden>고른 조건을 모두 만족하는 것이 없습니다. 조건 하나를 전체로 돌려 보세요.</p>')
CC_JS = r"""
// 세 줄을 함께 적용해 거르고, 단추의 개수도 다른 줄의 선택에 맞춰 다시 센다
const axf = document.getElementById('axf'), cards = [...document.querySelectorAll('.cc')];
function pick(){ const p = {}; axf.querySelectorAll('button[aria-pressed="true"]').forEach(x => { if (x.dataset.v) p[x.dataset.ax] = x.dataset.v; }); return p; }
function draw(){ const p = pick(), fit = (c, q) => Object.keys(q).every(k => c.dataset[k] === q[k]); let n = 0;
  cards.forEach(c => { c.hidden = !fit(c, p); if (!c.hidden) n++; });
  document.querySelectorAll('.ccs').forEach(s => { const k = s.querySelectorAll('.cc:not([hidden])').length; s.hidden = !k; s.querySelector('.n').textContent = k; });
  axf.querySelectorAll('button[data-v]:not([data-v=""])').forEach(b => { const q = Object.assign({}, p, {[b.dataset.ax]: b.dataset.v}), k = cards.filter(c => fit(c, q)).length;
    b.querySelector('i').textContent = k; b.classList.toggle('zero', !k); });
  document.getElementById('axn').textContent = n + '개'; document.getElementById('axz').hidden = n > 0; }
function set(ax, v){ axf.querySelectorAll('button[data-ax="' + ax + '"]').forEach(x => x.setAttribute('aria-pressed', x.dataset.v === v)); }
axf.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; set(b.dataset.ax, b.dataset.v); draw(); });
// 옛 구역 주소로 들어오면 같은 것만 거른 상태로 연다
const old = {styles: ['scope', '스타일 세트'], covers: ['scope', '완성 덱'], decks: ['scope', '완성 덱'], linetype: ['scope', '표지+본문'], moodcover: ['scope', '표지']}[location.hash.slice(1)];
if (old) set(old[0], old[1]);
draw();
"""
H.append('<pre class="req" id="reqPick" hidden>%s</pre>' % E(REQ_PICK))
H.append('<div class="tray" id="tray" hidden><span id="trayN"></span><button type="button" id="trayGo">비교하기</button><button type="button" id="trayX" aria-label="비교 비우기">비우기</button></div>'
         '<dialog id="cmp" aria-label="스타일 비교"><div class="cmpgrid" id="cmpgrid"></div><div class="acts"><button type="button" class="btn" id="cmpClose">닫기</button></div></dialog>')
INDEX_JS = r'''
const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const S = %s;
let picked = [];
// 비교: 스타일을 둘 이상 담아 같은 구성끼리 나란히 본다
function tray(){ picked = $$('.cmpbox:checked').map(c => c.value); $('#tray').hidden = picked.length < 1; $('#trayN').textContent = picked.length < 2 ? '비교할 스타일을 하나 더 담으세요' : picked.length + '개 담음'; $('#trayGo').disabled = picked.length < 2; }
document.addEventListener('change', e => { if (e.target.classList.contains('cmpbox')) tray(); });
$('#trayX').addEventListener('click', () => { $$('.cmpbox').forEach(c => c.checked = false); tray(); });
$('#trayGo').addEventListener('click', () => {
  $('#cmpgrid').innerHTML = picked.map(id => { const s = S[id]; return `<div class="row"><b><a href="styles/${id}.html">${s.name}</a></b>` + s.th.map((t, i) => `<img src="${t}" alt="${s.name} ${s.lab[i]}" loading="lazy">`).join('') + '</div>'; }).join('');
  $('#cmp').showModal(); $('#cmpClose').focus(); });
$('#cmp').addEventListener('click', e => { if (e.target.id === 'cmpClose' || e.target === $('#cmp')) $('#cmp').close(); });
''' % json.dumps({s['id']: {'name': s['name'], 'th': [th(s['id'], '-set', n) for n in (1, role_slide('flow', s['id']), role_slide('compare', s['id']), role_slide('numbers', s['id']), 10)], 'lab': ['표지', '흐름', '비교', '수치', '마무리']} for s in STYLES}, ensure_ascii=False)
sizes = {'concept': page('concept.html', '컨셉 정하기 — 발표 디자인 라이브러리', '분위기 · 표현 방식 두 축으로 고르는 발표 컨셉 %d개. 갖춘 범위: %s.' % (len(CC), ' · '.join('%s %d' % (k, sum(1 for c in CC if c['scope'] == k)) for k in SCOPE)), 'present.html', '\n'.join(H), INDEX_JS + CC_JS)}

# ── 역할별 구성 셋(스타일 화면 · 본문 구성 · catalog 가 함께 쓴다) ──
def var_cards(role, f, up='', mark=False):
    """그 역할의 구성 셋을 스타일 f 로 나란히. mark = 그 스타일의 10장 예시가 쓴 구성에 표시"""
    out = []
    for v in VAR['roles'][role]:
        n = VARN[(role, v['v'])]; on = mark and role in VAR['order'] and kit.pick(f, role) == v['v']
        use = ' · '.join(u['name'] for u in users(role, v['v']))
        out.append('<a class="vc%s" href="%skit/%s-var.html#%d" target="_blank" rel="noopener" data-n="%d"><img src="%s%s" alt="%s · %s" loading="lazy" width="640" height="360">'
                   '<b>%s%s</b><p class="w">%s</p><p>이럴 때 · %s</p><p>분량 · %s%s</p></a>' % (
            ' on' if on else '', up, f, n, n, up, th(f, '-var', n), E(RN[role]['name']), E(v['name']), E(v['name']), ' <span class="badge ok">이 예시에 씀</span>' if on else '',
            E(v['look']), E(v['when']), E(v['cond']), '' if mark or role not in VAR['order'] else ('<br>10장 예시에 쓴 스타일 · ' + E(use or '없음'))))
    return '<div class="var3">%s</div>' % ''.join(out)

# ── styles/{id}.html ──
for s in STYLES:
    f, st, up = s['id'], status(s), '../'
    fam_cov = [r for r in covers if r.get('family') == f]
    B = ['<p class="crumb"><a href="../concept.html">← 컨셉 정하기</a></p><h1>%s</h1><p class="lead">%s</p><p class="note"><span class="badge %s">%s</span> %s%s</p>' % (
        E(s['name']), E(s['use']), 'ok' if s.get('verified') else 'wip', '10장 세트 · ' + st, E(STATUS_NOTE[st]), (' · 확인한 날 ' + E(s['verified']['date'])) if s.get('verified') else '')]
    if s.get('todo'): B.append('<p class="note"><b>남은 일</b> · %s</p>' % E(s['todo']))
    B.append('<div class="two"><div><div class="view"><iframe src="../kit/%s-set.html" title="%s 10장 예시 발표" loading="lazy"></iframe></div><p class="note">화면을 누르거나 → 키로 넘깁니다. <a href="../kit/%s-set.html" target="_blank" rel="noopener">새 창에서 크게 보기</a></p></div>' % (f, E(s['name']), f))
    B.append('<div><dl class="kv"><dt>분위기 · 표현 방식</dt><dd>%s</dd><dt>유지할 것</dt><dd><ul>%s</ul></dd><dt>바꿔도 됨</dt><dd><ul>%s</ul></dd><dt>피할 것</dt><dd><ul>%s</ul></dd></dl>' % (
        E(axes.label(axes.of_style(f))), ''.join('<li>%s</li>' % E(x) for x in s['keep']), ''.join('<li>%s</li>' % E(x) for x in s['change']), ''.join('<li>%s</li>' % E(x) for x in s['avoid'])))
    B.append('<div class="acts"><button type="button" class="btn fill" data-copy="req">이 스타일 적용 요청문 복사</button><a class="btn" href="../kit/%s-set.html" download="%s-예시발표.html">예시 발표 내려받기(.html)</a></div>' % (f, E(s['name'])))
    B.append('<p class="note">내려받은 파일은 글꼴 · 그림이 안에 들어 있어 인터넷 없이 열립니다. AI가 새로 만든 발표는 열 때 인터넷이 필요합니다.</p></div></div>')
    B.append('<h2>전체 장표 <small>10장 — 역할마다 한 장. 예시 내용은 가상입니다</small></h2><div class="minis">%s</div>' % ''.join(
        '<a class="mc" href="../kit/%s-set.html#%d" target="_blank" rel="noopener"><img src="../%s" alt="%s %d장" loading="lazy" width="640" height="360"><b>%d. %s</b></a>' % (
            f, x['n'], th(f, '-set', x['n']), E(s['name']), x['n'], x['n'], E(x['title'])) for x in SETS[f]))
    B.append('<p class="note">이 스타일의 짜임 · %s. 스타일마다 구성 조합이 다릅니다.</p>' % ' / '.join('%s = %s' % (E(RN[r]['name'].split(' · ')[0]), E(next(v['name'] for v in VAR['roles'][r] if v['v'] == kit.pick(f, r)))) for r in VAR['order']))
    B.append('<h2>다른 내용에 써 보기 <small>성격이 다른 본문 %d장 — 가상 주제: 학교 독서 활동</small></h2><div class="minis">%s</div>' % (len(SET2), ''.join(
        '<a class="mc" href="../kit/%s-set2.html#%d" target="_blank" rel="noopener"><img src="../%s" alt="" loading="lazy" width="640" height="360"><b>%s</b></a>' % (f, x['n'], th(f, '-set2', x['n']), E(x['title'])) for x in SET2)))
    B.append('<h2>다른 구성으로 바꾸기 <small>역할마다 배치가 다른 구성 셋 — 내용에 맞는 것을 고릅니다</small></h2><p class="note">파란 테두리가 위 10장 예시에 쓴 구성입니다. 나머지 둘도 이 스타일로 그대로 쓸 수 있습니다. <a href="../kit/%s-var.html" target="_blank" rel="noopener">구성 모음 넘겨 보기</a></p>' % f)
    for r in VAR['order'] + VAR['extra']: B.append('<h3>%s <small>%s</small></h3>%s' % (E(RN[r]['name']), E(RN[r]['purpose']), var_cards(r, f, '../', True)))
    B.append('<h2>AI에게 전달하기</h2><p class="note">아래 요청문을 복사해 발표 내용과 함께 AI 대화창에 붙여 넣으세요. 주소만 건네는 것으로는 적용이 끝나지 않습니다. AI가 구성안을 먼저 보여 주면 확인한 뒤 만들게 하세요.</p><pre class="req" id="req">%s</pre>' % E(req_apply(s)))
    B.append('<details><summary>파일과 자료</summary><ul><li>적용 안내(AI용, 디자인 규칙 · 구성별 코드 · 뼈대): <a href="../kit/%s.md">kit/%s.md</a></li><li>스타일 CSS: <a href="../kit/v1/%s.css">kit/v1/%s.css</a> · 넘김 엔진: <a href="../kit/v1/deck.js">kit/v1/deck.js</a></li>'
             '<li>더 많은 구성 예시: <a href="../kit/%s-plan.html">계획안 발표 12장</a>(체계 · 일정 · 표 · 구성비) · <a href="../kit/%s.html">성과 공유회 13장</a>(막대 · 전후 · 사진)</li>'
             '<li>글꼴: SIL OFL 1.1(<a href="../fonts/LICENSES.md">고지</a>)%s</li></ul></details>' % (f, f, f, f, f, f, ' · 그림: 이 갤러리의 기존 장표에서 떠낸 것(<code>kit/img/</code>)' if f in 'EGH' else ''))
    if fam_cov: B.append('<h2>본문 계열이 같은 완성 덱 <small>%d벌 — 표지마다 색 · 글꼴과 구성 조합이 다릅니다</small></h2><div class="minis">%s</div>' % (len(fam_cov), ''.join(cover_card(r, '../') for r in fam_cov)))
    sizes['styles/' + f] = page('styles/%s.html' % f, '%s — 발표 디자인 라이브러리' % s['name'], s['use'], 'present.html', '\n'.join(B), up='../')

# ── body.html: 구역은 '무엇을 전하나'(역할) 하나로만 나눈다(data/body_roles.json). 쓰는 방식 · 움직임 · 계열은 카드 표시와 거르기(2026-12-24 재정비) ──
BR = J('data', 'body_roles.json'); BROLES = BR['roles']
INFO2 = {i: r['id'] for r in BROLES for i in r['info']}; PAT2 = {p: r['id'] for r in BROLES for p in r['patterns']}
used = {s['pattern'] for s in slides if s['id'] == 'var'}
rest = [(p, next((x for x in slides if x['pattern'] == p['id'] and x['id'] != 'set'), None)) for p in kit.PATTERNS if p['id'] not in used]   # 구성 셋에 없는 기본 구성
rest = [(p, x) for p, x in rest if x]
bodies = RS.by('본문') + LT   # 완성 장표 전부(선과 글자는 표지와 한 쌍인 본문)
brole = lambda r: BR['override'].get(str(r['no'])) or INFO2.get(r.get('info_type'))
_bp = ['#%d: 역할을 알 수 없음(info_type %s) — data/body_roles.json override 에 적을 것' % (r['no'], r.get('info_type')) for r in bodies if not brole(r)] + ['구성 %s: 역할 없음' % p['id'] for p, x in rest if p['id'] not in PAT2]
if _bp: sys.exit('data/body_roles.json 확인:\n' + '\n'.join(_bp))
MOVE = {'모션': '저절로 움직임', '인터랙션': '눌러서 조작'}
# 분류 장표 둘은 설명을 따로 적어 둔 것이 있다(사용자가 살려 두기로 한 움직이는 분류 장표, 2026-11-28)
SAY = {6: '과제 카드 12장을 누를 때마다 세 더미(갈래)로 나눠 놓는다. 분류 기준을 하나씩 밝히며 말할 때',
       43: '흩어진 과제가 칸막이 상자 네 칸에 담긴다. 칸 넓이 = 과제 수라 어느 갈래가 큰지 한눈에 보인다'}
def fit_of(r):
    """어디에 어울리나 — 카드 표시"""
    if r in LT: return '선과 글자 · %s' % r['subtone']
    if r in RS.shared: return '여러 컨셉에 맞음' + (' · 덱 대표' if r['no'] in RS.REPS else '')
    fs = [kit.NAMES[f] for f in RS.FAMS if r.get('deck_ok') is not False and RS.fits(r, f)]
    return ' · '.join(fs) + ' 전용' if fs else '덱에 섞기 어려움(단독으로)'
def done_card(r):
    lt = r in LT; f = r['file'] + ver(r) + (('&' if ver(r) else '?') + 'v=body' if lt else ''); mv = MOVE.get(r.get('motion'), '정지')
    say = SAY.get(r['no']) or (re.sub(r'^.*?—\s*', '', r['topic'])[:70] if lt else RS.one(r))
    return ('<article class="mc bd1" data-way="완성 장표" data-move="%s"><a href="%s" target="_blank" rel="noopener"><img src="%s%s" alt="%s" loading="lazy" width="640" height="360"></a><b>%s <small>#%d</small></b>'
            '<p class="tg">%s</p><p>%s</p><p class="lk"><a href="%s" target="_blank" rel="noopener">원본</a> · <a href="%s%s" target="_blank" rel="noopener">가벼운 코드</a>%s</p></article>') % (
        E(mv), E(f), E(r['body_thumb'] if lt else r['thumb']), ver(r), E(name(r)), E(name(r)), r['no'], E(fit_of(r) + ('' if mv == '정지' else ' · ' + mv)), E(say),
        E(f), E(RS.light(r)), '?v=body' if lt else '', ' · <a href="%s%s" target="_blank" rel="noopener">짝 표지</a>' % (E(r['file']), ver(r)) if lt else '')
def rest_card(p, x):
    return '<a class="vc" href="kit/B%s.html#%d" target="_blank" rel="noopener" data-n="%d" data-deck="%s"><img src="%s" alt="%s" loading="lazy" width="640" height="360"><b>%s</b><p>이럴 때 · %s</p><p>분량 · %s</p></a>' % (
        x['deck'], x['n'], x['n'], x['deck'], th('B', x['deck'], x['n']), E(p['name']), E(p['name']), E(p['when']), E(p['cond']))
def body_sec(b):
    rs = sorted([r for r in bodies if brole(r) == b['id']], key=lambda r: (r['no'] not in RS.REPS, r not in RS.shared, -r['no']))
    ps = [(p, x) for p, x in rest if PAT2[p['id']] == b['id']]
    va = (var_cards(b['var'], 'B')[len('<div class="var3">'):-len('</div>')] if b['var'] else '') + ''.join(rest_card(p, x) for p, x in ps)
    nv = (len(VAR['roles'][b['var']]) if b['var'] else 0) + len(ps)
    note = RN[b['var']]['instead'] if b['var'] else '—'
    return nv, len(rs), ('<section class="brs" id="r-%s"><h2>%s <small>%s</small></h2>' % (b['id'], E(b['name']), E(b['ask'] + '?'))
        + ('<div class="way" data-way="스타일 입히기"><h3>스타일 입히기 <small>%d개 — 위에서 고른 스타일로 바뀝니다</small></h3><div class="var3">%s</div></div>' % (nv, va) if nv else '')
        + ('<div class="way" data-way="완성 장표"><h3>완성 장표 <small><span class="n">%d</span>개 — 디자인 그대로 가져다 씁니다</small></h3><div class="minis">%s</div></div>' % (len(rs), ''.join(map(done_card, rs))) if rs else '')
        + ('<p class="note">이럴 땐 · %s</p>' % E(note) if note != '—' else '') + '</section>')
BS = [(b,) + body_sec(b) for b in BROLES]
NV, ND = sum(x[1] for x in BS), sum(x[2] for x in BS)
if ND != len(bodies): sys.exit('본문 장표 수가 맞지 않음: %d / %d' % (ND, len(bodies)))
bch = lambda lab, key, vals: '<div class="chips" role="group" aria-label="%s"><span>%s</span><button type="button" data-ax="%s" data-v="" aria-pressed="true">전체</button>%s</div>' % (
    lab, lab, key, ''.join('<button type="button" data-ax="%s" data-v="%s" aria-pressed="false">%s <i>%d</i></button>' % (key, v, v, n) for v, n in vals))
mvn = lambda v: sum(1 for r in bodies if MOVE.get(r.get('motion'), '정지') == v)
B = ['<p class="crumb"><a href="present.html">← 발표자료 고르기</a></p><h1>본문 지정하기</h1><p class="lead">이 장이 <b>무엇을 전하는지</b>부터 고르세요. 그 아래에 맞는 구성과 완성 장표를 함께 모았습니다.</p>'
     '<nav class="short brn" aria-label="무엇을 전하나요" style="margin-top:20px">%s</nav>' % ''.join('<a href="#r-%s"><b>%s</b> <small>%s?</small></a>' % (b['id'], E(b['name']), E(b['ask'])) for b, *_ in BS),
     '<div class="axf" id="bxf">' + bch('쓰는 방식', 'way', [('스타일 입히기', NV), ('완성 장표', ND)]) + bch('움직임', 'move', [(v, mvn(v)) for v in ('정지', '저절로 움직임', '눌러서 조작')])
     + '<p class="note">움직임은 완성 장표에만 적용됩니다. AI에게는 완성 장표의 <b>가벼운 코드</b> 주소를 주고 "이 장표처럼"이라고 요청하세요.</p></div>',
     '<div class="sw"><span>입혀 볼 스타일</span><div class="chips" id="sw" role="group" aria-label="입혀 볼 스타일">%s</div></div>' % ''.join(
         '<button type="button" data-f="%s" aria-pressed="%s">%s</button>' % (s['id'], 'true' if s['id'] == 'B' else 'false', E(s['name'])) for s in STYLES)]
B += [x[3] for x in BS]
B.append('<p class="note">아이콘 85개와 표지 · 목차 · 간지까지 본문 계열별로 모은 목록은 <a href="refs.html">참고 장표 모음</a>에 있습니다.</p>')
BODY_JS = r"""
// 입혀 볼 스타일을 바꾸면 그림과 주소만 바뀐다(구성은 그대로). 고른 스타일은 주소에 남는다(?style=D)
const sw = document.getElementById('sw');
function skin(f){ if (!/^[A-M]$/.test(f)) f = 'B';
  document.querySelectorAll('[data-n]').forEach(a => { const d = a.dataset.deck === undefined ? '-var' : a.dataset.deck, n = a.dataset.n;
    a.href = 'kit/' + f + d + '.html#' + n; a.querySelector('img').src = 'kit/thumbs/' + f + d + '-' + n + '.jpg'; });
  sw.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.f === f));
  history.replaceState(null, '', (f === 'B' ? location.pathname : '?style=' + f) + location.hash); }
sw.addEventListener('click', e => { const b = e.target.closest('button'); if (b) skin(b.dataset.f); });
// 쓰는 방식 · 움직임으로 거르기. 움직임을 고르면 완성 장표만 남는다
const bxf = document.getElementById('bxf');
function bset(ax, v){ bxf.querySelectorAll('button[data-ax="' + ax + '"]').forEach(x => x.setAttribute('aria-pressed', x.dataset.v === v)); }
function bdraw(){ const g = ax => bxf.querySelector('button[data-ax="' + ax + '"][aria-pressed="true"]').dataset.v, way = g('way'), move = g('move');
  document.querySelectorAll('.bd1').forEach(c => { c.hidden = !!move && c.dataset.move !== move; });
  document.querySelectorAll('.brs').forEach(s => { let any = false;
    s.querySelectorAll('.way').forEach(w => { const done = w.dataset.way === '완성 장표', k = done ? w.querySelectorAll('.bd1:not([hidden])').length : 1;
      if (done) w.querySelector('.n').textContent = k;
      w.hidden = (!!way && w.dataset.way !== way) || (!done && !!move) || !k; if (!w.hidden) any = true; });
    s.hidden = !any; const a = document.querySelector('.brn a[href="#' + s.id + '"]'); if (a) a.hidden = !any; }); }
bxf.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; bset(b.dataset.ax, b.dataset.v);
  if (b.dataset.ax === 'move' && b.dataset.v) bset('way', '완성 장표'); if (b.dataset.ax === 'way' && b.dataset.v === '스타일 입히기') bset('move', ''); bdraw(); });
// 옛 구역 주소
const o = {'#r-more': '스타일 입히기', '#r-own': '완성 장표', '#r-shared': '완성 장표', '#r-lt': '완성 장표'}[location.hash];
if (o) { bset('way', o); bdraw(); } else if (location.hash === '#r-move') document.getElementById('r-groups').scrollIntoView();
const f0 = new URLSearchParams(location.search).get('style'); if (f0) skin(f0);
"""
sizes['body'] = page('body.html', '본문 지정하기 — 발표 디자인 라이브러리', '무엇을 전하나(역할 %d가지)로 고르는 본문: 스타일을 입히는 구성 %d개와 완성 장표 %d개.' % (len(BROLES), NV, ND), 'present.html', '\n'.join(B), BODY_JS)

# ── print.html ──
def ref_card(r):
    return '<article class="mc"><a href="%s%s" target="_blank" rel="noopener"><img src="%s%s" alt="%s" loading="lazy" width="640" height="360"></a><b>%s <small>#%d</small></b><p>%s</p></article>' % (
        E(r['file']), ver(r), E(r['thumb']), ver(r), E(name(r)), E(name(r)), r['no'], E((r.get('takeaway') or r.get('topic') or '')[:70]))
pr = [r for r in vis if r['role'] == '인쇄·홍보물']; fr = [r for r in vis if r['role'] == '발표 틀' and r.get('show_in') != 'concept']
B = ['<h1>인쇄 · 홍보물 고르기</h1><p class="lead">화면 발표가 아닌 종이 · 게시용 디자인과, 넘기는 방식이 다른 특수 발표 틀입니다.</p>',
     '<h2>인쇄 · 홍보물 <small>%d개 — 포스터 · 리플렛 · 소식지</small></h2><div class="minis">%s</div>' % (len(pr), ''.join(ref_card(r) for r in pr)),
     '<h2>특수 발표 틀 <small>%d개 — 허브 · 스크롤 · 탐험처럼 자체 진행 방식을 가진 것</small></h2><div class="minis">%s</div>' % (len(fr), ''.join(ref_card(r) for r in fr))]
sizes['print'] = page('print.html', '인쇄 · 홍보물 고르기 — 발표 디자인 라이브러리', '포스터 · 리플렛 · 소식지와 특수 발표 틀.', 'print.html', '\n'.join(B))

# ── wow.html: 와우 포인트 적용하기(기법 하나 = 덱 하나, scripts/wow.py) ──
WOW = J('data', 'wow.json')
JOSA = lambda w: '은' if 0xAC00 <= ord(w[-1]) <= 0xD7A3 and (ord(w[-1]) - 0xAC00) % 28 else '는'   # 받침 있으면 '은'
B = ['<p class="crumb"><a href="present.html">← 발표자료 고르기</a></p><h1>와우 포인트 적용하기</h1><p class="lead">청중이 "와" 하는 순간을 만드는 기법 %d가지. 기법마다 덱 하나(표지 · 크게 보기 · 쓰는 법)라서, 누르면 실제로 움직이는 모습부터 봅니다.</p>' % len(WOW)]
for g in dict.fromkeys(w['g'] for w in WOW):
    ws = [w for w in WOW if w['g'] == g]
    B.append('<h2>%s <small>%d가지</small></h2><div class="wowg">%s</div>' % (E(ws[0]['gname']), len(ws), ''.join(
        '<a href="wow/%s.html" target="_blank" rel="noopener"><img src="wow/thumbs/%s-2.jpg" alt="%s" loading="lazy" width="640" height="360"><b>%s<small>%s</small></b><p>%s</p><p class="w">%s</p></a>' % (
            w['no'], w['no'], E(w['name']), E(w['name']), E(w['small']), E(w['why']), ('이럴 때 · ' + E(' · '.join(w['when']))) if w['when'] else '') for w in ws)))
    for w in ws:
        if w.get('apply'): B.append('<p class="note"><b>%s</b>%s 완성한 HTML 덱 맨 끝(&lt;/body&gt; 앞)에 한 줄로 넣습니다 — 덱의 뒷장을 그대로 떠서 씁니다. <code>%s</code> · <a href="wow/parade.html" target="_blank" rel="noopener">갤러리 덱에 넣어 보기</a></p>' % (E(w['name']), JOSA(w['name']), E(w['apply'])))
B.append('<p class="note">%d가지를 한 덱에 모아 보려면 <a href="wow/wow.html" target="_blank" rel="noopener">한눈에 보기(13장)</a>.</p>' % len(WOW))
sizes['wow'] = page('wow.html', '와우 포인트 적용하기 — 발표 디자인 라이브러리', '발표 연출 기법 %d가지, 기법 하나마다 덱 하나.' % len(WOW), 'present.html', '\n'.join(B))

# ── type.html: 제목 글자 고르기(표지 제목 글자 스타일, 견본은 그 자리에서 그린다) ──
TY = J('data', 'type.json'); TYS = TY['styles']
TYHEAD = '\n<link rel="stylesheet" href="%stype/type.css">'
TYJS = '<script src="%stype/type.js" defer></script>'
TYREQ = lambda t: '표지 제목 글자를 \'%s(%s)\' 스타일로 만들어 주세요. 알아보는 법: %s. 만드는 법: %s. 견본: %stype.html#%s' % (t['name'], t['en'], t['how'], t['make'], BASE, t['id'])
B = ['<p class="crumb"><a href="present.html">← 발표자료 고르기</a></p><h1>제목 글자 고르기</h1><p class="lead">표지 제목 글자를 어떤 느낌으로 처리할지 <b>스타일 이름</b>으로 고릅니다. %d가지 모두 이 화면에서 실제로 그린 견본이고, 카드마다 알아보는 법 · 만드는 법 · 어울리는 자리를 적었습니다. 그대로 베끼지 말고 기법과 분위기를 빌려 쓰세요.</p>' % len(TYS),
     '<div class="tstry"><label for="tstx">견본 글자 바꿔 보기</label><input id="tstx" value="가나다" maxlength="8" autocomplete="off"><button class="btn small" id="tsrs" type="button">가나다로</button><small>바꾸면 \'아무 제목\' 견본이 따라 바뀝니다. \'가나다 전용\' 둘은 한글 무료 글꼴이 없어 자모를 직접 그린 것이라, 다른 글자를 쓰려면 그 자모를 더 그려야 합니다.</small></div>',
     '<p class="tskey"><span><span class="tstag">아무 제목</span> 글꼴 + CSS — 제목을 바꿔도 그대로</span><span><span class="tstag h">가나다 전용</span> 자모를 직접 그린 SVG</span></p>']
for g in TY['groups']:
    ts = [t for t in TYS if t['g'] == g['g']]
    B.append('<h2>%d부 <small>%s · %d가지</small></h2><div class="tsg">%s</div>' % (g['g'], E(g['name']), len(ts), ''.join(
        '<article id="%s"><div class="tsv %s" data-ts="%s" role="img" aria-label="%s 견본"></div><h3>%s<small>%s</small></h3><p>%s</p><p class="mk"><b>만드는 법</b>%s</p><p class="wh"><b>어울리는 자리</b>%s</p><div class="ft"><span>%s · <span class="tstag%s">%s</span></span><button type="button" data-tscopy="%s">AI 요청문 복사</button></div></article>' % (
            t['id'], t['id'], t['id'], E(t['name']), E(t['name']), E(t['en']), E(t['how']), E(t['make']), E(t['when']), E(t['font']),
            ' h' if t['hand'] else '', '가나다 전용' if t['hand'] else '아무 제목', E(TYREQ(t))) for t in ts)))
B.append('<p class="note">스타일 목록은 인스타그램 uxwoodytips \'글자 스타일 9가지\' 1~3부를 참고했고, 견본은 원본 이미지 없이 한글 글꼴과 CSS · SVG로 새로 만들었습니다.</p>' + TYJS % '')
sizes['type'] = page('type.html', '제목 글자 고르기 — 발표 디자인 라이브러리', '표지 제목 글자 스타일 %d가지를 스타일 이름으로 고른다. 견본은 화면에서 실제로 그린다.' % len(TYS), 'present.html', '\n'.join(B), head=TYHEAD % '')

# ── present.html: 발표자료 고르기 ──
IMGS = lambda xs: ''.join('<img src="%s" alt="" loading="lazy">' % x for x in xs)
B = ['<h1>발표자료 고르기</h1><p class="lead">네 가지를 차례로 고릅니다. 순서대로 하지 않아도 되고, 필요한 것만 골라도 됩니다.</p>',
     '<nav class="path" aria-label="발표자료 고르기">'
     + '<a href="concept.html"><div class="vis">%s</div><div class="tx"><b>컨셉 정하기</b><span>분위기와 표현 방식으로 %d개 가운데 겉모습을 고릅니다</span></div></a>' % (
         IMGS([th('A', '-set', 1), 'covers/thumbs/74-1.jpg', 'covers/thumbs/4-1.jpg', 'covers/thumbs/31-1.jpg']), len(CC))
     + '<a href="type.html"><div class="vis">%s</div><div class="tx"><b>제목 글자 고르기</b><span>표지 제목 글자를 네온 · 글리치 · 블랙레터처럼 스타일 이름 %d가지로 고릅니다</span></div></a>' % (
         ''.join('<div class="tsv %s" data-ts="%s" data-text="가나다" aria-hidden="true"></div>' % (i, i) for i in ['neon', 'inflate', 'black', 'neo']), len(TYS))
     + '<a href="body.html"><div class="vis">%s</div><div class="tx"><b>본문 지정하기</b><span>목차 · 개념 · 비교 · 절차처럼 전하려는 내용마다 배치를 고릅니다</span></div></a>' % (
         IMGS([th('B', '-var', VARN[k]) for k in [('flow', 'c'), ('compare', 'c'), ('steps', 'b'), ('numbers', 'b')]]))
     + '<a href="wow.html"><div class="vis">%s</div><div class="tx"><b>와우 포인트 적용하기</b><span>청중이 "와" 하는 연출 %d가지. 기법 하나마다 덱 하나</span></div></a>' % (
         IMGS(['wow/thumbs/%s-2.jpg' % n for n in ['01', '37', '20', '21']]), len(WOW))
     + '</nav>']
sizes['present'] = page('present.html', '발표자료 고르기 — 발표 디자인 라이브러리', '컨셉 정하기 · 제목 글자 고르기 · 본문 지정하기 · 와우 포인트 적용하기.', 'present.html', '\n'.join(B) + TYJS % '', head=TYHEAD % '')

# ── icons.html: 아이콘 고르기 ──
ICONS = J('icons', 'icons.json')
SVG = lambda i: '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">%s</svg>' % i['svg']
CI = J('icons', 'ci.json'); CIK = list(dict.fromkeys(c['kind'] for c in CI))
B = ['<h1>아이콘 고르기</h1><p class="lead">교육청 비전 · 슬로건 · 기관 로고(배경 투명 PNG)와, 교육행정 발표에 자주 쓰는 아이콘 %d개입니다.</p>' % len(ICONS),
     '<h2 id="ci">비전 · 슬로건 · 기관 로고 <small>%d개 — 누르면 이미지가 복사됩니다. 한글 · PPT · AI 대화창에 바로 붙여 넣으세요</small></h2>' % len(CI),
     '<div class="citabs" role="group" aria-label="종류">%s</div>' % ''.join('<button type="button" data-k="%s" aria-pressed="%s">%s</button>' % (k, 'true' if i == 0 else 'false', {'CI': '기관 로고'}.get(k, k)) for i, k in enumerate(CIK)),
     '<div class="cig" id="cig">%s</div>' % ''.join(
         '<div data-k="%s"%s><button type="button" class="cp" data-png="icons/%s" title="누르면 이미지 복사"><div class="pv%s"><img src="icons/%s" alt="%s" loading="lazy"></div><b>%s</b><span>투명 PNG · %d × %d%s</span></button>'
         '<div class="acts2"><button type="button" data-url="%sicons/%s" data-alt="%s">AI용 주소 복사</button><a href="icons/%s" download="%s.png">PNG 받기</a></div></div>' % (
         c['kind'], '' if c['kind'] == CIK[0] else ' hidden', c['file'], ' dk' if c['white'] else '', c['file'], E(c['name']), E(c['name']), c['w'], c['h'], ' · 어두운 바탕용' if c['white'] else '',
         BASE, c['file'], E('전북특별자치도교육청 ' + c['name']), c['file'], E(c['name'])) for c in CI),
     '<p class="note"><b>쓰는 법</b> · 카드를 누르면 이미지가 복사됩니다(붙여 넣기 Ctrl+V). <b>AI용 주소 복사</b>는 AI가 만드는 발표 HTML에 넣을 &lt;img&gt; 코드를 복사합니다. 복사가 막힌 브라우저에서는 PNG를 내려받습니다.</p>',
     '<p class="note">화면 캡처에서 오려 낸 것이라 해상도가 낮습니다(가로 300~420px). 크게 인쇄할 때는 교육청 CI 원본 파일을 쓰세요. 비율을 바꾸거나 색을 고치지 말고, 기관의 CI 사용 규정을 따르세요.</p>',
     '<h2>아이콘 <small>%d개 — 누르면 SVG 코드가 복사됩니다. 선 색은 글자색을 따릅니다</small></h2>' % len(ICONS)]
for g in dict.fromkeys(i['group'] for i in ICONS):
    B.append('<h3>%s</h3><div class="ico">%s</div>' % (E(g), ''.join('<button type="button" data-svg="%s" title="%s">%s%s</button>' % (
        E(SVG(i)), E(' · '.join(i['keys'])), SVG(i), E(i['ko'])) for i in ICONS if i['group'] == g)))
B.append('<p class="note">아이콘: Tabler Icons(MIT, <a href="icons/LICENSE-tabler.txt">라이선스</a>). 교육행정 이름과 묶음은 이 갤러리에서 붙였습니다. AI용 전체 목록: <a href="catalog/icons.md">catalog/icons.md</a></p>')
ICON_JS = r"""
document.querySelector('.citabs').addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return;
  document.querySelectorAll('.citabs button').forEach(x => x.setAttribute('aria-pressed', x === b));
  document.querySelectorAll('#cig > div').forEach(a => a.hidden = a.dataset.k !== b.dataset.k); });
const toast = Object.assign(document.createElement('div'), { className: 'toast', hidden: true }); document.body.appendChild(toast);
const say = (t, el) => { toast.textContent = t; toast.hidden = false; el && el.classList.add('ok'); clearTimeout(say.t); say.t = setTimeout(() => { toast.hidden = true; el && el.classList.remove('ok'); }, 1800); };
document.addEventListener('click', async e => {
  const c = e.target.closest('[data-png]');
  if (c) { const name = c.querySelector('img').alt;
    try { await navigator.clipboard.write([new ClipboardItem({ 'image/png': fetch(c.dataset.png).then(r => r.blob()) })]); say(name + ' 이미지를 복사했습니다 — 붙여 넣으세요', c); }
    catch (err) { const a = Object.assign(document.createElement('a'), { href: c.dataset.png, download: name + '.png' }); a.click(); say('복사가 막혀 PNG로 내려받았습니다', c); }
    return; }
  const u = e.target.closest('[data-url]');
  if (u) { const tag = '<img src="' + u.dataset.url + '" alt="' + u.dataset.alt + '" style="height:56px;width:auto">';
    try { await navigator.clipboard.writeText(tag); say('AI용 이미지 코드를 복사했습니다', u); } catch (err) { prompt('아래 코드를 복사하세요', tag); }
    return; }
});
document.addEventListener('click', async e => { const b = e.target.closest('[data-svg]'); if (!b) return;
  try { await navigator.clipboard.writeText(b.dataset.svg); say(b.textContent.trim() + ' 아이콘 SVG를 복사했습니다', b); } catch (err) {} });
"""
sizes['icons'] = page('icons.html', '아이콘 고르기 — 발표 디자인 라이브러리', '교육행정 발표용 아이콘, 누르면 SVG 복사.', 'icons.html', '\n'.join(B), ICON_JS)

# ── ai.html: AI에게 맡기기 ──
n_ok = sum(1 for s in STYLES if s.get('verified'))
B = ['<h1>AI에게 맡기기</h1><p class="lead">고르는 것부터 AI에게 맡깁니다. 요청문을 복사해 발표할 문서와 함께 Claude나 ChatGPT에 붙여 넣으면, 이 갤러리를 읽고 어울리는 디자인을 골라 발표 HTML을 만듭니다.</p>',
     '<ol class="aisteps"><li><b>문서 준비</b>계획안 · 강의안 등 발표할 내용</li><li><b>요청문 복사</b>아래 단추 한 번</li><li><b>붙여 넣기</b>AI 대화창에 문서와 함께</li><li><b>구성안 확인</b>장마다 무엇을 넣을지 먼저 받는다</li><li><b>파일 열기</b>받은 .html을 열고 숫자를 원문과 대조</li></ol>',
     '<h2>요청문</h2><div class="acts"><button type="button" class="btn fill" data-copy="reqPick">요청문 복사</button></div><pre class="req" id="reqPick">%s</pre>' % E(REQ_PICK),
     '<h2>디자인을 이미 골랐다면</h2><p class="note"><a href="concept.html">컨셉 정하기</a>에서 덱을 고른 뒤, 그 덱 화면의 <b>이 스타일 적용 요청문 복사</b>를 쓰세요. 고른 디자인을 그대로 적용하게 합니다.</p>',
     '<h2>알아 둘 점</h2><ul><li>AI가 만든 발표는 열 때 인터넷이 필요합니다(글꼴 · 스타일을 이 사이트에서 불러옵니다). 내려받은 예시 발표는 인터넷 없이 열립니다.</li><li>개인정보(학생 이름 · 사진)는 AI에게 넣지 마세요.</li><li>AI가 주소를 열지 못하면, 스타일 화면의 "파일과 자료"에서 적용 안내(.md)를 내려받아 첨부하세요.</li><li>지금 있는 것: 검증된 스타일 세트 %d개 · 확장 중 %d개 · 완성 덱 %d벌 · 와우 포인트 %d가지.</li></ul>' % (n_ok, len(STYLES) - n_ok, len(CDECK), len(WOW)),
     '<details><summary>제작 정보(개발 · 관리용)</summary><ul><li>AI가 읽는 목록: <a href="catalog.md">catalog.md</a></li><li>작업 기록과 다음 할 일: <a href="docs/worklog.md">docs/worklog.md</a></li><li>분류 기준: <a href="docs/patterns.md">docs/patterns.md</a> · 제작 기준: <a href="docs/criteria.md">docs/criteria.md</a></li><li>참고 장표 모음(기존 장표 전체): <a href="refs.html">refs.html</a> · 스타일 묶음 파일: <a href="kit/index.html">kit/</a></li><li>저장소 구조와 빌드: <a href="https://github.com/szxv7704-dot/design-reference-gallery#readme">README</a></li></ul></details>']
sizes['ai'] = page('ai.html', 'AI에게 맡기기 — 발표 디자인 라이브러리', '요청문을 복사해 문서와 함께 AI에 붙여 넣으면 디자인을 골라 발표 HTML을 만든다.', 'ai.html', '\n'.join(B))

# ── index.html: 카드 넷 ──
B = ['<section class="hero"><div><h1>무엇을 만들까요?</h1><p class="lead">고르면, AI가 내 문서(계획안 · 강의안)에 적용합니다.</p></div></section>',
     '<nav class="main4" aria-label="무엇을 할까요">'
     + '<a href="present.html"><div class="vis">%s</div><div class="tx"><i>1</i><b>발표자료 고르기</b><span>컨셉 정하기 · 제목 글자 고르기 · 본문 지정하기 · 와우 포인트 적용하기</span></div></a>' % IMGS([th('D', '-set', 1), 'covers/thumbs/4-1.jpg', 'covers/thumbs/7-3.jpg', 'wow/thumbs/21-2.jpg'])
     + '<a href="print.html"><div class="vis">%s</div><div class="tx"><i>2</i><b>인쇄 · 홍보물 고르기</b><span>포스터 · 리플렛 · 소식지 · 특수 발표 틀</span></div></a>' % IMGS([r['thumb'] + ver(r) for r in pr[:4]])
     + '<a href="icons.html"><div class="vis icons-vis">%s</div><div class="tx"><i>3</i><b>아이콘 고르기</b><span>교육청 비전 · 슬로건 · 로고와 아이콘 %d개</span></div></a>' % (''.join(SVG(i) for i in ICONS[:12]), len(ICONS))
     + '<a href="ai.html"><div class="vis ai-vis"><p>이 계획안으로 10분짜리 발표를 만들어 줘. 디자인은 갤러리에서 어울리는 걸 골라 줘.</p><p>요청문 복사</p></div><div class="tx"><i>4</i><b>AI에게 맡기기</b><span>고르는 것부터 맡기고 싶을 때</span></div></a>'
     + '</nav>']
sizes['index'] = page('index.html', '발표 디자인 라이브러리', '발표자료 · 인쇄 · 홍보물 · 아이콘을 고르고 AI에게 내 문서에 적용해 달라고 요청하는 갤러리.', '', '\n'.join(B))

# ── catalog.md: AI가 읽는 차례 ──
C = ['# 발표 디자인 라이브러리 — AI가 읽는 목록', '',
     '> 사용자가 발표 내용과 함께 이 주소를 주면, 아래 순서로 스타일을 고르고 적용합니다. 모든 예시의 기관명 · 수치 · 사례는 가상이니 새 발표에 가져오지 마세요.',
     '> `scripts/gallery.py`가 `data/styles.json` · `data/roles.json` · `data/patterns.json`에서 만든 파일입니다. 사이트 화면과 같은 데이터입니다.', '',
     '## 적용 순서', '',
     '1. 발표 내용과 각 장이 전하려는 것을 파악한다(누구에게, 몇 분, 장마다 한 가지).',
     '2. 전체 스타일 하나를 고른다. 기본은 아래 표의 **검증된 세트** 중에서.',
     '3. 장마다 알맞은 본문 구성을 고른다(아래 "구성" 표). 한 장에 구성 하나.',
     '4. 고른 스타일의 **적용 안내**(표의 주소)를 열어 디자인 규칙 · 구성별 코드 · HTML 뼈대를 확인한다.',
     '5. 유지할 요소를 지키면서 실제 내용을 넣는다. 내용이 넘치면 글자를 줄이지 말고 장을 나눈다. 사용자의 핵심 내용을 임의로 빼지 않는다.',
     '6. 꼭 기억시킬 한두 장(표지 · 결론)에는 "와우 포인트" 표에서 기법 하나를 골라 쓸 수 있다. 덱 전체에 한두 번만. 표지 제목 글자는 "제목 글자 스타일" 표에서 이름으로 고를 수 있다(사용자가 이름을 말하면 그 스타일).',
     '7. 전체가 한 디자인으로 보이는지, 글자가 잘리지 않는지, 장이 넘어가는지 확인한다.', '',
     '**자료를 실제로 열어 읽지 못했다면 읽고 적용한 것처럼 말하지 않는다.** 열 수 없는 주소가 있으면 사용자에게 그 파일을 첨부해 달라고 한다. 사용자가 주지 않은 숫자 · 사실을 지어내지 않는다.', '',
     '## 표지 분류 — 두 축', '', '표지와 스타일은 두 축으로 나눈다. **분위기**(어떤 자리 · 청중에게 어떤 인상을 주나)로 먼저 고르고, **표현 방식**(무엇으로 그렸나)으로 좁힌다. 주제(사업 분야)는 분류에 쓰지 않는다. 사용자가 "단정하게", "몰입감 있게"처럼 말하면 분위기 축을, "사진으로", "선과 글자만"처럼 말하면 표현 방식 축을 본다.', '',
     '| 분위기 | 이런 자리 | 세부 분위기 |', '|---|---|---|'] + ['| %s | %s | %s |' % (k, v['desc'], ' · '.join('%s(%s)' % (a, b) for a, b in v['subs'].items())) for k, v in axes.MOODS.items()] + ['',
     '| 표현 방식 | 뜻 |', '|---|---|'] + ['| %s | %s |' % kv for kv in axes.FORMS.items()] + ['',
     '두 축과 따로, 아래 묶음은 **갖춘 범위**(고르면 무엇이 함께 오나)로 나눴다. 디자인 종류가 아니다.', '', '| 갖춘 범위 | 함께 오는 것 |', '|---|---|'] + ['| %s | %s |' % kv for kv in axes.SCOPES.items()] + ['',
     '## 스타일 세트', '', '| ID | 이름 | 분위기 › 세부 | 표현 방식 | 알맞은 전달 목적 | 상태 | 적용 안내 | 10장 예시 | 화면 |', '|---|---|---|---|---|---|---|---|---|']
for s in STYLES:
    C.append('| %s | %s | %s › %s | %s | %s | %s | %skit/%s.md | %skit/%s-set.html | %sstyles/%s.html |' % (s['id'], s['name'], axes.of_style(s['id'])['mood'], axes.of_style(s['id'])['sub'], axes.of_style(s['id'])['form'], s['use'], status(s), BASE, s['id'], BASE, s['id'], BASE, s['id']))
C += ['', '상태: **검증된 세트** = ' + STATUS_NOTE['검증된 세트'] + ' / **확장 중** = ' + STATUS_NOTE['확장 중'] + '.', '']
for s in STYLES:
    C += ['### %s %s' % (s['id'], s['name']), '- 유지할 것: ' + ' / '.join(s['keep']), '- 바꿔도 되는 것: ' + ' / '.join(s['change']), '- 피할 것: ' + ' / '.join(s['avoid']), '']
C += ['## 완성 덱 (%d벌)' % len(CDECK), '',
      '표지 하나마다 10장: 원본 표지 + 본문 여덟 역할 + 마무리. 표지의 색 · 글꼴을 입혔고 배치는 "바탕" 스타일에서 빌렸다. 표지마다 구성 조합이 다르다.',
      '적용하려면: 바탕 스타일의 적용 안내(`kit/{바탕}.md`)를 따르되 **`<link>` 주소만 아래 CSS로 바꾸고**, 상징 부품(표지 · 목차 · 마무리에 넣는 그림)은 넣지 않는다. 표지 장은 사용자의 제목으로 새로 쓴다(원본 표지 장표는 그대로 가져오지 않는다).', '',
      '| 번호 | 이름 | 분위기 › 세부 | 표현 방식 | 바탕 | 10장 덱 | CSS | 상태 — 장치 또는 구성 조합 |', '|---|---|---|---|---|---|---|---|']
for no in sorted(CDECK):
    d = CDECK[no]; ax = axes.of(no) or {}; C.append('| #%d | %s | %s › %s | %s | %s | %scovers/%d.html | %scovers/%d.css | %s |' % (no, d['name'], ax.get('mood', ''), ax.get('sub', ''), ax.get('form', ''), d['base'], BASE, no, BASE, no,
        ('**표지의 장치를 본문까지** — ' + d['device'] + ' · 빌린 본문 ' + ' '.join('#%d' % x for x in d['refs'])) if d.get('bespoke') else '색 · 글꼴만 맞춤 — ' + ' / '.join(d['combo'])))
if DECKS: C += ['', '직접 만든 덱(바탕 스타일 없음, 페이지에서 코드 복사): ' + ' / '.join('#%d %s(%s) %s%s' % (r['no'], name(r), axes.label(axes.of(r['no'])), BASE, r['file']) for r in DECKS)]
C += ['']
if LT:
    C += ['## 표지+본문 (%d쌍, 선과 글자)' % len(LT), '',
          '그림 · 사진 없이 선과 글자만으로 정돈하고 시선을 모은 장표. 단정한 분위기의 세부 분위기(%s)마다 두 쌍. 색은 바탕 + 글자색 + 포인트 1색, 포인트는 한 장에 한 곳. 사용자가 세부 분위기로 말하면("정중하게", "신뢰감 있게", "약간 귀엽게", "재밌게") 여기서 고른다. 자세한 목록: %scatalog/linetype.md' % (' · '.join(LT_SUB), BASE), '',
          '| 번호 | 이름 | 세부 분위기 | 가져갈 장치 | 코드(표지 · 본문은 ?v=body) |', '|---|---|---|---|---|']
    C += ['| #%d | %s | 단정한 › %s | %s | %s%s |' % (r['no'], name(r), r['subtone'], r.get('takeaway', ''), BASE, RS.light(r)) for n in LT_SUB for r in LT if r['subtone'] == n] + ['']
if MC:
    C += ['## 표지 (%d개, 첫 장만)' % len(MC), '',
          '주제가 아니라 분위기로 고르는 발표 첫 장. 어떤 업무 주제에도 쓰고, 뒤 본문은 공용 본문에 이 표지의 색 · 글꼴을 입힌다(%sdeck.html?cover=번호). 사용자가 분위기로 말하면("공식적으로", "잡지처럼", "다정하게", "힘차게", "영화처럼", "기대감 있게", "참여형으로", "체계적으로") 여기서 고른다. 자세한 목록: %scatalog/moodcover.md' % (BASE, BASE), '',
          '| 번호 | 이름 | 분위기 | 가져갈 장치 | 코드 |', '|---|---|---|---|---|']
    C += ['| #%d | %s | %s › %s | %s | %s%s |' % (r['no'], name(r), r['mood'], r['subtone'], r.get('takeaway', ''), BASE, RS.light(r)) for k in MC_MOOD for r in MC if r['mood'] == k] + ['']
C += ['## 와우 포인트 (%d가지, 기법 하나 = 덱 하나)' % len(WOW), '', '발표 연출 기법. 덱마다 3장(표지 · 크게 보기 · 쓰는 법). 한 발표에 한두 번만 쓴다.', '',
      '| 번호 | 기법 | 묶음 | 한 줄 | 이럴 때 | 쓰는 곳 | 덱 |', '|---|---|---|---|---|---|---|']
for w in WOW: C.append('| %s | %s | %s | %s | %s | %s | %swow/%s.html |' % (w['no'], w['name'], w['gname'], w['why'], ' / '.join(w['when']) or '—', w['use'].get('쓰는 곳', ''), BASE, w['no']))
C += [''] + ['- **%s %s%s 덱을 다 만든 뒤 한 줄로 넣는다**: HTML 덱 맨 끝(`</body>` 앞)에 `%s`. 덱 안의 장을 그대로 떠서 쓰므로 덱을 고쳐도 다시 할 일이 없다. 설정은 script 태그에 `data-dir="up"`(올라오기) · `data-count`(줄에 세울 장 수, 기본 8) · `data-title`(솟아오를 표지 제목 선택자, 기본 h1). 덱 엔진은 건드리지 않고 끝에서 → 키를 보낸다(`window.DECK` 이 있으면 `DECK.next()`). 보기: %swow/parade.html' % (w['no'], w['name'], JOSA(w['name']), w['apply'], BASE) for w in WOW if w.get('apply')] + ['']
C += ['## 제목 글자 스타일 (%d가지)' % len(TYS), '', '표지 제목 글자 처리. 사용자가 "네온 사인으로", "블랙레터 느낌" 처럼 이름으로 말하면 이 표의 만드는 법을 따른다. 견본(사람용): %stype.html · 견본 코드: %stype/type.css · %stype/type.js' % (BASE, BASE, BASE),
      '글꼴은 저장소 `fonts/`의 OFL 글꼴. 아르데코 · 블랙레터는 맞는 한글 글꼴이 없어 자모를 SVG로 그린 것이라 견본은 "가나다"뿐이다 — 다른 제목에 쓰려면 같은 방법(굵은 면 + 가는 선 / 45° 펜촉 평행사변형)으로 그 글자의 자모를 새로 그린다.', '',
      '| 스타일 | 영문 | 알아보는 법 | 만드는 법 | 어울리는 자리 | 글꼴 | 견본 |', '|---|---|---|---|---|---|---|']
for t in TYS: C.append('| %s | %s | %s | %s | %s | %s | %stype.html#%s |' % (t['name'], t['en'], t['how'], t['make'], t['when'], t['font'] + (' (가나다 전용)' if t['hand'] else ''), BASE, t['id']))
C += ['']
C += ['## 구성 (역할마다 배치가 다른 셋. 모든 스타일에서 같은 이름으로 쓴다)', '', '| 역할 | 구성 | 모습 | 이럴 때 | 알맞은 분량 | 부품 | 보기(B 스타일) |', '|---|---|---|---|---|---|---|']
for r in VAR['order'] + VAR['extra']:
    for i, v in enumerate(VAR['roles'][r]): C.append('| %s | %s | %s | %s | %s | `%s` | %skit/B-var.html#%d |' % (RN[r]['name'] if i == 0 else '', v['name'], v['look'], v['when'], v['cond'], v['part'], BASE, VARN[(r, v['v'])]))
C += ['', '그 밖의 구성(갈래 · 체계 · 추이 · 구성비 · 표 · 일정 · 사진 · 간지)과 모든 구성의 코드는 각 스타일의 적용 안내(`kit/{ID}.md`)에 들어 있다.',
      '**장마다 내용에 맞는 구성을 고른다.** 같은 역할이 여러 번 나오면 구성을 바꿔 쓴다. 넘치면 글자를 줄이지 말고 장을 나눈다.', '',
      '### 완성 장표 — 무엇을 전하나(역할)로 고르기', '', '스타일을 입히지 않고 디자인 그대로 참고하는 본문 %d개. 코드 주소는 `%slight/번호.html`(#123~#130은 끝에 `?v=body`).' % (ND, BASE), '',
      '| 역할 | 묻는 것 | 완성 장표 |', '|---|---|---|'] + ['| %s | %s? | %s |' % (b['name'], b['ask'], ' · '.join('#%d %s' % (r['no'], name(r)) for r in sorted(bodies, key=lambda r: r['no']) if brole(r) == b['id']) or '—') for b in BROLES] + ['',
      '### 스타일별 10장 예시의 구성 조합', '', '스타일마다 예시의 짜임이 다르다. 참고일 뿐이고 그대로 따를 필요는 없다.', '',
      '| 스타일 | ' + ' | '.join(RN[r]['name'].split(' · ')[0] for r in VAR['order']) + ' |', '|---|' + '---|' * len(VAR['order'])]
for s in STYLES: C.append('| %s %s | %s |' % (s['id'], s['name'], ' | '.join(next(v['name'] for v in VAR['roles'][r] if v['v'] == kit.pick(s['id'], r)) for r in VAR['order'])))
C += ['',
      '## 그 밖', '',
      '- 표지 레퍼런스 설명(분위기 · 가져갈 장치): %scatalog/refs.md' % BASE,
      '- 참고 본문 장표(도식 아이디어): %scatalog/body.md · 아이콘 85개: %scatalog/icons.md' % (BASE, BASE),
      '- 사람용 이용 방법: %sai.html' % BASE, '']
open(os.path.join(ROOT, 'catalog.md'), 'w', encoding='utf-8').write('\n'.join(C))
print('화면(글자 수):', sizes, '· catalog.md', os.path.getsize(os.path.join(ROOT, 'catalog.md')) // 1024, 'KB')
