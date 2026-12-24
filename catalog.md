# 발표 디자인 라이브러리 — AI가 읽는 목록

> 사용자가 발표 내용과 함께 이 주소를 주면, 아래 순서로 스타일을 고르고 적용합니다. 모든 예시의 기관명 · 수치 · 사례는 가상이니 새 발표에 가져오지 마세요.
> `scripts/gallery.py`가 `data/styles.json` · `data/roles.json` · `data/patterns.json`에서 만든 파일입니다. 사이트 화면과 같은 데이터입니다.

## 적용 순서

1. 발표 내용과 각 장이 전하려는 것을 파악한다(누구에게, 몇 분, 장마다 한 가지).
2. 전체 스타일 하나를 고른다. 기본은 아래 표의 **검증된 세트** 중에서.
3. 장마다 알맞은 본문 구성을 고른다(아래 "구성" 표). 한 장에 구성 하나.
4. 고른 스타일의 **적용 안내**(표의 주소)를 열어 디자인 규칙 · 구성별 코드 · HTML 뼈대를 확인한다.
5. 유지할 요소를 지키면서 실제 내용을 넣는다. 내용이 넘치면 글자를 줄이지 말고 장을 나눈다. 사용자의 핵심 내용을 임의로 빼지 않는다.
6. 꼭 기억시킬 한두 장(표지 · 결론)에는 "와우 포인트" 표에서 기법 하나를 골라 쓸 수 있다. 덱 전체에 한두 번만. 표지 제목 글자는 "제목 글자 스타일" 표에서 이름으로 고를 수 있다(사용자가 이름을 말하면 그 스타일).
7. 전체가 한 디자인으로 보이는지, 글자가 잘리지 않는지, 장이 넘어가는지 확인한다.

**자료를 실제로 열어 읽지 못했다면 읽고 적용한 것처럼 말하지 않는다.** 열 수 없는 주소가 있으면 사용자에게 그 파일을 첨부해 달라고 한다. 사용자가 주지 않은 숫자 · 사실을 지어내지 않는다.

## 표지 분류 — 두 축

표지와 스타일은 두 축으로 나눈다. **분위기**(어떤 자리 · 청중에게 어떤 인상을 주나)로 먼저 고르고, **표현 방식**(무엇으로 그렸나)으로 좁힌다. 주제(사업 분야)는 분류에 쓰지 않는다. 사용자가 "단정하게", "몰입감 있게"처럼 말하면 분위기 축을, "사진으로", "선과 글자만"처럼 말하면 표현 방식 축을 본다.

| 분위기 | 이런 자리 | 세부 분위기 |
|---|---|---|
| 단정한 | 보고 · 계획 · 의례처럼 격식과 정리가 먼저인 자리 | 공식적(결재 · 간부 보고 · 업무보고처럼 정식 보고임을 먼저 알리는 자리) · 정중한(초대 · 인사 · 의례 · 역사 문화처럼 예를 갖추는 자리) · 신뢰감(성과 · 점검 · 실적처럼 근거와 숫자를 보여야 하는 자리) · 체계적(구조 · 단계 · 개념을 군더더기 없이 정리해 보이는 자리) · 약간 귀여운(단정한 틀은 지키되 유아 · 학부모 · 놀이 연수처럼 부드러운 자리) · 재밌는(단정한 틀은 지키되 글자 장난 하나로 분위기를 띄우는 자리) |
| 경쾌한 | 연수 · 캠페인 · 행사처럼 분위기를 띄우고 참여를 끌어내는 자리 | 귀여운(유아 · 초등 · 놀이처럼 밝고 사랑스러운 자리) · 참여형(단계를 깨거나 직접 해 보게 하는 연수 · 워크숍) · 힘찬(속도 · 경쟁 · 출발처럼 에너지가 필요한 자리) · 세련된(잡지 · 전시 포스터처럼 감각적으로 눈길을 끄는 자리) |
| 감성적인 | 설명회 · 성과 이야기처럼 마음을 움직여야 하는 자리 | 다정한(돌봄 · 관계 · 감사처럼 따뜻하게 다가가는 자리) · 감동(함께 이룬 결과를 마지막에 크게 보여 주는 자리) |
| 몰입감 있는 | 비전 선포 · 개막처럼 청중을 화면 안으로 끌어들이는 자리 | 기대감(새 출발 · 개막처럼 다음을 기다리게 하는 자리) · 긴장감(위기 대응 · 작전 회의처럼 집중을 모으는 자리) · 장엄한(비전 선포 · 불을 끄고 하는 발표처럼 크게 아우르는 자리) |

| 표현 방식 | 뜻 |
|---|---|
| 기하·도형 | 원 · 띠 · 격자 · 점 같은 단순 도형이 화면을 짠다 |
| 선과 글자 | 그림 · 사진 없이 괘선 · 글자 크기 · 타이포 격자로만 짠다 |
| 지면·인쇄물 | 신문 · 잡지 · 탑승권 · 서류처럼 인쇄물의 서식을 빌린다 |
| 사진·오브젝트 | 실사 사진이나 스튜디오에서 찍은 듯한 사물 한두 개가 주인공이다 |
| 재질·손맛 | 나무 · 종이 조각 · 물감 · 마커처럼 손으로 만든 듯한 재료감이 주인공이다 |
| 픽셀·게임 | 도트 그림과 게임 화면(창 · 진행 칸 · 지도)을 빌린다 |
| 지도·도표 | 지도 · 도면 · 경기장 · 전술판처럼 위치와 수치를 그린 판이 주인공이다 |
| 전통·문양 | 민화 · 기와 · 한지 · 문양처럼 전통 미술의 재료와 선을 쓴다 |
| 빛·하늘 | 밤하늘 · 우주 · 네온 · 조명처럼 빛이 화면을 만든다 |

두 축과 따로, 아래 묶음은 **갖춘 범위**(고르면 무엇이 함께 오나)로 나눴다. 디자인 종류가 아니다.

| 갖춘 범위 | 함께 오는 것 |
|---|---|
| 스타일 세트 | 10장 예시 + 역할마다 본문 구성 여럿 + AI 적용 안내. 내용에 맞춰 구성을 바꿔 쓸 때 |
| 완성 덱 | 표지부터 마무리까지 짜 놓은 덱 한 벌. 짜임을 그대로 따라갈 때 |
| 표지+본문 | 같은 디자인의 표지 한 장과 본문 한 장. 나머지 본문은 공용 본문에 색 · 글꼴을 입힌다 |
| 표지 | 첫 장만. 본문은 공용 본문에 색 · 글꼴을 입힌다 |

## 스타일 세트

| ID | 이름 | 분위기 › 세부 | 표현 방식 | 알맞은 전달 목적 | 상태 | 적용 안내 | 10장 예시 | 화면 |
|---|---|---|---|---|---|---|---|---|
| A | 픽셀 게임 | 경쾌한 › 참여형 | 픽셀·게임 | 단계를 하나씩 깨 나가는 과정을 보여 줄 때. 참여를 끌어내는 연수 · 학생 행사 | 검증된 세트 | https://szxv7704-dot.github.io/design-reference-gallery/kit/A.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/A-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/A.html |
| B | 미니멀 스튜디오 | 단정한 › 체계적 | 사진·오브젝트 | 개념과 비교를 군더더기 없이 전할 때. 어떤 주제에도 무난하다 | 검증된 세트 | https://szxv7704-dot.github.io/design-reference-gallery/kit/B.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/B.html |
| C | 경쾌한 놀이 오브젝트 | 경쾌한 › 귀여운 | 사진·오브젝트 | 하나씩 쌓아 가는 과정을 밝게 전할 때. 유아 · 초등 대상 안내 | 확장 중 | https://szxv7704-dot.github.io/design-reference-gallery/kit/C.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/C-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/C.html |
| D | 인쇄·종이 에디토리얼 | 단정한 › 신뢰감 | 지면·인쇄물 | 근거와 수치를 차분히 읽힐 때. 정책 · 계획 보고 | 검증된 세트 | https://szxv7704-dot.github.io/design-reference-gallery/kit/D.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/D-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/D.html |
| E | 자연 재질 | 감성적인 › 다정한 | 재질·손맛 | 천천히 자라는 변화를 이야기할 때. 환경 · 생태 · 마을 교육 | 확장 중 | https://szxv7704-dot.github.io/design-reference-gallery/kit/E.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/E-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/E.html |
| F | 관측·중계 인포그래픽 | 단정한 › 신뢰감 | 지도·도표 | 실적 · 순위 · 진행 상황을 중계하듯 보여 줄 때 | 검증된 세트 | https://szxv7704-dot.github.io/design-reference-gallery/kit/F.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/F-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/F.html |
| G | 어두운 콘셉트 | 몰입감 있는 › 장엄한 | 빛·하늘 | 흩어진 것을 하나로 잇는 이야기. 비전 선포 · 불을 끄고 하는 발표 | 확장 중 | https://szxv7704-dot.github.io/design-reference-gallery/kit/G.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/G-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/G.html |
| H | 전통 공예·문양 | 단정한 › 정중한 | 전통·문양 | 역사 · 문화 · 지역을 다루는 격식 있는 자리 | 검증된 세트 | https://szxv7704-dot.github.io/design-reference-gallery/kit/H.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/H-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/H.html |
| I | 원과 반원 | 단정한 › 체계적 | 기하·도형 | 부드럽지만 가볍지 않게 전할 때. 설명회 · 업무보고 등 어디에나 무난하다 | 검증된 세트 | https://szxv7704-dot.github.io/design-reference-gallery/kit/I.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/I-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/I.html |
| J | 사선 띠 | 단정한 › 공식적 | 기하·도형 | 격식 있게 정리해 보고할 때. 업무보고 · 계획 보고 | 검증된 세트 | https://szxv7704-dot.github.io/design-reference-gallery/kit/J.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/J-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/J.html |
| K | 모듈 격자 | 단정한 › 신뢰감 | 기하·도형 | 수치 · 실적이 많은 보고를 정돈되게 보일 때 | 검증된 세트 | https://szxv7704-dot.github.io/design-reference-gallery/kit/K.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/K-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/K.html |
| L | 점 격자 | 단정한 › 정중한 | 기하·도형 | 정책 · 비전을 차분하고 단정하게 전할 때 | 검증된 세트 | https://szxv7704-dot.github.io/design-reference-gallery/kit/L.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/L-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/L.html |
| M | 스위스 그리드 | 단정한 › 체계적 | 선과 글자 | 디자인 · 기획 연수, 단정하고 현대적인 설명회 · 보고 | 검증된 세트 | https://szxv7704-dot.github.io/design-reference-gallery/kit/M.md | https://szxv7704-dot.github.io/design-reference-gallery/kit/M-set.html | https://szxv7704-dot.github.io/design-reference-gallery/styles/M.html |

상태: **검증된 세트** = 10장 예시 · 다른 주제 시험 · 넘침 검사를 통과 / **확장 중** = 10장 예시는 있으나 검증이 끝나지 않음.

### A 픽셀 게임
- 유지할 것: 남색 게임 창 안에 정보를 담는다 / 픽셀 글꼴 하나로 쓰고 크기는 11의 배수 / 진행 칸으로 지금 위치를 보인다
- 바꿔도 되는 것: 창 안의 내용과 칸 수 / 강조할 창 하나
- 피할 것: 격식 있는 보고 · 긴 문장 / 창 밖에 장식 더하기

### B 미니멀 스튜디오
- 유지할 것: 밝은 청백 바탕에 흰 면, 그림자 하나 / 주황은 한 장에 한 곳 / 흰 덩어리(모형대)는 표지 · 흐름 · 마무리에만
- 바꿔도 되는 것: 강조할 낱말이나 칸 / 칸 수와 배치
- 피할 것: 색을 더 쓰기 / 본문에 상징 부품 넣기

### C 경쾌한 놀이 오브젝트
- 유지할 것: 하늘빛 흰 바탕과 굵은 제목 / 블록 수 = 섹션 수 / 빨강 강조는 한 곳
- 바꿔도 되는 것: 블록 층 수 / 카드 수
- 피할 것: 원색을 본문 글자에 쓰기 / 무거운 통계 위주 발표

### D 인쇄·종이 에디토리얼
- 유지할 것: 먹 명조 제목과 이중 괘선 / 남색과 주홍 2도 / 판 번호는 표지 · 흐름 · 마무리에만
- 바꿔도 되는 것: 강조할 숫자나 줄 / 표 · 목록의 행 수
- 피할 것: 둥근 모서리 · 그림자 강조 / 주홍을 두 곳 이상

### E 자연 재질
- 유지할 것: 회녹 종이 바탕에 나무색 농담 / 나무 단면 그림은 표지 · 흐름 · 마무리에만 / 청록 강조 한 곳
- 바꿔도 되는 것: 겹(섹션) 수는 5개까지 / 강조할 칸
- 피할 것: 다른 색상 더하기 / 본문에 질감 그림 깔기

### F 관측·중계 인포그래픽
- 유지할 것: 청백 바탕에 남색 기록판 / 숫자는 좁은 숫자 글꼴 / 구간 띠로 지금 위치를 보인다
- 바꿔도 되는 것: 구간 수 / 빨강으로 짚을 한 줄
- 피할 것: 한글에 숫자 글꼴 쓰기 / 감성적인 이야기 위주 발표

### G 어두운 콘셉트
- 유지할 것: 밤하늘 그림은 표지 · 흐름 · 간지 · 마무리에만 / 본문은 남색 단색 바탕 / 금빛은 한 곳
- 바꿔도 되는 것: 이어진 별(섹션)은 5개까지 / 강조할 칸
- 피할 것: 밝은 회의실 화면 / 빛 번짐 효과 더하기

### H 전통 공예·문양
- 유지할 것: 한지 바탕에 먹 명조 / 면마다 쌍변(굵은 선 + 가는 선) / 주홍은 인장처럼 한 곳
- 바꿔도 되는 것: 막새(섹션) 수는 5개까지 / 강조할 칸
- 피할 것: 그림자 · 둥근 모서리 / 문양을 새로 그려 넣기

### I 원과 반원
- 유지할 것: 청록 한 계열의 명도 다섯 단계 + 산호 한 곳 / 원 · 반원 · 사분원은 표지 · 목차 · 간지 · 맺음에만 / 카드 · 막대 · 번호도 둥근 모양
- 바꿔도 되는 것: 강조할 낱말이나 칸 / 칸 수와 배치
- 피할 것: 다른 색 계열 섞기 / 원을 본문 장식으로 흩어 놓기

### J 사선 띠
- 유지할 것: 먹 · 회색 한 계열 + 빨강 한 곳 / 모든 사선은 같은 각도(-24°) / 카드 모서리 · 막대 끝을 같은 각도로 자름
- 바꿔도 되는 것: 강조할 낱말이나 칸 / 칸 수와 배치
- 피할 것: 빨강을 두 곳 이상 / 각도가 다른 사선 섞기

### K 모듈 격자
- 유지할 것: 쪽빛 한 계열 + 겨자 한 칸 / 모서리는 모두 직각, 칸 크기 · 간격 일정 / 제목 강조는 겨자 형광펜 띠
- 바꿔도 되는 것: 채울 칸의 위치 / 칸 수와 배치
- 피할 것: 겨자를 글자색으로 쓰기(대비 부족) / 칸 크기 섞기

### L 점 격자
- 유지할 것: 자주 한 계열 + 금빛 점 하나 / 점은 120px 격자 교차점에만 / 명조 제목 · 가는 선
- 바꿔도 되는 것: 강조할 낱말이나 점 / 칸 수와 배치
- 피할 것: 점 · 선을 규칙 없이 잇기 / 금빛을 글자색으로 쓰기(대비 부족)

### M 스위스 그리드
- 유지할 것: 12칸 기둥 격자 위, 모든 글을 왼쪽 축에 / 그로테스크 한 서체(Pretendard)로 크기 · 굵기만 바꾸기 / 먹 · 회색 + 빨강 한 곳, 모서리 · 그림자 없음
- 바꿔도 되는 것: 강조할 낱말이나 수치 / 표지의 숫자(흰 종이)
- 피할 것: 가운데 정렬 / 서체를 하나 더 쓰기 / 빨강을 두 곳 이상에

## 완성 덱 (29벌)

표지 하나마다 10장: 원본 표지 + 본문 여덟 역할 + 마무리. 표지의 색 · 글꼴을 입혔고 배치는 "바탕" 스타일에서 빌렸다. 표지마다 구성 조합이 다르다.
적용하려면: 바탕 스타일의 적용 안내(`kit/{바탕}.md`)를 따르되 **`<link>` 주소만 아래 CSS로 바꾸고**, 상징 부품(표지 · 목차 · 마무리에 넣는 그림)은 넣지 않는다. 표지 장은 사용자의 제목으로 새로 쓴다(원본 표지 장표는 그대로 가져오지 않는다).

| 번호 | 이름 | 분위기 › 세부 | 표현 방식 | 바탕 | 10장 덱 | CSS | 상태 — 장치 또는 구성 조합 |
|---|---|---|---|---|---|---|---|
| #4 | 가온 야간편 탑승권 | 경쾌한 › 세련된 | 지면·인쇄물 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/4.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/4.css | **표지의 장치를 본문까지** — 분홍 항공사 띠 · 절취선과 보관용 쪽 · 한글+영문 필드 라벨 · 출발→경유→도착 여정 · 노란 강조 칸 · 리소 어긋남 · 빌린 본문 #118 #84 #120 |
| #7 | 블록 빌드 유아학교 | 경쾌한 › 귀여운 | 사진·오브젝트 | C | https://szxv7704-dot.github.io/design-reference-gallery/covers/7.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/7.css | **표지의 장치를 본문까지** — 과제 블록 핫바 · 과제 색 완성률 막대 · BUILD STAGE 두 색 칩 · 흰 알약 이름표 · '+ =' 등식 · 표지에서 떠낸 블록 그림 · 빌린 본문 #121 #85 #113 |
| #9 | 늘봄 퀘스트 일지 | 경쾌한 › 참여형 | 픽셀·게임 | A | https://szxv7704-dot.github.io/design-reference-gallery/covers/9.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/9.css | **표지의 장치를 본문까지** — 위 상태 바 · 아래 의뢰인 대화창(결론을 의뢰인의 말로) · 커서 놓인 퀘스트 목록 · 체크 목표 · 보상 슬롯 · 진행 단계 · 표지에서 떠낸 초상화와 아이콘 · 빌린 본문 #78 #92 #111 |
| #10 | 안개 걷는 영토도 | 경쾌한 › 참여형 | 픽셀·게임 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/10.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/10.css | **표지의 장치를 본문까지** — 양피지 제목 띠와 자원 표시 · 오른쪽 지역 진척 패널(단계 색 칸) · 아래 빨간 '!' 과제 알림 띠(결론) · 가지 않은 곳은 안개 · 단계가 오를 때마다 안개가 걷히는 미니맵 · 마무리에서 영토 전체가 드러나는 지도(표지 렌더러에서 떠낸 낱장, scripts/cover10_fog.js) · 빌린 본문 #51 #49 #114 |
| #11 | 디딤 타워 | 경쾌한 › 참여형 | 픽셀·게임 | A | https://szxv7704-dot.github.io/design-reference-gallery/covers/11.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/11.css | **표지의 장치를 본문까지** — 왼쪽 층 표시줄(B1~RF, 지금 층은 노란 칸)과 계단을 한 층씩 오르는 주인공 · 어두운 제목 띠 · 층 번호판 · 걸림돌→보물 짝 · 파티 칸 · 진척 칸 막대 · 표지에서 떠낸 탑 단면과 초상화 · 빌린 본문 #88 #55 #73 |
| #12 | 협력 항로 해도 | 경쾌한 › 참여형 | 픽셀·게임 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/12.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/12.css | **표지의 장치를 본문까지** — 해도 눈금 테두리(A~F · 1~4) · 두루마리 제목 · 순환 항로 구간 n/7 · 남색 이름표(섬 노랑 · 위험 분홍) · 항해 일지 · 좌표 달린 과제 상자 · 나침반 네 낱말 · 표지에서 떠낸 나침반과 배 · 빌린 본문 #86 #119 #48 |
| #17 | 두 개의 심 | 감성적인 › 다정한 | 재질·손맛 | E | https://szxv7704-dot.github.io/design-reference-gallery/covers/17.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/17.css | **표지의 장치를 본문까지** — 자간 넓은 청록 머리말 · 명조 제목 · 가는 나무색 줄과 부제 · 점 이름표(청록 · 황금 · 나무색) · 두 심이 하나의 띠로 · 해마다 넓어지는 겹 · 표지에서 떠낸 나무 단면 · 빌린 본문 #53 #79 #97 |
| #18 | 함께 도는 궤도 | 몰입감 있는 › 기대감 | 빛·하늘 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/18.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/18.css | **표지의 장치를 본문까지** — 왼쪽 하늘 면 + 오른쪽 흰 면의 좌우 분할 · 고정폭 파란 머리말 · 명조 제목과 파란 부제 · 행성 아이콘 범례 줄 · 서로 다른 주기의 궤도 줄 · 표지에서 떠낸 행성 아이콘 · 빌린 본문 #57 #94 #61 |
| #19 | 화이트 단지 모형 | 단정한 › 체계적 | 사진·오브젝트 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/19.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/19.css | **표지의 장치를 본문까지** — 번호 단추 조작 목록(고른 곳만 주황) · 경로 머리말 · 설명 카드와 고정폭 규격 칩 · 흰색 = 기존, 주황 = 계획 · 표지에서 공간별로 떠낸 모형 · 빌린 본문 #80 #54 #47 |
| #20 | 예산집행 레이스 | 경쾌한 › 힘찬 | 지도·도표 | F | https://szxv7704-dot.github.io/design-reference-gallery/covers/20.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/20.css | **표지의 장치를 본문까지** — 흰 머리 띠(파란 굵은 머리말 · 아주 굵은 제목 · 빨간 결론) · 장 아래 잔디 · 경계석 · 트랙 띠 · 트랙 부품(레인 번호 · 노란 눈금 · 흰 결승선 = 목표 집행률 · 누계만큼 달린 빛 · 미달은 목표선 앞에 멈춘 빛과 빨간 빗금 · %p · 통과일 도장 · 남색 눈금 띠) · 남색 기록판(통과 순위 · 레인 색 번호 칩 · 미달 빨강) · 장이 열리면 빛이 출발선에서 달려 나감 · 빌린 본문 #41 #50 #80 |
| #24 | 같은 사물, 아이의 눈 | 경쾌한 › 귀여운 | 사진·오브젝트 | C | https://szxv7704-dot.github.io/design-reference-gallery/covers/24.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/24.css | **표지의 장치를 본문까지** — 가운데 세로선과 손잡이 · 왼쪽 '알기 전 · 어른의 눈'(회청색) / 오른쪽 '알고 난 후 · 아이의 눈'(주황) · 같은 것을 좌우에 나란히 · 표지에서 전 · 후로 떠낸 사물 여섯 쌍 · 빌린 본문 #83 #76 #112 |
| #25 | 늘봄 수요 일기도 | 단정한 › 신뢰감 | 지도·도표 | F | https://szxv7704-dot.github.io/design-reference-gallery/covers/25.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/25.css | **표지의 장치를 본문까지** — 일기도 머리띠(제n호 · 도면 이름 · 분석 시각) · 시간대 토글(아침 · 오후 · 저녁) · 6단 수요 눈금 색 · 파란 H(거점)와 빨간 L(과밀 · 공백) · 학교 관측소 줄 · 표지에서 시간대별로 떠낸 지도 · 빌린 본문 #72 #50 #89 |
| #26 | 손 닿는 구명튜브 | 경쾌한 › 세련된 | 사진·오브젝트 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/26.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/26.css | **표지의 장치를 본문까지** — 박물관 도판 형식(위 가는 줄 · 자간 넓은 기관명 · FIG. 번호) · 아주 굵은 남색 제목과 짧은 주황 줄 · 제원 캡션(항목 + 고정폭 값) · 네 고정점 = 과제 넷 · 표지에서 떠낸 구명튜브 · 빌린 본문 #115 #56 #93 |
| #27 | 일요판 1면 약속 | 단정한 › 공식적 | 지면·인쇄물 | D | https://szxv7704-dot.github.io/design-reference-gallery/covers/27.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/27.css | **표지의 장치를 본문까지** — 날짜 띠와 호 · 면 · 제호 '배움일요' · 굵고 가는 이중 괘선 · 12단 눈금 · 남색 작은 라벨과 큰 명조 헤드라인 · 세로 괘선으로 나눈 단 · 오른쪽 짧은 라벨 단 · 빌린 본문 #77 #87 #85 |
| #28 | 기준음 A440 | 단정한 › 체계적 | 사진·오브젝트 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/28.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/28.css | **표지의 장치를 본문까지** — 고정폭 머리말 'A4 = 440 Hz —— …' · 네 직군의 색 점과 네 줄 · 오른쪽 끝에서 하나로 모이는 남색 칸 · 파란 부제 · 표지에서 떠낸 소리굽쇠와 파형 · 빌린 본문 #22 #41 #121 |
| #29 | 회전 레일 | 경쾌한 › 귀여운 | 사진·오브젝트 | C | https://szxv7704-dot.github.io/design-reference-gallery/covers/29.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/29.css | **표지의 장치를 본문까지** — 시간 상자(가는 줄 사이 고정폭 시간) · 접시 테 색 고리 = 활동(놀이 초록 · 간식 주황 · 쉼 파랑 · 특성화 빨강) · 시간 칸이 이어진 하루 레일 · 고리 달린 차림표 · 표지에서 떠낸 접시와 레일 · 빌린 본문 #115 #79 #112 |
| #30 | 꺼지지 않는 창구 | 몰입감 있는 › 기대감 | 빛·하늘 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/30.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/30.css | **표지의 장치를 본문까지** — 밤의 벽(어두운 바탕) · 얇은 글자와 분홍 네온 강조 · 줄에 매달린 약속 간판 셋(지금 것만 켜짐: 하늘 · 분홍 · 호박색) · 유리관 윤곽 상자 · 켜진 것은 하나 · 빌린 본문 #83 #76 #113 |
| #31 | 한 칸씩 켜지는 돔 | 감성적인 › 감동 | 사진·오브젝트 | F | https://szxv7704-dot.github.io/design-reference-gallery/covers/31.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/31.css | **표지의 장치를 본문까지** — 왼쪽 흰 면 + 오른쪽 돔 사진의 좌우 분할 · 굵은 남색 줄 아래 참여 숫자판(장마다 숫자가 오름) · 금빛으로 켜지는 삼각 칸 · 주황 강조 한 곳 · 표지에서 단계별로 떠낸 돔 사진 · 빌린 본문 #111 #50 #84 |
| #32 | 재생지 콜라주 | 감성적인 › 다정한 | 재질·손맛 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/32.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/32.css | **표지의 장치를 본문까지** — 종이 조각(흰 찢긴 테 · 조금씩 다른 기울기) · 크라프트 꼬리표 머리말 · 초록 종이 위 흰 제목 · 영역마다 다른 종이 색 · 면적이 곧 비중인 조각 · 영수증식 점선 목록 · 빌린 본문 #120 #88 #118 |
| #37 | 분광 프리즘 | 단정한 › 체계적 | 사진·오브젝트 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/37.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/37.css | **표지의 장치를 본문까지** — 자간 넓은 고정폭 머리말 · 광학대 눈금자와 빨간 위치 표시(장마다 옮겨 감) · 하나 → 다섯 갈래 · 다섯 색 띠(의료 빨강 · 요양 노랑 · 주거 초록 · 식사 파랑 · 마음돌봄 보라) · 표지에서 떠낸 프리즘 · 빌린 본문 #97 #61 #73 |
| #38 | 열섬 육각 지형 | 단정한 › 신뢰감 | 지도·도표 | F | https://szxv7704-dot.github.io/design-reference-gallery/covers/38.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/38.css | **표지의 장치를 본문까지** — 고정폭 머리말(청록 기관명 · 절 번호) · 굵은 제목과 청록 숫자 · 검은 단계 칩 'n/4 · …' · 열섬 육각 지형(고위험인데 쉼터가 먼 칸은 솟는다, 표지 렌더러에서 단계마다 떠낸 SVG) · 오른쪽 세로줄 패널(물음 · 큰 숫자 · 현행 / 6곳 이전 / 4곳 신설 비교 막대 · 범례) · 쉼터 점과 도보 5분 원 · 옮긴 자리 점선 호 · ◆ 신설 · 고정폭 '1칸 ≈ 300m' · 빌린 본문 #72 #51 #89 |
| #39 | 전술 자석 보드 | 몰입감 있는 › 긴장감 | 지도·도표 | C | https://szxv7704-dot.github.io/design-reference-gallery/covers/39.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/39.css | **표지의 장치를 본문까지** — 화이트 전술판(회색 테 · 검은 모서리 받침 · 흐린 경기장 선) · 압정 두 개로 붙인 흰 카드 = 결론 · 번호 자석(골키퍼 금색) · 상황실 검은 네모 C · 마커 손글씨(빨강 상대 · 파랑 우리) · 대형 '1 · 4 · 3 · 3' 손글씨 줄 · 표지에서 떠낸 비구름과 감독석 · 빌린 본문 #87 #49 #56 |
| #58 | 처마 끝 수막새 | 단정한 › 정중한 | 전통·문양 | H | https://szxv7704-dot.github.io/design-reference-gallery/covers/58.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/58.css | **표지의 장치를 본문까지** — 자간 넓은 명조 머리말과 큰 명조 제목 · 짧은 먹 줄 · 지시선 끝 점과 해설(굵은 이름 + 흐린 설명) · 흰 테 원형 확대창 · 처마 끝선 · 주홍 인장 하나(유일한 강조) · 기와 네 장으로 잇는 4단계 · 표지에서 떠낸 처마 사진과 수막새 · 빌린 본문 #81 #95 #54 |
| #59 | 범 내려온다 | 경쾌한 › 힘찬 | 전통·문양 | C | https://szxv7704-dot.github.io/design-reference-gallery/covers/59.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/59.css | **표지의 장치를 본문까지** — 한지빛 바탕 · 큰 붓글씨 결론 · 자간 넓은 작은 명조 머리말 · 아래 출처 두 줄 · 먹 붓선 칸 · 장마다 자세가 바뀌며 다가오는 범(원화의 자세 12컷) · 옅은 산수 배경 · 빌린 본문 #81 #119 #93 |
| #71 | 미래교육 설계도 | 단정한 › 체계적 | 지도·도표 | F | https://szxv7704-dot.github.io/design-reference-gallery/covers/71.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/71.css | **표지의 장치를 본문까지** — 청사진 바탕과 격자 · 모서리 십자와 가는 테 · 도면 표제란(PROJECT · DRAWING · STATUS · 번호) · 영문 고정폭 머리말 · 큰 주황 층 번호 · 층 표시줄(지금 층에 주황 점) · 빨간 펜 손그림 · 표지 원화의 층별 청사진 · 빌린 본문 #114 #57 |
| #74 | 별을 잇다 | 몰입감 있는 › 장엄한 | 빛·하늘 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/74.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/74.css | **표지의 장치를 본문까지** — 밤하늘 · '○○ EDUCATION'과 짧은 금빛 줄 · 얇은 명조 결론 · 영문 학명 · 아래 '별을 잇다'와 다섯 별자리 메뉴(지금 별자리에 금빛 밑줄) · 별자리 = 사업, 별 = 세부과제(번호로 맞춤) · 표지 원화의 별자리 확대판 · 빌린 본문 #86 #93 |
| #96 | 익숙함에 틈을 내다 | 경쾌한 › 세련된 | 지면·인쇄물 | D | https://szxv7704-dot.github.io/design-reference-gallery/covers/96.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/96.css | **표지의 장치를 본문까지** — 미색 종이 · 위 기관 줄과 가는 선 · 아주 큰 바탕체 결론 · 두 번째 크기 부제와 밑줄 · 작은 카피 · 종이가 찢겨 열린 틈(장마다 조금씩 더 열림)과 그 너머 하늘 · 주황 계단 = 다음 단계 · 표지 원화의 틈 사진 · 빌린 본문 #53 #76 #47 |
| #106 | 새로운 일상이 도착했습니다 | 경쾌한 › 참여형 | 사진·오브젝트 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/106.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/106.css | **표지의 장치를 본문까지** — 고정폭 'DELIVERED · …' 줄 · 주황 테이프 띠(화살표 + OPEN NEW POSSIBILITIES) · 송장 라벨(바코드 · 보내는 분 · 받는 분 · 물품명 · NXT 번호 · 주황 도장) · 위 테두리 주황인 꺼낸 카드 세 장 · 표지 원화의 택배 상자 · 빌린 본문 #87 #76 #73 |
| #109 | 피사체는 그대로, 시선은 새로 | 경쾌한 › 세련된 | 사진·오브젝트 | B | https://szxv7704-dot.github.io/design-reference-gallery/covers/109.html | https://szxv7704-dot.github.io/design-reference-gallery/covers/109.css | **표지의 장치를 본문까지** — 전시 포스터 틀(위 가는 줄 'NEW WAYS OF SEEING ··· EXHIBITION / 0n', 아래 질문과 'PERSPECTIVE / ANALOG STUDY') · 아주 굵은 고딕 결론 · 렌즈 조각 줄(장마다 하나씩 끼워짐) · 빨간 뷰파인더 꺾쇠 · 표지 원화의 렌즈 조각과 고양이 · 카메라 사진 · 빌린 본문 #53 #94 |

직접 만든 덱(바탕 스타일 없음, 페이지에서 코드 복사): #122 분필로 쓰는 칠판(감성적인 › 다정한 · 재질·손맛) https://szxv7704-dot.github.io/design-reference-gallery/refs/122.html / #142 현장 사진 기록(단정한 › 신뢰감 · 사진·오브젝트) https://szxv7704-dot.github.io/design-reference-gallery/refs/142.html

## 표지+본문 (8쌍, 선과 글자)

그림 · 사진 없이 선과 글자만으로 정돈하고 시선을 모은 장표. 단정한 분위기의 세부 분위기(정중한 · 신뢰감 · 약간 귀여운 · 재밌는)마다 두 쌍. 색은 바탕 + 글자색 + 포인트 1색, 포인트는 한 장에 한 곳. 사용자가 세부 분위기로 말하면("정중하게", "신뢰감 있게", "약간 귀엽게", "재밌게") 여기서 고른다. 자세한 목록: https://szxv7704-dot.github.io/design-reference-gallery/catalog/linetype.md

| 번호 | 이름 | 세부 분위기 | 가져갈 장치 | 코드(표지 · 본문은 ?v=body) |
|---|---|---|---|---|
| #123 | 모시는 글 겹괘선 | 단정한 › 정중한 | 겹괘선 액자 + 가운데 맞춤 명조, 식순은 점선 이음줄로 시각과 담당을 잇는다 | https://szxv7704-dot.github.io/design-reference-gallery/light/123.html |
| #124 | 세로로 쓴 인사 | 단정한 › 정중한 | 세로 글줄 + 세로 괘선으로 편지처럼, 본문은 같은 괘선을 칸막이로 숫자 셋 | https://szxv7704-dot.github.io/design-reference-gallery/light/124.html |
| #125 | 기준선에 선 숫자 | 단정한 › 신뢰감 | 굵은 기준선 하나 + 눈금, 결과 숫자는 선 위에 서고 근거는 번호 줄로 | https://szxv7704-dot.github.io/design-reference-gallery/light/125.html |
| #126 | 각주 달린 보고 | 단정한 › 신뢰감 | 여백 세로줄 + 위첨자 번호 + 각주 줄로 '근거가 붙은 보고'를 생김새로 보여 준다 | https://szxv7704-dot.github.io/design-reference-gallery/light/126.html |
| #127 | 둥근 밑줄 | 단정한 › 약간 귀여운 | 끝이 둥근 굵은 밑줄 하나 + 둥근 글꼴, 본문은 둥근 선 네 칸에 같은 밑줄 한 번 | https://szxv7704-dot.github.io/design-reference-gallery/light/127.html |
| #128 | 공책 줄 위의 크기 놀이 | 단정한 › 약간 귀여운 | 네 줄 공책 선 위에 작은 글자와 큰 글자를 나란히 — 크기 대비가 곧 내용 | https://szxv7704-dot.github.io/design-reference-gallery/light/128.html |
| #129 | 괄호와 취소선 | 단정한 › 재밌는 | 화면 높이의 가는 괄호 + 혼잣말 같은 '(진짜로)', 본문은 취소선으로 줄일 것을 긋는다 | https://szxv7704-dot.github.io/design-reference-gallery/light/129.html |
| #130 | 가로세로 낱말 | 단정한 › 재밌는 | 네모 칸 선 + 글자로 낱말 퍼즐, 본문은 가로 · 세로 열쇠로 풀이 | https://szxv7704-dot.github.io/design-reference-gallery/light/130.html |

## 표지 (8개, 첫 장만)

주제가 아니라 분위기로 고르는 발표 첫 장. 어떤 업무 주제에도 쓰고, 뒤 본문은 공용 본문에 이 표지의 색 · 글꼴을 입힌다(https://szxv7704-dot.github.io/design-reference-gallery/deck.html?cover=번호). 사용자가 분위기로 말하면("공식적으로", "잡지처럼", "다정하게", "힘차게", "영화처럼", "기대감 있게", "참여형으로", "체계적으로") 여기서 고른다. 자세한 목록: https://szxv7704-dot.github.io/design-reference-gallery/catalog/moodcover.md

| 번호 | 이름 | 분위기 | 가져갈 장치 | 코드 |
|---|---|---|---|---|
| #134 | 결재 보고서 | 단정한 › 공식적 | 결재란 + 위아래 두 줄 괘선 + 가운데 명조 제목. 등장은 도장이 담당 → 팀장 → 과장 순으로 찍힘 | https://szxv7704-dot.github.io/design-reference-gallery/light/134.html |
| #141 | 서류철 인덱스 | 단정한 › 체계적 | 책상 위 마닐라 서류철 + 위로 솟은 탭 넷(지금 다룰 탭만 코랄) + 흰 이름표와 클립. 등장은 탭이 왼쪽부터 하나씩 솟아오름 | https://szxv7704-dot.github.io/design-reference-gallery/light/141.html |
| #135 | 잡지 표지 | 경쾌한 › 세련된 | 화면 폭을 채우는 제호 + 왼쪽 표지 기사 줄 + 오른쪽 사진 자리 + 아래 큰 제목. 등장은 제호가 위에서 떨어짐 | https://szxv7704-dot.github.io/design-reference-gallery/light/135.html |
| #137 | 스티커 브루탈 | 경쾌한 › 힘찬 | 흰 상자 제목(-2° 기울임) + 분홍 원 스티커 + 흰 띠 스티커, 모두 검정 테두리와 번지지 않는 그림자. 등장은 스티커가 '탁' 붙음 | https://szxv7704-dot.github.io/design-reference-gallery/light/137.html |
| #140 | 포스트잇 벽 | 경쾌한 › 참여형 | 알루미늄 테 화이트보드 + 굵은 제목 + 네 색 포스트잇 여섯 장(저마다 기울기) + 파란 마커 동그라미와 '이것부터!'. 등장은 메모가 한 장씩 펄럭이며 붙음 | https://szxv7704-dot.github.io/design-reference-gallery/light/140.html |
| #136 | 수채 번짐 | 감성적인 › 다정한 | 오른쪽에 번진 물감 원 다섯 + 왼쪽 손글씨 두 줄 제목 + 짧은 선과 부제. 등장은 물감 방울이 하나씩 퍼짐 | https://szxv7704-dot.github.io/design-reference-gallery/light/136.html |
| #138 | 영화 포스터 | 감성적인 › 감동 | 레터박스 + 노을 지평선 실루엣 + 넓게 벌린 명조 제목 + 크레디트 블록. 등장은 암전에서 밝아지며 제목 글자가 모임 | https://szxv7704-dot.github.io/design-reference-gallery/light/138.html |
| #139 | 스포트라이트 무대 | 몰입감 있는 › 기대감 | 양옆 막 + 위 주름 장식 + 둥근 무대 바닥 + 위에서 내려오는 빛기둥. 등장은 조명이 무대를 훑다가 제목 위에 멈춤 | https://szxv7704-dot.github.io/design-reference-gallery/light/139.html |

## 와우 포인트 (37가지, 기법 하나 = 덱 하나)

발표 연출 기법. 덱마다 3장(표지 · 크게 보기 · 쓰는 법). 한 발표에 한두 번만 쓴다.

| 번호 | 기법 | 묶음 | 한 줄 | 이럴 때 | 쓰는 곳 | 덱 |
|---|---|---|---|---|---|---|
| 01 | 리빌 | 드러내기·이동 | 가려 둔 만큼, 열릴 때 커진다. | "다음 단계로 넘어갑니다" / "새로 시작합니다" | 표지, 슬로건 공개, 새 출발 선언 | https://szxv7704-dot.github.io/design-reference-gallery/wow/01.html |
| 02 | 점진적 공개 | 드러내기·이동 | 청중이 발표자 속도로 읽게 된다. | "구조가 복잡하지만 따라오세요" | 비전 체계도, 단계 절차, 복잡한 구조 | https://szxv7704-dot.github.io/design-reference-gallery/wow/02.html |
| 03 | 줌 인 | 드러내기·이동 | 지도를 먼저 쥐여 주고 한 곳으로 데려간다. | "구조가 복잡하지만 따라오세요" / "궁금하신 곳부터 보여 드립니다" | 공간·시설 계획, 세부 과제 설명 | https://szxv7704-dot.github.io/design-reference-gallery/wow/03.html |
| 04 | 허브 이동 | 드러내기·이동 | 고른 곳으로 들어갔다 나온다. 질문에 바로 답한다. | "궁금하신 곳부터 보여 드립니다" | 업무보고, 질의응답이 많은 자리 | https://szxv7704-dot.github.io/design-reference-gallery/wow/04.html |
| 05 | 비포/애프터 | 대비·전환 | 구도가 같으면 눈은 바뀐 곳만 본다. | "이만큼 바뀝니다" | 현행 대비 개선, 공간·환경 개선, 서식 간소화 | https://szxv7704-dot.github.io/design-reference-gallery/wow/05.html |
| 06 | 연속 변형 | 대비·전환 | 같은 도형이 모양만 바꿔 '같은 돈'임을 증명한다. | "이만큼 바뀝니다" | 예산 재분할, 구성비 변화, 조직 개편 | https://szxv7704-dot.github.io/design-reference-gallery/wow/06.html |
| 07 | 수미상관 | 대비·전환 | 첫 장면으로 돌아오면 이야기가 닫힌다. | "해마다 돌며 나아집니다" | 순환·환류 체계, 덱의 마지막 장 | https://szxv7704-dot.github.io/design-reference-gallery/wow/07.html |
| 08 | 큰 숫자 하나 | 숫자 체감 | 하나만 크게. 나머지는 조연으로 물린다. | "이 숫자가 심각합니다" / "이게 결론입니다" | 핵심 현황, 결론 장표 | https://szxv7704-dot.github.io/design-reference-gallery/wow/08.html |
| 09 | 단위 차트 | 숫자 체감 | 41%를 '100칸 중 41칸'으로 바꿔 몸으로 느끼게. | "이 숫자가 심각합니다" | 비율, 발생률, 참여율 | https://szxv7704-dot.github.io/design-reference-gallery/wow/09.html |
| 10 | 카운트업 | 숫자 체감 | 올라가는 동안 긴장이 쌓이고, 멈출 때 터진다. | "목표에 닿았습니다(닿을 겁니다)" | 참여 인원, 목표 달성, 누적 성과 | https://szxv7704-dot.github.io/design-reference-gallery/wow/10.html |
| 11 | 데이터 레이스 | 숫자 체감 | 순위가 뒤집히는 순간이 곧 드라마다. | "순위·흐름이 뒤집혔습니다" | 연도별 추이, 기관·지역 순위 변화 | https://szxv7704-dot.github.io/design-reference-gallery/wow/11.html |
| 12 | 시각 은유 | 은유·세계관 | 추상적인 정책이 사물 하나로 한 번에 이해된다. | "여럿이 함께 만듭니다" | 표지, 비전, 추진 체계 | https://szxv7704-dot.github.io/design-reference-gallery/wow/12.html |
| 13 | 생활 서식 빌려 오기 | 은유·세계관 | 익숙한 틀을 엉뚱한 자리에 두면 눈이 멈춘다. | "딱딱한 내용, 친근하게 풀어 봅니다" | 표지, 홍보물, 연수 안내 | https://szxv7704-dot.github.io/design-reference-gallery/wow/13.html |
| 14 | 게임화 | 은유·세계관 | 다년 계획을 레벨처럼 '깨 나가는' 이야기로. | "목표에 닿았습니다(닿을 겁니다)" | 다년 계획, 단계별 확대, 학생·연수 대상 | https://szxv7704-dot.github.io/design-reference-gallery/wow/14.html |
| 15 | 물리 모션 | 은유·세계관 | 무게와 충돌이 '진짜 같다'는 실감을 준다. | "여럿이 함께 만듭니다" | 분류, 선후 관계, 결합 구조 | https://szxv7704-dot.github.io/design-reference-gallery/wow/15.html |
| 16 | 키네틱 타이포 | 감각·형식 | 움직임이 낱말의 뜻을 닮으면, 그림 없이 글자만으로 장면이 된다. | "새로 시작합니다" | 제목, 슬로건, 간지 | https://szxv7704-dot.github.io/design-reference-gallery/wow/16.html |
| 17 | 재질·질감 | 감각·형식 | 매끈한 화면 사이에서 만질 수 있을 것 같은 장면. | "딱딱한 내용, 친근하게 풀어 봅니다" | 친환경, 지역·문화, 아동 대상 | https://szxv7704-dot.github.io/design-reference-gallery/wow/17.html |
| 18 | 3D·깊이 | 감각·형식 | 평면 장표들 사이에서 깊이 하나가 튀어 오른다. | "해마다 돌며 나아집니다" | 누적 지원, 층위 구조, 지형·분포 | https://szxv7704-dot.github.io/design-reference-gallery/wow/18.html |
| 19 | 극단적 여백 | 감각·형식 | 남은 하나에 시선이 전부 모인다. | "새로 시작합니다" | 표지, 간지, 결론 한 문장 | https://szxv7704-dot.github.io/design-reference-gallery/wow/19.html |
| 20 | 팡! 터뜨리기 | 소리가 보이는 모션 | 터지는 순간 화면이 축제가 된다. | "목표에 닿았습니다(닿을 겁니다)" | 목표 달성, 개막, 마무리 장 | https://szxv7704-dot.github.io/design-reference-gallery/wow/20.html |
| 21 | 칙칙폭폭 지나가기 | 소리가 보이는 모션 | 입체 글자 하나하나가 객차가 되어 들어와 멈추며 읽힌다. | "다음 단계로 넘어갑니다" | 연도별 일정, 단계 전환, 슬로건 공개 | https://szxv7704-dot.github.io/design-reference-gallery/wow/21.html |
| 22 | 또롱또롱 떨어지기 | 소리가 보이는 모션 | 같은 박자로 하나씩 생겨 개수와 순서가 몸에 남는다. | "구조가 복잡하지만 따라오세요" | 과제 목록, 절차 단계, 핵심어 나열 | https://szxv7704-dot.github.io/design-reference-gallery/wow/22.html |
| 23 | 쿵! 내려앉기 | 소리가 보이는 모션 | 무거운 착지와 흔들림이 '이게 결론'이라고 알린다. | "이게 결론입니다" | 결론 한 문장, 핵심 숫자 | https://szxv7704-dot.github.io/design-reference-gallery/wow/23.html |
| 24 | 타이포 조립 | 소리가 보이는 모션 | "무슨 글자지?" 하다가 한순간 맞춰지며 "아!" 하게 된다. | "새로 시작합니다" | 표지 제목, 연도·슬로건 공개, 간지 | https://szxv7704-dot.github.io/design-reference-gallery/wow/24.html |
| 25 | 흐름 띠 | 흐름·시선 | 돈이 실제로 흘러가 쌓이는 걸 보면, 어디에 얼마가 가는지 몸으로 안다. | "돈 · 사람이 어디로 가는지 보세요" | 예산 편성, 인력 배치, 졸업 후 진로 | https://szxv7704-dot.github.io/design-reference-gallery/wow/25.html |
| 26 | 점 다시 모으기 | 흐름·시선 | 섞여 있던 점이 무리로 갈라지는 순간 비율이 보인다. | "돈 · 사람이 어디로 가는지 보세요" | 대상 · 학교급 분포, 설문 응답 나누기 | https://szxv7704-dot.github.io/design-reference-gallery/wow/26.html |
| 27 | 시선 넘기기 | 흐름·시선 | 지금 말하는 항목만 밝다. 청중이 길을 잃지 않는다. | "구조가 복잡하지만 따라오세요" | 추진 과제 차례 설명, 목차 진행 | https://szxv7704-dot.github.io/design-reference-gallery/wow/27.html |
| 28 | 한 바퀴 돌기 | 흐름·시선 | 시계가 한 바퀴 돌면 '1년 동안'이 몸으로 느껴진다. | "해마다 돌며 나아집니다" | 연간 추진 경과, 한 해 성과 돌아보기, 학사 일정 | https://szxv7704-dot.github.io/design-reference-gallery/wow/28.html |
| 29 | 출발판 넘김 | 표시·뒤집기 | 숫자판이 넘어가는 소리가 들리는 듯해 '바뀌었다'가 남는다. | "이만큼 바뀝니다" | 기간 · 건수 단축, 새 일정 공개, 결과 발표 | https://szxv7704-dot.github.io/design-reference-gallery/wow/29.html |
| 31 | 카드 뒤집기 | 표시·뒤집기 | 답을 먼저 짐작해 본 사람은 그 답을 오래 기억한다. | "바로 이 숫자입니다" · "짐작해 보세요" | 퀴즈, 오해와 사실, 예상과 실제 | https://szxv7704-dot.github.io/design-reference-gallery/wow/31.html |
| 32 | 줌 스루 | 장면 잇기 | 글자 하나가 문이 되어, 이야기가 끊기지 않고 이어진다. | "다음 단계로 넘어갑니다" | 마무리 → 다음 행동, 표지 → 본론 | https://szxv7704-dot.github.io/design-reference-gallery/wow/32.html |
| 33 | 사선 패널 교체 | 장면 잇기 | 같은 틀에서 판만 쓸려 가니, 여럿을 차례로 보여도 어수선하지 않다. | "여럿을 차례로 소개합니다" | 담당 · 기관 소개, 사례 차례로 보이기 | https://szxv7704-dot.github.io/design-reference-gallery/wow/33.html |
| 35 | 카드 더미 펼치기 | 장면 잇기 | 흩어진 것이 한 묶음이 되었다가 펼쳐지면, '여럿이 한 이야기'라는 게 보인다. | "여럿을 차례로 소개합니다" | 우수 사례 여러 건, 참여 학교 · 기관 소개 | https://szxv7704-dot.github.io/design-reference-gallery/wow/35.html |
| 36 | 도형 쌓기 | 형태·렌즈 | 작은 조각이 모여 하나가 되는 걸 보면, 계획이 '여럿을 묶은 것'으로 읽힌다. | "여럿이 함께 만듭니다" | 표지, 여러 과제가 한 계획이 될 때 | https://szxv7704-dot.github.io/design-reference-gallery/wow/36.html |
| 37 | 회전 글자 막대 | 형태·렌즈 | 같은 자리에서 막대가 돌아 다른 면이 나오니, 무엇이 바뀌었는지 짝으로 보인다. | "이만큼 바뀝니다" | 연도 · 슬로건 공개, 전 → 후 문구 두세 줄 | https://szxv7704-dot.github.io/design-reference-gallery/wow/37.html |
| 38 | 렌즈 속 장면 | 형태·렌즈 | 겉으로 보던 낱말을 렌즈로 들여다보면, 그 안의 사람 · 숫자가 보인다. | "바로 이 숫자입니다" · "짐작해 보세요" | 핵심어 하나에 뜻 입히기, 정책 이름 뒤의 대상 보여 주기 | https://szxv7704-dot.github.io/design-reference-gallery/wow/38.html |
| 39 | 뒷장 행렬 | 장면 잇기 | 발표 전체가 첫 장에서 한 줄로 지나가니, 오늘 볼 흐름과 분량이 먼저 보인다. | "다음 단계로 넘어갑니다" | 덱을 다 만든 뒤 표지에 · 연수 · 업무 보고 · 행사 첫 장 | https://szxv7704-dot.github.io/design-reference-gallery/wow/39.html |

- **39 뒷장 행렬은 덱을 다 만든 뒤 한 줄로 넣는다**: HTML 덱 맨 끝(`</body>` 앞)에 `<script src="https://szxv7704-dot.github.io/design-reference-gallery/wow/parade.js"></script>`. 덱 안의 장을 그대로 떠서 쓰므로 덱을 고쳐도 다시 할 일이 없다. 설정은 script 태그에 `data-dir="up"`(올라오기) · `data-count`(줄에 세울 장 수, 기본 8) · `data-title`(솟아오를 표지 제목 선택자, 기본 h1). 덱 엔진은 건드리지 않고 끝에서 → 키를 보낸다(`window.DECK` 이 있으면 `DECK.next()`). 보기: https://szxv7704-dot.github.io/design-reference-gallery/wow/parade.html

## 제목 글자 스타일 (27가지)

표지 제목 글자 처리. 사용자가 "네온 사인으로", "블랙레터 느낌" 처럼 이름으로 말하면 이 표의 만드는 법을 따른다. 견본(사람용): https://szxv7704-dot.github.io/design-reference-gallery/type.html · 견본 코드: https://szxv7704-dot.github.io/design-reference-gallery/type/type.css · https://szxv7704-dot.github.io/design-reference-gallery/type/type.js
글꼴은 저장소 `fonts/`의 OFL 글꼴. 아르데코 · 블랙레터는 맞는 한글 글꼴이 없어 자모를 SVG로 그린 것이라 견본은 "가나다"뿐이다 — 다른 제목에 쓰려면 같은 방법(굵은 면 + 가는 선 / 45° 펜촉 평행사변형)으로 그 글자의 자모를 새로 그린다.

| 스타일 | 영문 | 알아보는 법 | 만드는 법 | 어울리는 자리 | 글꼴 | 견본 |
|---|---|---|---|---|---|---|
| 애시드 그래픽 | Acid graphic | 검은 바탕에 형광 초록, 녹아 일렁이는 굵은 글자 | 굵은 고딕 + SVG 왜곡 필터(feTurbulence · feDisplacementMap) + 형광 번짐(drop-shadow) | 실험 · 도전 · 청소년 행사 표지 | Black Han Sans | https://szxv7704-dot.github.io/design-reference-gallery/type.html#acid |
| 글리치 | Glitch | 빨강 · 청록 두 겹이 어긋나며 끊기는 화면 오류 | 같은 글자 두 겹(::before · ::after)을 좌우로 밀고 가로 띠로 잘라(clip-path) 번갈아 보이기 | 디지털 전환 · AI · 정보 보안 | Black Han Sans | https://szxv7704-dot.github.io/design-reference-gallery/type.html#glitch |
| 인플레이트 3D | Inflated 3D | 풍선처럼 빵빵하게 부푼 말랑한 글자 | 둥글고 굵은 서체 + 위는 밝고 아래는 진한 그라데이션(background-clip:text) + 아래 그림자 | 유아 · 놀이 · 축제 | Bagel Fat One | https://szxv7704-dot.github.io/design-reference-gallery/type.html#inflate |
| 바우하우스 | Bauhaus | 빨강 원 · 파랑 네모 · 노랑 세모와 굵은 선 위의 글자 | 기본 도형 셋을 글자 뒤에 겹쳐 놓고 굵은 가로선 하나 | 기초 · 설계 · 구조를 말하는 발표 | Do Hyeon | https://szxv7704-dot.github.io/design-reference-gallery/type.html#bauhaus |
| 아르데코 | Art deco | 굵은 기둥과 머리카락 같은 선의 대비, 금색 햇살 | 자모를 굵은 면과 가는 선으로 나눠 그리고(SVG) 끝에 마름모, 굵은 면 속에 가는 선 한 줄, 바탕에 방사선 | 기념식 · 시상 · 개교 기념 | 자모 직접 그림 (가나다 전용) | https://szxv7704-dot.github.io/design-reference-gallery/type.html#deco |
| 아웃라인 | Outline | 속을 비운 테두리 글자를 겹겹이, 마지막 줄만 채움 | 테두리만 남긴 글자(-webkit-text-stroke)를 세 줄 반복하고 장평을 줄임 | 반복 · 강조 · 구호 | Black Han Sans | https://szxv7704-dot.github.io/design-reference-gallery/type.html#outline |
| 모노스페이스 | Monospace | 터미널 창, 같은 폭 글자와 깜빡이는 커서 | 고정폭 서체 + 창 점 셋 + 명령 줄 + 블록 커서 깜빡임 | 디지털 · 코딩 · 업무 자동화 연수 | Nanum Gothic Coding | https://szxv7704-dot.github.io/design-reference-gallery/type.html#mono |
| 핸드레터링 | Hand lettering | 손으로 쓴 획에 밑줄 한 번 휙 | 손글씨 서체를 살짝 기울이고, 붓 획 밑줄(SVG 곡선) · 작은 하트 | 감사 · 소감 · 학부모 대상 | Nanum Pen Script | https://szxv7704-dot.github.io/design-reference-gallery/type.html#hand |
| 미니멀 | Minimal | 가늘게, 넓게 띄우고, 장식은 선 하나 | 가는 굵기 + 큰 자간 + 짧은 가로선, 색은 무채색 | 차분한 보고 · 비전 · 철학 | IBM Plex Sans KR 300 | https://szxv7704-dot.github.io/design-reference-gallery/type.html#minimal |
| 브루탈리즘 | Brutalism | 굵은 글자를 화면 밖까지 꽉 채우기 | 아주 큰 글자 두 겹을 화면 가장자리에서 잘리게 놓고, 작은 고정폭 메모 | 강한 문제 제기 · 캠페인 | Black Han Sans | https://szxv7704-dot.github.io/design-reference-gallery/type.html#brutal |
| 네오 브루탈리즘 | Neo-brutalism | 두꺼운 검은 테두리와 번짐 없는 딱딱한 그림자 | 굵은 테두리 + 그림자(box-shadow x y 0) + 원색 상자를 살짝 기울임 | 홍보 · 공모 · 참여 안내 | Black Han Sans | https://szxv7704-dot.github.io/design-reference-gallery/type.html#neo |
| 스위스 스타일 | Swiss style | 격자선 위 왼쪽 정렬, 빨간 띠 하나 | 가로 격자 + 왼쪽 맞춤 굵은 고딕 + 빨간 세로 띠 + 작은 설명 두 줄 | 정책 · 통계 보고 | Gothic A1 900 | https://szxv7704-dot.github.io/design-reference-gallery/type.html#swiss |
| 에디토리얼 | Editorial | 잡지 표지 같은 굵은 명조, 한 글자만 기울여 색 | 굵은 명조 + 위 가는 선 + 한 글자만 색 · 기울임 + 호수 표시 | 소식지 · 성과 보고 | Nanum Myeongjo 800 | https://szxv7704-dot.github.io/design-reference-gallery/type.html#editorial |
| 청키 | Chunky | 뭉툭하고 두툼한 덩어리 글자 | 아주 굵은 서체 + 같은 계열의 진한 그림자를 아래로 | 어린이 · 체육 · 축제 | Gasoek One | https://szxv7704-dot.github.io/design-reference-gallery/type.html#chunky |
| 레트로 그루비 | Retro groovy | 70년대 동심원 바탕에 물결치는 글자 | 동심원 줄무늬 바탕 + 글자마다 높이 · 기울기를 다르게 + 두 겹 그림자 | 레트로 행사 · 추억 · 동문 | Bagel Fat One | https://szxv7704-dot.github.io/design-reference-gallery/type.html#groovy |
| Y2K 크롬 | Y2K chrome | 거울처럼 반사되는 은빛 금속 글자 | 흰 → 회청 → 흰 줄무늬 그라데이션을 글자에 오려 넣고 기울임 + 반짝 별 | 미래 · 혁신 · 첫 출발 | Orbit | https://szxv7704-dot.github.io/design-reference-gallery/type.html#y2k |
| 픽셀 | Pixel | 오락실 화면처럼 네모 점으로 찍힌 글자 | 글자를 작은 판에 그린 뒤 점마다 네모 블록으로 키움(캔버스) + 주사선 | 게임화 · 퀘스트형 연수 | Black Han Sans → 점 | https://szxv7704-dot.github.io/design-reference-gallery/type.html#pixel |
| 키네틱 | Kinetic | 글자가 늘었다 줄었다 움직임 | 글자마다 늘이고 줄이는 움직임을 차례로 늦춰 물결처럼 | 오프닝 · 전환 장 | Black Han Sans | https://szxv7704-dot.github.io/design-reference-gallery/type.html#kinetic |
| 네온 사인 | Neon sign | 어두운 벽에 빛나는 유리관, 가끔 깜빡 | 밝은 글자 + 여러 겹 빛 번짐(text-shadow) + 짧은 깜빡임 | 야간 행사 · 축제 · 마무리 | Do Hyeon | https://szxv7704-dot.github.io/design-reference-gallery/type.html#neon |
| 그래피티 | Graffiti | 벽에 뿌린 스프레이와 흘러내린 물감 | 붓 서체 기울임 + 청록 · 검정 두 겹 그림자 + 흘러내린 물감 줄기 | 청소년 · 거리 · 자유 | Dokdo | https://szxv7704-dot.github.io/design-reference-gallery/type.html#graffiti |
| 블랙레터 | Blackletter | 넓은 펜촉으로 꺾어 쓴 중세 필사본 획 | 펜촉 각도(45°)대로 획을 평행사변형으로 그리고(SVG) 첫 자음만 붉게, 마름모 장식 | 전통 · 역사 · 인증서 | 자모 직접 그림 (가나다 전용) | https://szxv7704-dot.github.io/design-reference-gallery/type.html#black |
| 스텐실 | Stencil | 상자에 찍힌 듯 가운데가 끊어진 글자 | 굵은 글자 가운데를 가로로 비우는 마스크 + 점선 틀 + 상자 표기 | 안전 · 점검 · 현장 | Black Han Sans | https://szxv7704-dot.github.io/design-reference-gallery/type.html#stencil |
| 코믹 팝아트 | Comic pop art | 망점 바탕, 터지는 폭발 말풍선, 느낌표 | 반복 망점(radial-gradient) + 별 모양 폭발 + 검은 테두리 기울인 글자 | 깜짝 발표 · 퀴즈 | Black Han Sans | https://szxv7704-dot.github.io/design-reference-gallery/type.html#comic |
| 콜라주 | Cutout collage | 잡지에서 한 글자씩 오려 붙이기 | 글자마다 다른 서체 · 바탕 · 기울기 + 테이프 조각 | 동아리 · 창작 · 참여형 | 글자마다 4종 | https://szxv7704-dot.github.io/design-reference-gallery/type.html#collage |
| 3D 입체 | 3D extrude | 옆면이 길게 뽑혀 나온 입체 글자 | 같은 방향 그림자를 한 칸씩 여러 겹 쌓기 | 큰 숫자 · 성과 강조 | Black Han Sans | https://szxv7704-dot.github.io/design-reference-gallery/type.html#extrude |
| 그라데이션 | Gradient | 보라에서 분홍으로 번지는 빛 글자 | 글자 모양으로 그라데이션 오려 내기(background-clip:text) + 빛 번짐 | 미래 · 꿈 · 비전 | Gothic A1 900 | https://szxv7704-dot.github.io/design-reference-gallery/type.html#grad |
| 엠보싱 | Emboss | 바탕과 같은 색, 빛과 그림자로만 도드라짐 | 글자색 = 바탕색, 왼쪽 위 흰 그림자 + 오른쪽 아래 어두운 그림자 | 차분한 공식 행사 · 인증 | Black Han Sans | https://szxv7704-dot.github.io/design-reference-gallery/type.html#emboss |

## 구성 (역할마다 배치가 다른 셋. 모든 스타일에서 같은 이름으로 쓴다)

| 역할 | 구성 | 모습 | 이럴 때 | 알맞은 분량 | 부품 | 보기(B 스타일) |
|---|---|---|---|---|---|---|
| 목차 · 전체 흐름 | 줄 목록 | 번호 · 이름 · 시간이 한 줄씩, 옆에 스타일의 상징 | 차례만 알리면 될 때. 가장 무난하다 | 3~5줄 | `.toc-list` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#2 |
|  | 가로 이정표 | 가로선 위에 점을 찍고 시간 · 이름 · 한 줄 | 시간 배분이나 날짜가 중요할 때 | 3~5개 | `.mile` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#3 |
|  | 번호 카드 | 큰 번호가 붙은 카드를 가로로 나란히 | 단계마다 이름을 또렷이 기억시키고 싶을 때 | 3~5칸 | `.agenda` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#4 |
| 핵심 개념 · 정의 | 낱말과 뜻 | 왼쪽에 낱말, 오른쪽에 뜻 한 문장과 예 | 낯선 낱말 하나를 사전처럼 풀 때 | 낱말 1 + 뜻 1문장 + 예 1~2 | `.define` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#5 |
|  | 세 요소로 풀기 | 개념을 이루는 요소를 카드 셋으로 | 개념이 몇 가지 요소로 이루어져 있을 때 | 2~4칸, 칸마다 3줄 이하 | `.card + .grid.g3` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#6 |
|  | 맞는 예와 아닌 예 | 위에 낱말, 아래 두 칸에 ○ 예와 × 예 | 자주 헷갈리는 것과 선을 그어야 할 때 | 쪽마다 예 2~3개 | `.yesno` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#7 |
| 비교 | 짝 줄 | 줄마다 왼쪽 → 오른쪽 한 짝 | 같은 것을 이렇게 바꾸라고 보여 줄 때 | 2~3줄 | `.fix + .stack` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#8 |
|  | 전과 후 수치 | 같은 지표의 숫자를 좌우에 크게 | 두 쪽을 숫자로 견줄 수 있을 때 | 2~3짝, 같은 단위 | `.ba + .ba-head` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#9 |
|  | 기준별 두 열 | 기준 · 왼쪽 · 오른쪽 세 열의 대조표 | 여러 기준으로 두 대상을 따질 때 | 기준 3~4줄, 칸마다 1줄 | `.vs` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#10 |
| 순서 · 절차 | 가로 세 칸 | 단계마다 한 칸, 칸 안에 할 일 목록 | 단계마다 할 일이 여러 줄일 때 | 3~4단계, 단계마다 3줄 이하 | `.road` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#11 |
|  | 세로 단계 | 번호 동그라미를 세로선으로 잇고 이름 + 한 줄 | 단계가 4~5개이고 단계마다 한 줄이면 될 때 | 3~5단계, 단계마다 1줄 | `.stepper` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#12 |
|  | 단계 표 | 단계 · 할 일 · 쓰는 것 · 시간의 표 | 단계마다 같은 항목(담당 · 도구 · 시간)을 견줄 때 | 3~5행 × 3~4열 | `.tbl` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#13 |
| 사례 · 화면 설명 | 화면 짚기 | 캡처 한 장에 번호를 찍고 옆에 설명 | 실제 화면의 어디를 누르는지 보여 줄 때 | 캡처 1장 + 번호 3개 이하 | `.shot + .shot-img` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#14 |
|  | 사람의 말 | 말 풍선 세 개, 가장 중요한 말 하나를 강조 | 화면이 없고 써 본 사람의 말이 있을 때 | 1~3개, 각 60자 이하 | `.quote` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#15 |
|  | 한 건 이야기 | 상황 → 한 일 → 결과 세 칸 | 한 사례를 처음부터 끝까지 들려줄 때 | 세 칸, 칸마다 이름 + 2줄 | `.story` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#16 |
| 실습 과제 · 행동 안내 | 할 일과 조건 | 할 일 한 문장을 크게, 아래에 시간 · 결과물 · 도움 | 과제가 하나이고 조건을 알려야 할 때 | 한 문장 + 조건 2~3칸 | `.todo` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#17 |
|  | 질문과 보기 | 질문 하나와 고를 보기 넷 | 하기 전에 먼저 고르거나 생각하게 할 때 | 질문 1 + 보기 4개 이하 | `.ask` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#18 |
|  | 체크 목록 | 네모 칸이 달린 확인 목록 | 하면서 스스로 확인할 것이 여럿일 때 | 3~5줄 | `.check` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#19 |
| 핵심 수치 · 근거 | 숫자 셋 | 숫자 타일 셋을 나란히 | 받치는 숫자가 둘 이상일 때 | 2~4개, 숫자마다 단위 + 한 줄 | `.tile + .grid.g3` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#20 |
|  | 숫자 하나 크게 | 왼쪽에 아주 큰 숫자 하나, 오른쪽에 뜻과 받치는 두 줄 | 기억시킬 숫자가 딱 하나일 때 | 숫자 1 + 뜻 1문장 + 2줄 | `.big` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#21 |
|  | 목표 대비 막대 | 지표마다 막대와 목표선 | 여러 지표의 달성 정도를 견줄 때 | 3~5줄, 한 가지 단위 | `.goal + .g-row` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#22 |
| 요약 | 세 줄 | 번호가 붙은 세 줄, 이름 + 설명 | 기억할 것이 서너 가지일 때 | 3~5개 | `.points` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#23 |
|  | 네 칸 정리 | 이름표가 붙은 네 칸 | 누가 · 무엇을 · 언제처럼 항목이 정해져 있을 때 | 3~4칸, 칸마다 2줄 | `.brief` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#24 |
|  | 한 문장 | 화면 가운데 큰 한 문장과 받치는 말 | 한 줄로 줄일 수 있을 때 | 40자 이하 한 문장 + 1줄 | `.say` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#25 |
| 배경 · 목적 | 근거 셋에서 목적 하나로 | 왼쪽 근거 수치를 선으로 묶어 오른쪽 목적에 잇는다 | 배경이 여럿이고 목적은 하나일 때. 가장 무난하다 | 근거 2~3줄, 목적 한 문장 | `.why + .w-aim` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#26 |
|  | 배경마다 짝 목적 | 위 배경에서 아래 목적으로 짝마다 화살 | 목적이 여럿이고 배경과 하나씩 맞을 때 | 2~3짝 | `.aims` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#27 |
|  | 필요와 지금의 격차 | 같은 단위 막대 둘, 모자란 만큼 빗금 | 모자란 양을 숫자로 말할 수 있을 때 | 막대 2개, 목적 한 문장 | `.need + .nd` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#28 |
| 현안 → 해결 | 줄 맞춤과 지표 | 줄마다 현안 → 해결 · 지표(지금 → 목표) | 현안이 여럿이고 목표 수치가 있을 때 | 2~4줄 | `.solve + .sv` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#29 |
|  | 원인에서 대책으로 | 현안 하나에서 원인으로 갈라지고 원인마다 대책 | 왜 생겼는지부터 설명해야 할 때 | 현안 1, 원인 · 대책 2~3짝 | `.root` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#30 |
|  | 현안 하나에 조치 여럿 | 왼쪽 큰 숫자 하나, 오른쪽 조치 줄마다 담당 · 기한 | 급한 현안 하나를 누가 언제까지 풀지 보고할 때 | 조치 2~4줄 | `.focus` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#31 |
| 결정 요청 | 안 둘을 견주어 정하기 | 같은 기준으로 1안 · 2안을 견주고 권하는 안에 표시, 아래 요청 한 줄 | 안이 둘이고 하나를 골라야 할 때 | 안 2, 기준 3~4줄 | `.dc + .dc-t` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#32 |
|  | 정해 주실 것 목록 | 줄마다 정할 것 · 담당 부서 의견 · 기한 | 정할 것이 여럿일 때. 보고의 맨 끝 | 2~4줄 | `.ak` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#33 |
| 예상 질의 답변 | 질문 하나에 수치로 답하기 | 위 질문, 아래 답과 큰 근거 수치, 이어질 질문까지 | 반드시 나올 질문 하나를 깊게 준비할 때 | 질문 1, 답 1~2문장, 수치 1 | `.rp` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#34 |
|  | 질문 모음 | 줄마다 질문 · 답 한 문장 · 근거 수치 | 발표 뒤 질의응답 때 띄워 둘 때 | 3~5줄 | `.qa` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#35 |
| 지적 · 조치 결과 | 지적마다 조치 결과 | 줄마다 지적 · 조치 · 상태(채운 원 = 끝남, 반원 = 하는 중) | 지적이 적어 하나씩 답할 때 | 2~4줄 | `.fu` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#36 |
|  | 남은 것 먼저 | 왼쪽 한 칸 = 한 건 원, 오른쪽 남은 것과 기한 | 지적이 많고 남은 것만 설명하면 될 때 | 전체 6~16건, 남은 것 2~4줄 | `.lf` | https://szxv7704-dot.github.io/design-reference-gallery/kit/B-var.html#37 |

그 밖의 구성(갈래 · 체계 · 추이 · 구성비 · 표 · 일정 · 사진 · 간지)과 모든 구성의 코드는 각 스타일의 적용 안내(`kit/{ID}.md`)에 들어 있다.
**장마다 내용에 맞는 구성을 고른다.** 같은 역할이 여러 번 나오면 구성을 바꿔 쓴다. 넘치면 글자를 줄이지 말고 장을 나눈다.

### 완성 장표 — 무엇을 전하나(역할)로 고르기

스타일을 입히지 않고 디자인 그대로 참고하는 본문 62개. 코드 주소는 `https://szxv7704-dot.github.io/design-reference-gallery/light/번호.html`(#123~#130은 끝에 `?v=body`).

| 역할 | 묻는 것 | 완성 장표 |
|---|---|---|
| 목차 · 전체 흐름 | 오늘 무엇을 어떤 순서로 다루나? | #123 모시는 글 겹괘선 |
| 배경 · 목적 | 왜 하나? | #56 나비매듭 배경·목적 · #72 확대 지시선 배경·목적 · #77 기준선 격차 배경·목적 · #97 허리 좁은 배경표 |
| 핵심 개념 · 정의 | 그게 무슨 뜻인가? | #130 가로세로 낱말 |
| 현안 → 해결 | 무엇이 문제고 어떻게 푸나? | #55 원인 꽂힌 화살표 · #61 주 담당 대응표 · #76 줄어드는 공정 띠 · #83 줄마다 짝 · #94 원인으로 모이는 선 · #115 네 군데 끊는 고리 · #121 현안·해결 줄 맞춤 비교 |
| 비교 | 무엇이 다르고 어떻게 달라지나? | #53 밑줄 대조표 · #129 괄호와 취소선 |
| 묶음 · 분류 | 몇 갈래로 나뉘나? | #6 딜러의 세 더미 · #43 칸막이 벤토 상자 · #87 네 칸 이관표 · #119 위험도 세 묶음 카드 |
| 체계 · 분담 | 무엇 아래 무엇이 있고 누가 맡나? | #8 세 겹 병풍 · #14 상세도 호출 · #15 연수 배선반 · #44 분자 결합 추진체계 · #54 기둥과 보 체계도 · #57 예산 각도 동심원 체계도 · #73 한 줄로 읽는 체계도 · #85 층위 표 체계도 · #93 줄 맞춘 연차 체계도 · #113 옮겨 간 칸 분담표 · #114 생애 단계 열 체계도 |
| 순서 · 절차 | 어떤 차례로 하나? | #21 세 겹의 체 · #22 다섯 칸 다이얼 · #84 날짜 비례 레인 · #128 공책 줄 위의 크기 놀이 |
| 일정 | 언제 하나? | #13 던져 채우는 오후표 · #23 주 경로 간트 · #40 도미노 일정표 · #86 열두 달 고리 |
| 핵심 수치 · 근거 | 얼마나 되나? | #78 지표 상태창 · #80 백 칸 중 마흔하나 · #95 판심 대조 지표 · #124 세로로 쓴 인사 |
| 크기 · 순위 · 분포 | 어디가 많고 적나? | #36 유지선을 넘는 유리 적층 · #49 조사 완료선 정렬 비교 · #51 낱칸 시·군 지도 · #111 배정 칸 붙은 순위표 |
| 추이 | 해마다 어떻게 변했나? | #41 타이밍 타워 순위표 · #48 세 줄 나란히 추이 · #88 같은 출발 100 · #118 곱셈 줄 붙은 겸용 차트 · #125 기준선에 선 숫자 |
| 구성비 | 전체에서 얼마를 차지하나? | #50 재원 지분 마리메코 · #79 이어지는 재원 비중 · #89 펼친 조각 구성비 · #112 원인으로 다시 모은 칸 · #120 경계선 이은 100% 막대 |
| 표 · 목록 | 항목마다 자세한 내용은? | #47 눈금 머리 과제표 · #81 판본 목록표 · #92 세 단계 지원 목록창 · #126 각주 달린 보고 |
| 사례 · 화면 설명 | 실제로는 어떤 모습인가? | — |
| 실습 과제 · 행동 안내 | 청중이 지금 무엇을 하나? | #108 내가 보이시나요? |
| 요약 | 무엇을 기억하나? | #127 둥근 밑줄 |
| 결정 요청 | 무엇을 정해 주면 되나? | — |
| 예상 질의 답변 | 물으면 무엇으로 답하나? | — |
| 지적 · 조치 결과 | 지난 지적은 어떻게 됐나? | — |

### 스타일별 10장 예시의 구성 조합

스타일마다 예시의 짜임이 다르다. 참고일 뿐이고 그대로 따를 필요는 없다.

| 스타일 | 목차 | 핵심 개념 | 비교 | 순서 | 사례 | 실습 과제 | 핵심 수치 | 요약 |
|---|---|---|---|---|---|---|---|---|
| A 픽셀 게임 | 번호 카드 | 맞는 예와 아닌 예 | 짝 줄 | 단계 표 | 한 건 이야기 | 체크 목록 | 숫자 셋 | 네 칸 정리 |
| B 미니멀 스튜디오 | 줄 목록 | 낱말과 뜻 | 기준별 두 열 | 가로 세 칸 | 화면 짚기 | 할 일과 조건 | 숫자 하나 크게 | 세 줄 |
| C 경쾌한 놀이 오브젝트 | 번호 카드 | 세 요소로 풀기 | 짝 줄 | 세로 단계 | 사람의 말 | 질문과 보기 | 숫자 셋 | 한 문장 |
| D 인쇄·종이 에디토리얼 | 줄 목록 | 낱말과 뜻 | 전과 후 수치 | 세로 단계 | 한 건 이야기 | 체크 목록 | 목표 대비 막대 | 세 줄 |
| E 자연 재질 | 가로 이정표 | 세 요소로 풀기 | 전과 후 수치 | 가로 세 칸 | 사람의 말 | 할 일과 조건 | 숫자 하나 크게 | 한 문장 |
| F 관측·중계 인포그래픽 | 가로 이정표 | 맞는 예와 아닌 예 | 기준별 두 열 | 가로 세 칸 | 화면 짚기 | 질문과 보기 | 목표 대비 막대 | 네 칸 정리 |
| G 어두운 콘셉트 | 가로 이정표 | 세 요소로 풀기 | 짝 줄 | 세로 단계 | 화면 짚기 | 할 일과 조건 | 숫자 하나 크게 | 세 줄 |
| H 전통 공예·문양 | 줄 목록 | 낱말과 뜻 | 기준별 두 열 | 단계 표 | 사람의 말 | 체크 목록 | 숫자 셋 | 네 칸 정리 |
| I 원과 반원 | 가로 이정표 | 낱말과 뜻 | 기준별 두 열 | 세로 단계 | 한 건 이야기 | 할 일과 조건 | 숫자 셋 | 네 칸 정리 |
| J 사선 띠 | 번호 카드 | 낱말과 뜻 | 짝 줄 | 세로 단계 | 사람의 말 | 체크 목록 | 숫자 하나 크게 | 한 문장 |
| K 모듈 격자 | 줄 목록 | 맞는 예와 아닌 예 | 전과 후 수치 | 단계 표 | 화면 짚기 | 질문과 보기 | 숫자 하나 크게 | 세 줄 |
| L 점 격자 | 가로 이정표 | 세 요소로 풀기 | 짝 줄 | 단계 표 | 한 건 이야기 | 할 일과 조건 | 목표 대비 막대 | 네 칸 정리 |
| M 스위스 그리드 | 줄 목록 | 낱말과 뜻 | 기준별 두 열 | 가로 세 칸 | 한 건 이야기 | 할 일과 조건 | 숫자 하나 크게 | 세 줄 |

## 그 밖

- 표지 레퍼런스 설명(분위기 · 가져갈 장치): https://szxv7704-dot.github.io/design-reference-gallery/catalog/refs.md
- 참고 본문 장표(도식 아이디어): https://szxv7704-dot.github.io/design-reference-gallery/catalog/body.md · 아이콘 85개: https://szxv7704-dot.github.io/design-reference-gallery/catalog/icons.md
- 사람용 이용 방법: https://szxv7704-dot.github.io/design-reference-gallery/ai.html
