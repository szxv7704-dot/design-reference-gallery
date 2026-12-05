# 참고 장표(rounds.json)를 나누는 기준: 분위기 전용 본문 · 공용 본문 · 모양 · 자리 · 덱 대표.
# 참고 장표 모음(scripts/site.py)과 본문 지정하기(scripts/gallery.py 의 body.html)가 같은 기준을 쓴다.
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import kit
J = lambda *p: json.load(open(os.path.join(ROOT, *p), encoding='utf-8'))
rounds = J('data', 'rounds.json'); tri = J('data', 'triage.json')
for r in rounds: r['no'] = int(r['no'])
FAMS = 'ABCDEFGH'
SECTIONS = [('현황', '배경 · 현황'), ('목표 및 지표', '목표 · 지표'), ('세부과제', '세부 과제'), ('추진체계', '추진 체계'), ('일정 및 예산', '일정 · 예산'), (None, '그 밖')]
SEC_NAME = dict(SECTIONS); SEC_ORDER = {k: i for i, (k, _) in enumerate(SECTIONS)}
MO = {'모션': '▶ 저절로 움직임', '인터랙션': '◉ 눌러서 조작', '정지': ''}
vis = sorted([r for r in rounds if not r.get('hidden')], key=lambda r: r['no'])
name = lambda r: re.sub(r'^레퍼런스\s*#\d+\s*', '', r['title'])
shape = lambda r: (tri.get(str(r['no']), {}).get('pattern') or '').replace('—', '')
light = lambda r: 'light/' + os.path.basename(r['file'])
ver = lambda r: ('?v=' + r['v']) if r.get('v') else ''
def one(r):
    t = re.split(r'(?<=[다요음함])\. | / ', (r.get('takeaway') or r.get('topic') or r.get('summary') or '').strip())[0]
    return t if len(t) <= 78 else t[:76].rstrip() + '…'
fits = lambda r, f: r.get('family') == f or (not r.get('family') and f in (r.get('families') or []))
by = lambda role: [r for r in vis if r['role'] == role]
body_ok = [r for r in by('본문') if r.get('deck_ok') is not False]
shared = [r for r in body_ok if len(r.get('families') or []) >= 4]            # 여러 분위기에 갈아 끼우는 공용 본문
own = lambda f: [r for r in body_ok if r not in shared and fits(r, f)]       # 그 분위기에만 맞는 본문
sec_sort = lambda rs: sorted(rs, key=lambda r: (SEC_ORDER.get(r.get('section'), 9), r['no']))
# 덱에 넣는 대표 본문(모양마다 하나, 손으로 고른다): 한 장에 도식이 적고 담백한 것, 분위기 색이 깨끗하게 입는 것
REPS = [80, 118, 120, 111, 85, 119, 121, 76, 84, 113, 86, 79]
SHAPES = [p['name'] for p in kit.PATTERNS]
