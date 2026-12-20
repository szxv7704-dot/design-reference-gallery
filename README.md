# 발표 디자인 라이브러리

사람이 발표자료 **스타일을 고르고**, AI가 그 스타일을 읽어 **실제 발표에 적용**하게 하는 갤러리입니다. GitHub Pages로 공개됩니다: https://szxv7704-dot.github.io/design-reference-gallery/
작업 기록과 다음 할 일은 [`docs/worklog.md`](docs/worklog.md), 분류 기준은 [`docs/patterns.md`](docs/patterns.md), 만드는 규칙은 [`docs/criteria.md`](docs/criteria.md).
모든 기관명 · 사업 · 수치는 **가상 예시**이고, 사진은 AI로 만든 것입니다.

## 구조

| 경로 | 내용 |
|---|---|
| `data/styles.json` | **스타일 세트의 원천 데이터**: ID · 이름 · 분위기 · 전달 목적 · 유지/변경/피할 것 · 검증 기록. 화면과 AI용 목록이 모두 이것을 읽는다 |
| `data/roles.json` · `data/patterns.json` | 세트가 갖출 열 가지 역할과 그 역할에 쓰는 구성(분량 · 넘칠 때 규칙) |
| `index.html` · `present.html` · `concept.html` · `styles/{ID}.html` · `body.html` · `wow.html` · `print.html` · `icons.html` · `ai.html` · `catalog.md` | 화면과 AI용 목록. **`scripts/gallery.py`가 만든다(손으로 고치지 말 것).** 첫 화면(카드 넷: 발표자료 · 인쇄 · 홍보물 · 아이콘 · AI에게 맡기기) → 발표자료 고르기(컨셉 정하기 · 제목 글자 고르기 · 본문 지정하기 · 와우 포인트 적용하기) |
| `wow/{01..39}.html`(30 · 34는 빈 번호) · `wow/wow.css` · `wow/wow.js` | 와우 포인트: 기법 하나 = 덱 하나(표지 · 크게 보기 · 쓰는 법). **`scripts/wow.py`가 `wow/wow.html`(한눈에 보기 13장)에서 만든다.** 썸네일 `wow/thumbs/{번호}-{1,2}.jpg`(640 × 360). 목록에 쓰는 `-2`는 **`scripts/wow_thumbs.js`가 만든다**: 크게 보기의 데모 상자만 잘라 '처음 → 결정적 순간' 두 장면(정지에 가까운 기법 · 16:9 영상형은 한 장면). 번호마다 찍는 시각은 스크립트의 `PICK` |
| `type.html` · `data/type.json` · `type/type.css` · `type/type.js` | **제목 글자 고르기**: 표지 제목 글자 스타일 27가지(애시드 그래픽 ~ 엠보싱). 화면은 `gallery.py`가 `data/type.json`에서 만들고, 견본은 **손으로 쓴** `type/type.css` · `type/type.js`가 그 자리에서 그린다(썸네일 없음). 25개는 글꼴 + CSS라 입력칸의 글자로 바뀌고, 아르데코 · 블랙레터는 맞는 한글 글꼴이 없어 ㄱ · ㄴ · ㄷ · ㅏ를 SVG로 그린 '가나다 전용'. 발표자료 고르기의 두 번째 카드 그림도 같은 견본 |
| `wow/parade.js` · `wow/parade.html` | **손으로 쓴 파일**(만들기 스크립트 없음). 39 뒷장 행렬을 완성 덱에 한 줄로 넣는 스크립트와, 그것을 덱 키트 예시 덱(A~L)에 넣어 보는 화면 |
| `kit/` | 스타일 파일: 공용 부품(`parts.css`) · 스타일 CSS(`{ID}.css`) · 디자인 규칙(`{ID}.design.md`) · 10장 예시(`{ID}-set.html`) · 구성 모음(`{ID}-var.html`) · 다른 주제 시험(`{ID}-set2.html`) · AI 적용 안내(`{ID}.md`) · 배포 CSS(`v1/`) |
| `covers/` | 표지에서 넓힌 10장 덱 29벌(`scripts/covers.py`. 표지마다 색 · 글꼴은 `data/covers.json`): `{번호}.html` · `{번호}.css` · 썸네일 |
| `src/flows/` | 예시 발표의 원본(스타일 공용): `var.html`(구성 모음 — 역할마다 배치가 다른 구성 셋. 10장 예시는 여기서 스타일마다 다른 조합을 골라 만든다, `data/variants.json`) · `set2.html`(다른 주제) · `plan.html` · `share.html` |
| `refs.html` · `deck.html` · `catalog/` · `light/` · `data/covers.json` | 참고 장표 모음(기존 장표 118개 · 아이콘) · 표지별 미리보기 · 참고 목록 · 가벼운 코드. `scripts/site.py` · `scripts/light.py`가 만든다. 참고 장표를 나누는 기준(분위기 전용 본문 · 공용 본문 · 덱 대표)은 `scripts/refsel.py` 하나에 두고 `site.py` · `gallery.py`(본문 지정하기)가 같이 쓴다 |
| `refs/NN.html` · `thumbs/NN.jpg` · `data/rounds.json` | 참고 장표 원본 · 썸네일 · 목록 |
| `src/linetype/{번호}.html` · `data/linetype.json` · `scripts/linetype.py` | **선과 글자 장표**(#123~#130): 그림 없이 선과 글자만으로 정돈한 표지 + 본문 한 쌍 = 한 회차, 단정한 분위기의 세부 분위기(정중한 · 신뢰감 · 약간 귀여운 · 재밌는) × 두 쌍. 장표 CSS · 표지 · 본문은 손으로 쓰고(`.@P` 접두어 · `24u` = 가상 1600 × 900 단위), 설명 · 색 · 글꼴은 json. `linetype.py`가 `src/{번호}/page.html`을 만든다. 본문만 보기는 `?v=body`, 본문 썸네일 `thumbs/{번호}-body.jpg`. 컨셉 정하기 · 본문 지정하기 · 참고 장표 모음에 따로 묶인다 |
| `src/moodcover/{번호}.html` · `data/moodcover.json` · `scripts/moodcover.py` | **분위기 표지**(#134~#141): 주제가 아니라 분위기(공식적 · 세련된 · 다정한 · 힘찬 · 감동 · 기대감 · 참여형 · 체계적)로 고르는 발표 첫 장. 표지 한 장 = 한 회차(본문 짝 없음), 뒤 본문은 표지별 덱(`deck.html?cover=번호`)에서 공용 본문에 이 표지의 색 · 글꼴을 입힌다. 표지 CSS · section 은 손으로 쓰고(`.@P` 접두어 · `24u` 단위, 등장은 `class="a"` + `--an`), 설명 · 색 · 글꼴은 json. 컨셉 정하기 · 참고 장표 모음에 따로 묶인다 |
| `docs/worklog.md` | 작업 기록: 스타일 현황 · 한 검증 · 다음 시작점 |

다시 만드는 순서:

```
python3 scripts/kit.py            # 스타일 CSS · 예시 발표 · 적용 안내(스타일을 적으면 그것만: kit.py C E)
node scripts/kit_thumbs.js        # 예시 발표 썸네일
python3 scripts/light.py && python3 scripts/triage.py && python3 scripts/site.py   # 참고 장표 쪽
node scripts/wow_thumbs.js        # 와우 포인트 목록 썸네일(데모를 고친 번호만: wow_thumbs.js 15 33)
python3 scripts/gallery.py        # 화면 · catalog.md
node scripts/check.js kit C-set C-set2   # 넘침 · 글자 크기 · 인터넷 없이 열리는지
node scripts/check_decks.js       # 표지별 미리보기 전체 검사
```

선과 글자 장표(#123~#130)를 고쳤을 때:

```
python3 scripts/linetype.py [번호]                 # src/linetype · data/linetype.json → src/{번호}/page.html
python3 scripts/build.py 번호 && python3 scripts/light.py 번호
node scripts/thumb.js refs/번호.html thumbs/번호.jpg && node scripts/thumb.js "refs/번호.html?v=body" thumbs/번호-body.jpg
python3 scripts/linetype.py --rounds && python3 scripts/triage.py && python3 scripts/site.py && python3 scripts/gallery.py
node scripts/check.js refs 번호
```

분위기 표지(#134~#141)를 고쳤을 때(브라우저 · fontTools 가 있는 PC에서 한 번에):

```
python3 scripts/moodcover.py --all     # 원본 → refs · light · 썸네일 → rounds.json → triage · site · gallery → check
```

## 레퍼런스 장표의 옛 분류 (rounds.json 필드)

아래는 `data/rounds.json`에 남아 있는 필드의 뜻입니다. 첫 화면은 이 분류 대신 기본 장표(`pattern`)와 판정을 씁니다. 새 장표에는 `pattern`을 적습니다.


맨 위는 **무엇을 만드나**(`use`), 그 아래는 모든 장표에 공통인 필터, 마지막으로 용도별 전용 필터.

### 1. 역할 — `role` (모든 장표에 하나, 한 가지 기준: "이 장표는 어디에 쓰이나")
| 역할 | 판정 기준 | 예 |
|---|---|---|
| `표지` | 가장 큰 글자가 사업 이름. 덱의 첫 장, 분위기를 정한다 | #17, #58, #71 |
| `본문` | 섹션 머리말 + 결론 한 문장 제목 + 도식. 표지 뒤 한 장 | #20, #47~#57 |
| `목차·간지` | 목차·섹션 간지·마무리(계열 키트) | #46, #52, #62 |
| `발표 틀` | 한 장이 아니라 여러 화면을 넘기는 진행 방식(허브·스크롤·카드 넘김·탐험 지도) | #33, #34, #35, #75 |
| `인쇄·홍보물` | 화면 발표가 아닌 종이·게시용(포스터·리플렛·소식지·배너·티켓) | #63~#70, 기본 틀 #131~#133 |

`type`(실험형·실무형·계열키트·인쇄물)은 만든 경로 기록으로만 남긴다. 갤러리는 `role`로 나눈다(없으면 type으로 추정). `use`는 role에서 나온다(인쇄·홍보물이면 "인쇄·홍보물", 나머지는 "발표 덱").

### 2. 공통 필터 (모든 장표에 적는다)
- `family` **분위기**: A 픽셀 게임 · B 미니멀 스튜디오 · C 경쾌한 놀이 오브젝트 · D 인쇄·종이 에디토리얼 · E 자연 재질 · F 관측·중계 인포그래픽 · G 어두운 콘셉트 · H 전통 공예·문양. 본문 요소는 `family` 대신 어울리는 분위기 목록 `families`.
- `motion` **움직임**: `정지` / `모션`(저절로 움직임) / `인터랙션`(눌러서·넘겨서 조작)
- `domain` **분야**: `학생·교육과정` / `돌봄·유아` / `특수교육` / `업무·행정` / `시설·안전` / `지역·문화`. 세부 주제는 `topic`(검색으로 찾는다).
- `series` **시리즈**(선택): 한 캠페인으로 묶이는 장표들의 이름(예: `업무도구 나눔`).

### 3. 전용 필터
- 본문(`role: 본문`)
  - `info_type`: 비전 체계도, 현안→해결방안, 배경·목적, 분류·유목화, 흐름·절차, 조직·체계, 일정, 핵심 수치, 비교·순위, 추이, 구성비, 표·목록, 지도·분포
  - `modules`: 장표 안 모듈 1~3개(셰브런 단계, 현안→해결 표, 위계도, 방사형, 순환, 깔때기, 매트릭스, 비교 VS, 카드 묶음, 수치 타일, 막대, 선, 도넛, 표, 타임라인, 간트, 지도)
  - `kind` **정형 유형**(새 장표는 이것을 적는다): 사업 개요 · 추진 체계 · 추진 경과 · 주요 추진 내용 · 핵심 성과 · 목표 대비 달성 · 전년 대비·비교 · 추이 · 구성비 · 참여 분포 · 우수 사례 · 참여자 목소리 · 만족도 · 전후 비교 · 시사점·과제 · 향후 계획 · 단계·절차 · 요약표 · 자주 묻는 질문. 없으면 `info_type`에서 옮겨 센다(docs/criteria.md 3). 갤러리 '무엇을 보여 주나'가 이것이다.
  - `section`: (옛 기준) 계획안 속 위치. 갤러리에서는 더 쓰지 않는다.
- 화면 옮기기: `show_in: "concept"` — 표지부터 본문까지 통째로 만든 발표 덱(예: #122 칠판). 인쇄 · 홍보물 화면의 '특수 발표 틀' 대신 **컨셉 정하기의 '한 벌로 만든 덱'**에 싣는다.
- 숨기기: `hidden: true` · `hide_reason` — 제작 기준에 걸린 장표. 파일은 남기고 목록에서만 뺀다.
  - `texture`: 평면 / 약한 입체 / 재질, `deck_ok`·`deck_note`: 덱에 넣으면 안 되는 요소와 그 이유
- 인쇄·홍보물
  - `print_kind`: `포스터` / `리플렛·소책자` / `소식지` / `배너` / `티켓·굿즈` (여러 개 가능)
  - `format`: 판형 설명(예: `A3 세로 포스터 + A4 3단 접지 리플렛`)

카드 표시: 움직임은 `■ 정지`·`▶ 모션`·`◉ 인터랙션` 꼬리표로 늘 보이고, `deck_ok: false`인 요소는 흐린 썸네일·점선 테두리와 `실패 사례 · 덱 제외` 꼬리표로 구분한다(배울 점은 `deck_note`).

분위기 필터: 자기 분위기(`family`)가 있는 장표는 그것으로, 중립 장표(본문)는 어울리는 분위기 목록(`families`)으로 걸린다. 칩 숫자는 지금 고른 역할 안에서 센다.

## 갱신 방식

새 장표를 자동으로 만드는 루틴은 2026-11-13에 모두 꺼 두었습니다. 장표를 손으로 넣을 때는 `refs/NN.html` · `thumbs/NN.jpg` · `data/rounds.json`을 갱신하고 위 세 스크립트를 돌립니다.
`data/rounds.json`의 `v`(HTML·썸네일 내용의 md5 앞 8자리)는 링크와 썸네일 주소 뒤에 `?v=`로 붙어 브라우저 캐시를 피합니다.

## 소스와 빌드 (인터넷 없이 도는 장표)

`refs/{번호}.html`은 **빌드 결과물**입니다. 직접 고치지 말고 `src/{번호}/`를 고친 뒤 빌드합니다.

| 위치 | 내용 |
|---|---|
| `src/{번호}/page.html` | 페이지 원본. 글꼴 · 큰 그림 · 외부 라이브러리 자리는 `/*@@FONTS@@*/` · `@@ASSET:이름@@` · `@@IMPORTMAP:three@@` 자리표시 |
| `src/{번호}/assets/` | 페이지에 들어가는 사진 · 조각 그림 원본 |
| `src/{번호}/build.json` | 쓰는 글꼴(가족 · 굵기) · 자산 목록 · 외부 라이브러리 |
| `fonts/*.woff2` | 글꼴 원본(OFL). 한글 2,350자 + 영문 · 문장부호 + 갤러리에 쓰인 글자 |
| `vendor/three/` | three.js r160(MIT) 사본 |

```
python3 scripts/build.py 109        # src/109 → refs/109.html  (all = 전부)
node scripts/check.js refs          # 바깥 연결을 막고 전 장표 검사 → check/report.json
python3 scripts/extract.py 110      # (옛 장표를 src/ 로 옮길 때만) refs → src
python3 scripts/ingest.py 111       # 새 회차: 추출 → 없는 글꼴 받기 → 빌드 → 검사 → v 재계산 (실패 시 종료 코드 1)
```

- `check.js`는 바깥 연결 · 콘솔 오류 · 글꼴 외에 **장표 규칙**도 봅니다(`data/rounds.json`의 `motion`·`role` 기준, 하나라도 걸리면 실패 → `ingest.py`도 실패).
  - `reduced_motion`: 모션·인터랙션 장표에 `prefers-reduced-motion` 처리가 없음
  - `infinite_under_reduce`: 움직임 줄이기를 켜도 무한 반복 애니메이션(안내 깜빡임 등)이 계속 돎
  - `print_css`: 인쇄·홍보물에 `@media print`가 없음
  - `slide_overflow` · `small_text`: 덱 키트 예시 덱의 장마다 내용이 1920 × 1080 밖으로 나가거나 글자가 22px 미만
  - `stage_ratio` · `stage_overflow`: 덱 장표(`.stage-frame` 안 무대)가 16:9가 아니거나 내용이 무대 밖으로 넘침
  - 움직임 줄이기는 장표 CSS(`#psNN-css`) 안에 `animation:none` · 전환 0.01초로 두고, 단계 연출을 스크립트로 돌리는 장표는 `go()`에서 그 단계의 끝 모습으로 바로 보낸다(코드 복사 칸에도 그대로 실림).
- 빌드는 페이지에 쓰인 글자만 잘라 글꼴을 박아 넣고, 그림 · 라이브러리도 파일 안에 넣습니다. 결과물에 바깥 주소가 없습니다(‘코드 복사’ 안의 글은 예외).
- 새 글꼴이 필요하면 `fonts/needed.json`에 적고 `scripts/fetch_fonts.py` → `scripts/pack_fonts.py`(원본 ttf는 저장소 밖).

## 공통 부품: 아이콘 세트

`icons/icons.html`(갤러리에서 열림) · `icons/icons.json` · 원본 페이지 `src/icons/`.

- 85개, 12묶음(사람 · 학교·교육 · 목표·성과 · 분석·자료 · 예산·재정 · 일정·시간 · 행정·문서 · 안전·복지 · 시설·환경 · 디지털 · 소통·홍보 · 체계·흐름).
- 규격: 24×24, 선 1.75, 둥근 끝, `currentColor`. 배지 4종(평행사변형·원·사각·선만)은 `--ds-*` 변수를 따른다.
- 원본 [Tabler Icons](https://tabler.io/icons) © Paweł Kuna, MIT(`icons/LICENSE-tabler.txt`). 선 굵기만 2→1.75로 조정.
- 루틴은 인덱스 DB `icons` 모음(`_set` = 규칙·CSS·SVG 틀, `g01`~`g12` = 묶음별 아이콘)에서 읽어 SVG를 페이지 안에 넣는다.
- 아이콘을 더할 때: `icons/icons.json`에 같은 규격으로 넣고 `src/icons/page.html`의 데이터도 바꾼 뒤 `python3 -c "import sys;sys.path.insert(0,'scripts');import build;build.build('icons','icons')"`로 다시 만든다. 인덱스 DB도 함께 고친다.

## 덱 키트 (곁가지)

A(픽셀 게임) · B(미니멀 스튜디오) · C(경쾌한 놀이 오브젝트) · D(인쇄·종이 에디토리얼) · E(자연 재질) · F(관측·중계 인포그래픽) · G(어두운 콘셉트) · H(전통 공예·문양)과 **무난한 기하 계열** I(원과 반원) · J(사선 띠) · K(모듈 격자) · L(점 격자), 모두 열둘이 있고, 모음 화면은 `kit/index.html`입니다(이 화면은 손으로 만든 옛 화면이라 아직 A~H만 있습니다. 열둘은 `concept.html`에서 봅니다).
열두 키트는 **같은 부품 이름**(기본 장표 23가지)을 쓰고, 계열마다 모양과 상징 부품만 다릅니다(A 진행 칸 `.prog` · B 모형대 매스 `.mass` · C 블록 탑 `.blocks` · D 판 번호 `.reg` · E 나이테 `.rings` · F 구간 띠 `.lane` · G 별 잇기 `.stars` · H 막새 줄 `.tiles` · I 원 묶음 `.orbs` · J 사선 띠 `.slant` · K 격자 칸 `.mods` · L 점 격자 `.pips`).
기하 계열 I~L은 **한 색 계열의 명도 단계 + 포인트 한 색**, 계열끼리 글꼴 · 색이 겹치지 않고, 장에 들어설 때 0.7초 안에 한 번 도는 CSS 모션이 있습니다(자리 이동 없이 크기 · 투명도 · 잘라 내기만, 움직임 줄이기에서는 끝 모습). K · L은 밝은 포인트색을 면에만 쓰고 글자 강조는 `--x-key-text`(대비 확보).
E · G · H의 상징 부품은 **그림(이미지)**입니다: 근거 장표 #91(나무 단면) · #103(밤하늘 · 별자리) · #110(수막새)의 그림을 그대로 떠내 `kit/img/`에 두었습니다(`node scripts/kit_img.js 임시폴더 && python3 scripts/kit_img.py 임시폴더`). 배포 CSS는 그림을 주소로, 인터넷 없이 도는 덱은 파일 안에 넣습니다.
예시 덱의 원본은 계열 공용이고(`src/flows/`), 상징 부품 자리(`@@SIG:cover@@` · `@@SIG:toc:1@@` · `@@SIG:divider:3@@` · `@@SIG:close@@`)만 `scripts/kit.py`가 계열별로 채웁니다.

| 위치 | 내용 |
|---|---|
| `kit/deck.css` · `kit/deck.js` | 모든 계열 공용 바탕 · 엔진: 1920 × 1080 무대 통째 줄이기, ← → · Space · F, 장 수 · 점 · 쪽 표시 자동, `data-steps` 단계 공개, 인쇄 장당 1쪽(16:9), 움직임 줄이기 |
| `kit/parts.css` | 공용 정형 부품(계열 토큰을 따름). 성과 공유회: `.brief` · `.mile` · `.delta` · `.goal` · `.likert` · `.ba` · `.case`(사진 자리 `.ph`) · `.road`. 기본 장표: 한 문장 `.say` · 항목 `.points` · 용어 정의 `.define` · 인용 `.quote` · 체계 `.tree` · 추이 `.trend` · 구성비 `.share` · 화면 짚기 `.shot` · 질문 `.ask` · 할 일 `.todo` |
| `kit/{A~L}.css` | 계열 토큰(`--ds-*`)과 계열 부품(표지 · 목차 · 간지 · 마무리 · 상징 부품 · 카드 · 수치 타일 · 막대 · 현안→해결 · 간트 · 표) + 공용 부품 계열 조정 |
| `kit/{A~L}.design.md` | 계열 디자인 규칙(한글 기준, 손으로 씀) |
| `src/flows/{share,plan}.html` | 예시 덱 원본(계열 공용). 흐름과 덱의 짝은 `data/flows.json`(`deck` · `more`). 장마다 `data-pattern` = 기본 장표 id, 장 앞 주석 `<!-- 3. 이름 -->` |
| `src/kit-{A~L}/build.json` | 계열이 쓰는 글꼴(가족 · 굵기) |
| `kit/{계열}.html` · `-plan.html` · `kit/{계열}.md` · `kit/v1/` · `kit/thumbs/` | **만든 것**: 인터넷 없이 도는 예시 덱 · 계열 지시서 · 배포용 CSS/엔진 · 썸네일 · AI용 안내 |
| `scripts/kit.py`의 `META` | 계열마다 다른 것(근거 장표 · 글꼴 역할 · 한 줄 소개 · 상징 부품 설명) |

```
python3 scripts/kit.py                           # 전부 다시 만들기(계열을 적으면 그 계열만)
node scripts/kit_thumbs.js                       # 예시 덱 썸네일 kit/thumbs/{계열}{-흐름}-{장}.jpg
python3 scripts/kit.py inline B 슬라이드.html      # AI가 만든 덱을 인터넷 없이 도는 파일 하나로
```

- 계열 지시서(`kit/{계열}.md`)는 그 키트 하나로 덱을 만들 때 AI에게 주는 글입니다. 첫 화면에는 넣지 않습니다.
- 기본 장표를 더하거나 고칠 때: `data/patterns.json` → 부품 CSS(`kit/parts.css`) → 예시 덱 원본에 그 장 추가(`data-pattern`) → 위 명령으로 다시 만들기. 견본 코드는 예시 덱에서 그 기본 장표가 처음 나오는 장을 그대로 씁니다.
- 배포판은 `https://szxv7704-dot.github.io/design-reference-gallery/kit/v1/{계열}.css`를 불러오므로 `kit/v1/`은 GitHub Pages에 올라가야 동작합니다. 이미 나간 덱이 깨지지 않게 **있는 클래스의 모양은 바꾸지 않고 더하기만** 합니다. 모양을 바꿔야 하면 버전을 새로(`v2`) 만듭니다.

## 글꼴 라이선스

모든 글꼴은 SIL OFL 1.1입니다. 표는 `fonts/LICENSES.md`, 전문은 `fonts/OFL.txt`.
- 빌드는 줄인 글꼴에도 저작권 · 라이선스 이름표(0 · 13 · 14)를 남기고, 장표 글꼴 앞에 고지 주석을 붙입니다.
- 저작권 문구의 예약 이름(Saira)이 글꼴 이름에 있으면 수정본 이름에서 `DRG`로 바꿉니다(장표 CSS의 이름은 그대로). 도우미: `scripts/fontlic.py`.

## 공통 부품: 와우 포인트 37

`wow/wow.html`(갤러리에서 열림) · 원본 `src/wow/`. 발표 와우 기법 37가지를 열 묶음(드러내기·이동 / 대비·전환 / 숫자 체감 / 은유·세계관 / 감각·형식 / 소리가 보이는 모션 / 흐름·시선 / 표시·뒤집기 / 장면 잇기 / 형태·렌즈)으로 모은 13장 덱. 장마다 기법이 실제로 움직이고(← → 넘기기 · R 다시 재생), 인쇄하면 끝 화면으로 한 장씩 나온다.

- 사진 9장(`src/wow/assets/wow-*.webp`)은 `page.html` 맨 위 `--img-A`~`--img-N` 변수로 연결한다(N = 불꽃 배경 밤바다).
- ⑥ 팡! 터뜨리기: 캔버스 입자 불꽃(로켓 → 국화·버들·은빛 불꽃 → 연기·빛 번짐), 글자 없음. ⑥ 타이포 조립: 글자를 가로획·세로획·고리 조각으로 나눠(긴 획은 반으로) 자기 칸 안에서 0.14~0.3초마다 90°·45°로 돌고 자리를 바꾸다 2~2.7초에 맞춘다. 두 카드 모두 '⤢ 크게 보기'로 화면 전체 재생, 인쇄하면 끝 장면 한 장.
- ⑥ 칙칙폭폭 지나가기: 입체 글자(Black Han Sans에 두께) '새로운 출발'의 음절 하나가 객차 한 량. 바퀴 없이 차대·연결고리만 달고 레일 위로 오른쪽에서 들어와 레일 이음매마다 앞 칸부터 덜컹이며 멈추고, 멈출 때 칸끼리 밀렸다 당겨짐. 배경은 이미지 없이 해 질 녘 그러데이션·지평선·레일.
- ⑥ 쿵! 내려앉기: 어두운 무대 위 조명, 그림자가 먼저 커지고 입체 글자 '기간 절반'이 떨어져 착지 → 화면 흔들림·눌렸다 펴짐·바닥 균열·먼지·파편 → 말머리 '그래서 결론은'. 의성어 글자는 쓰지 않음.
- ⑦ 흐름·시선(2026-11-28): 흐름 띠(띠 두께 = 금액) · 점 다시 모으기(JS `regroup`) · 시선 넘기기 · 한 바퀴 돌기(`@property --a` 원형 채움). ⑧ 표시·뒤집기: 출발판 넘김(JS `flap`) · 동그라미 치기(숫자 안 SVG 펜 고리 + Nanum Pen Script 메모) · 카드 뒤집기. 기법 도감 awesome-ai-motion(MIT)의 기법 이름 · 개념만 참고했고 구현은 새로 썼다(GSAP 없음). 기존 24개와 개념이 겹치는 후보(조직도 펼치기 · 표 정렬 · 층 쌓기 · 글자 암호 풀기)는 뺐다.
- ⑨ 장면 잇기 · ⑩ 형태·렌즈(2026-11-28): 사용자가 보낸 GSAP 쇼케이스 화면 녹화(The Whoopsies · FORMAT · Showreel 2025)에서 찾은 기법. 줌 스루 · 사선 패널 교체 · 선이 모여 줌 · 카드 더미 펼치기 · 도형 쌓기 · 회전 글자 막대 · 렌즈 속 장면. 원작의 그림 · 화면 구성은 가져오지 않았다. '격자 → 한 장 확대'는 04 허브 이동과 같아 카드 더미 펼치기로 바꿨다. 묶음 번호가 두 자리(g10)라 `wow.py`는 `g\d+`로 읽는다.
- ⑨ 줌 스루(2026-11-29 교체): 사용자가 만든 마무리 연출로 바꿨다. '고맙습니다.'의 ㅁ 속으로 다가가면 다른 글자는 ㅁ 쪽으로 돌며 빨려 들고, ㅁ의 네모가 굵은 선의 동그란 입(앞니 둘 · 혀)으로 바뀌며 눈 · 볼이 생긴 뒤, 입 안으로 들어가 별 사이로 'Go'가 튀어나온다(7.6초, 캔버스 JS `Thru`). 글자 윤곽은 `scripts/thru_glyphs.py`가 Gothic A1 Black에서 뽑아 `page.html`에 넣은 `THRU_GLYPH` 상수라 글꼴 로딩을 기다리지 않는다. 글자를 바꾸려면 이 스크립트를 고쳐 출력을 그 상수 자리에 다시 넣는다(ㅁ은 '맙'의 왼쪽 위에 포개진 두 윤곽으로 찾는다). 크게 보기는 넓은 화면(`wow.py`의 `WIDE`).
- ⑨ 39 뒷장 행렬(2026-11-29): 사용자가 보낸 GSAP 쇼케이스 화면 녹화(FORMAT)의 표지 연출 — 흰 막이 위로 걷힘 → 제목이 글자마다 아래에서 솟음 → 표지가 흐려지고 뒷장들이 가운데 한 줄로 흘러감 → 2장이 다가와 화면 가득. 뒷장은 원본에선 올라오지만 사용자 요청대로 **내려오기가 기본**, `data-dir="up"` 이 원본 방향. 덱을 다 만든 뒤에 넣는 기법이라 데모 카드와 함께 **`wow/parade.js`**(완성 덱 맨 끝에 `<script src=".../wow/parade.js">` 한 줄)를 두었다: 덱의 장을 그때그때 떠서(복제 · 축소, 움직임은 끝 화면으로) 줄 세우고, 끝에서 `DECK.next()` 또는 → 키를 보내 덱 엔진은 건드리지 않는다. 도는 중 키 · 누르기는 바로 끝내고 그 키는 덱이 받는다. 표지에 덱 자체의 긴 오프닝(1.2초 넘게 남은 움직임, 예: M 스위스 그리드)이 있으면 막 · 제목 솟기는 건너뛰고 그 오프닝이 끝난 뒤 줄을 세운다. 표지가 안 보이면(#3 주소) · 움직임 줄이기면 돌지 않는다. `wow/parade.html` 은 덱 키트 예시 덱을 iframe 으로 열고 같은 출처에서 parade.js 를 넣는다(GitHub Pages 에서만, `file://` 은 덱만 보임).
- 번호는 덱 순서대로 매기되 `<article class="card" data-no="39">` 처럼 번호를 단 카드는 그 번호를 쓴다(⑨ 중간에 넣어도 36~38 주소가 밀리지 않음). ⑨는 4칸 → 5칸(`c5`)이 됐지만 33~35 기법 덱의 무대 비율은 `wow.py` 의 `KEEP` 으로 그대로(1/.9, 32 줌 스루는 16:9). 카드 안 `<p class="apply">` 는 한눈에 덱에선 숨기고 기법 덱 '쓰는 법' 장 아래 칸 · `data/wow.json` 의 `apply` · catalog.md 로 나간다.
- **30 동그라미 치기는 뺐다(2026-12-06)**: 31~38 카드에 `data-no`를 달아 번호 · 주소를 그대로 두었다. 그래서 30은 빈 번호이고 번호(01~39)가 개수(38)보다 크다. 기법 덱 표지는 'WOW POINT 31 · 와우 포인트 38가지 중 하나'. ⑧ 표시·뒤집기는 두 장이라 `cards c2`(카드 크기는 3열과 같게 가운데로).
- **34 선이 모여 줌도 뺐다(2026-12-06)**: 동그라미 · 직선 관계도가 스마트아트처럼 '밤티'(사용자 평), 뜻도 35 · 36과 겹침. 35~38은 이미 번호를 달아 둬서 주소 그대로 — 빈 번호 30 · 34, 개수 37. ⑨ 장면 잇기는 다시 4칸(`c4`).
- **25 흐름 띠는 캔버스(JS `Money`)로 새로**: 흰 바탕 SVG 띠가 '엑셀 차트 같다', 이어 굵은 띠 면이 '뚱뚱하다'는 평 → 어두운 바탕에 **가는 빛줄기 가닥(한 가닥 = 5억)**, 금빛 알갱이(돈)가 금액 비례로 가닥을 타고 흘러가고, 도착 칸이 아래부터 차오르며 금액을 센다(0 → 40억). 7.5초 뒤 멈추고, 멈춘 화면(움직임 줄이기 · 인쇄)엔 띠마다 알갱이를 띄엄띄엄 남긴다.
- 데모 상자(`.demo`, `container-type:size`) **자신의** 속성에 `cqw`를 쓰면 바깥 무대 기준으로 계산된다. 간격 · 여백은 자식 쪽에 두거나 %로.
- 다시 만들기: `python3 -c "import sys;sys.path.insert(0,'scripts');import build;build.build('wow','wow')"`
