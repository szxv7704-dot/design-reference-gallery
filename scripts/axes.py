# 표지 분류의 두 축(분위기 · 표현 방식)을 읽고 검사한다. 원천은 data/axes.json 하나.
#   분위기   = 어떤 자리 · 청중에게 어떤 인상을 주나(사람이 고르는 기준): 단정한 · 경쾌한 · 감성적인 · 몰입감 있는 + 세부 분위기
#   표현 방식 = 화면의 주된 시각 재료(무엇으로 그렸나): 기하·도형 · 선과 글자 · 지면·인쇄물 · 사진·오브젝트 · 재질·손맛 · 픽셀·게임 · 지도·도표 · 전통·문양 · 빛·하늘
# 본문 계열(rounds.json 의 family · A~H)은 덱에 이어 붙이는 목차 · 간지 · 본문 묶음이라 건드리지 않는다.
# 실행: python3 scripts/axes.py   (빠진 표지 · 틀린 값이 있으면 종료 코드 1)
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, 'data', 'axes.json'), encoding='utf-8'))
MOODS = D['mood']['values']          # {분위기: {desc, subs: {세부: 설명}}}
FORMS = D['form']['values']          # {표현 방식: 설명}
MOOD_ORDER = list(MOODS)
FORM_ORDER = list(FORMS)
SCOPES = D['scope']['values']        # {갖춘 범위: 설명} — 분류 축이 아니라 카드에 붙이는 표시
SUB_ORDER = [s for m in MOODS.values() for s in m['subs']]

def of_style(sid): return D['styles'].get(sid)
def of(no): return D['covers'].get(str(no)) or D['decks'].get(str(no))
def label(a): return '%s › %s · %s' % (a['mood'], a['sub'], a['form']) if a else ''

def problems(nos=None):
    out = []
    for key, a in list(D['styles'].items()) + list(D['covers'].items()) + list(D['decks'].items()):
        if a.get('mood') not in MOODS: out.append('%s: 분위기 "%s" 가 정의에 없음' % (key, a.get('mood')))
        elif a.get('sub') not in MOODS[a['mood']]['subs']: out.append('%s: 세부 분위기 "%s" 가 %s 아래에 없음' % (key, a.get('sub'), a['mood']))
        if a.get('form') not in FORMS: out.append('%s: 표현 방식 "%s" 가 정의에 없음' % (key, a.get('form')))
    for no in nos or []:
        if not of(no): out.append('#%s: 두 축 값이 없음(data/axes.json covers 에 넣을 것)' % no)
    return out

if __name__ == '__main__':
    rounds = json.load(open(os.path.join(ROOT, 'data', 'rounds.json'), encoding='utf-8'))
    styles = json.load(open(os.path.join(ROOT, 'data', 'styles.json'), encoding='utf-8'))['styles']
    nos = [r['no'] for r in rounds if r.get('role') == '표지' and not r.get('hidden')]
    p = problems(nos) + ['스타일 %s: 두 축 값이 없음' % s['id'] for s in styles if s['id'] not in D['styles']]
    from collections import Counter
    print('분위기:', dict(Counter(a['mood'] for a in D['covers'].values())))
    print('표현 방식:', dict(Counter(a['form'] for a in D['covers'].values())))
    print('\n'.join(p) if p else '문제 없음: 표지 %d개 · 스타일 %d벌' % (len(nos), len(styles)))
    sys.exit(1 if p else 0)
