# SFC 영역운동 홈페이지 (field) — 관리 지침

- 주소: https://sfc-movement.github.io/field/ (GitHub Pages, `main` 브랜치 루트)
- 관리 요청자: 대학청년사역부 최 간사님(총무). 호칭은 "간사님".
- 디자인: 대학청년사역부 홈페이지(`cyam`)와 같은 상단 메뉴·글꼴(페이지 큰 제목만 GmarketSans, 나머지 Pretendard Variable) 문법을 따른다.

## 파일 구조 — 자동 생성되는 .html 은 직접 고치지 않는다

| 파일 | 역할 |
|---|---|
| `_data/site.json` | 선언문, 18개 영역 목록 |
| `_data/areas.json` | 네 영역(의료 `medical` · 통일 `unification` · 환경 `environment` · 공학 `engineering`) 색·로고·소개·영역장 인사 |
| `_data/about/*.json` | 영역운동자료(선언문·강의안·기고문 등) 카드 덱 데이터 |
| `_data/posts/*.json` | 게시물(스케치·홍보) 데이터. 이슈 승인 시 `publish.py`가 생성. 직접 고쳐도 된다 |
| `assets/field.css` | 전체 스타일 |
| `.github/scripts/build.py` | 데이터로 홈, 영역 방, 게시물, `about/`, `guide/`, `what/`, `meetings/`, `sketches/` 페이지 생성 |
| `.github/scripts/publish.py` | 이슈에 `승인`/`삭제` 라벨이 붙으면 게시물 데이터와 페이지를 반영 |
| `.github/workflows/rebuild.yml` | 데이터/스크립트/CSS 푸시 및 매일 자정(KST) 자동 재빌드(지나간 홍보를 '지나온 기록'으로 이동) |
| `environment/2026-11-bookclub/` | 손으로 만든 외부(external) 게시물 페이지 — `build.py`가 덮어쓰지 않음 |

작업 순서: `_data/`·`assets/`·`.github/scripts/` 수정 → `python3 .github/scripts/build.py` → 브라우저(390px·1440px) 확인 → 커밋·푸시(1~2분 뒤 반영).

## 합의된 원칙

- 제목 위 작은 머리글, 01/02 번호, 카드 왼쪽 색 막대, 유니코드 화살표 같은 'AI 티' 나는 장식은 쓰지 않는다.
- 상단 메뉴는 마우스를 올린 메뉴의 하위메뉴만 펼친다.
- 모임 스케치 등 AI로 정리한 글에는 원문 맥락을 해치지 않도록 다듬고 필요시 고지를 둔다.
- 모임 스케치는 누가 무슨 말을 했는지보다 어떤 대화가 오갔는지를 중심으로 쓰고, 과도한 해석·의미부여를 하지 않는다. 참석자 이름은 필요한 곳(키워드 자기소개 등)에만 쓴다.
- 화살표는 이모지·유니코드 대신 `build.py`의 svg 아이콘(`ARR`·`ARL`·`ARD`)을 쓴다. 안내 버튼에도 이모지를 쓰지 않는다.
- 영역 띠·강조색은 `_data/areas.json`의 영역색을 그대로 쓴다.
- 게시물 공유 미리보기(og:image)는 cover → poster → thumb 순으로 고르고 `SITE_URL` 기준 절대주소로 넣는다.
- 글꼴: GmarketSans(경량판, 큰 제목용)와 Pretendard Variable(`assets/fonts/pretendard/`, 동적 서브셋 자체 호스팅). Paperlogy는 쓰지 않는다. GmarketSans에 새 글자가 빠지면 `python3 .github/scripts/subset_fonts.py`로 다시 만든다.
- 타이포그래피: 대학청년사역부 홈페이지와 같은 체계. GmarketSans는 홈·영역 방·게시물·자료 표지의 큰 제목(h1)과 로고 글자에만, 나머지는 Pretendard. 굵기 본문 400 · 메뉴/라벨 500 · 카드 제목/버튼 600 · 섹션 제목 700(800~900 쓰지 않음). 본문 16px(모바일 15), 길게 읽는 글 17px(모바일 16), 섹션 제목 28px(모바일 22), 카드 제목 17~21px, 부가정보 13~15px. 본문 행간 1.7(읽는 글 1.8), 자간 -0.015em. 값은 field.css 맨 위 변수와 맨 아래 '타이포그래피 체계' 갈래에서 관리하고 새 요소도 그 갈래에 넣는다.
- 레이아웃: 두 사이트(대학청년사역부·영역운동)는 같은 틀을 쓴다 — 콘텐츠 폭 1200px, 좌우 여백 max(4vw,18px), 머리띠 높이 76px(모바일 64px), 섹션 사이 64px(모바일 48px), 섹션 제목 아래 24px. 머리띠는 [SFC 로고 | 사이트 이름 / 보조 이름] + 오른쪽 끝 메뉴 구성. 한쪽을 바꾸면 다른 쪽도 맞춘다. field.css 맨 아래 '레이아웃 맞춤' 블록에서 관리한다(`--wrap`·`--gut`·`--top-h`).
- 색을 바꾼 뒤에는 밝은/다크 모드 모두 글자 대비(WCAG AA 4.5:1)를 확인한다. 현재 두 모드 모두 대비 오류 0건.

## 공동관리 (Claude + Antigravity)

- 이 저장소는 Claude와 Antigravity가 함께 `main` 브랜치에 커밋한다.
- **작업 시작 전과 푸시 직전에 반드시 `git pull --rebase`** 해서 상대 쪽 작업이나 `sfc-field-bot`(이슈 승인·자정 재빌드) 커밋과 충돌하지 않게 한다.
- 자동 생성된 `.html`에서 충돌이 나면 손으로 합치지 말고, `_data/` 원본만 맞춘 뒤 `python3 .github/scripts/build.py`로 다시 생성한다.
- 커밋 메시지는 한국어 한 줄(`영역/페이지: 바꾼 내용`)로 통일한다.
- **원칙은 말하지 않아도 지침에 남긴다.** 간사님과 대화하며 디자인·문체·운영 원칙이 새로 정해지거나 바뀌면, 따로 요청이 없어도 같은 작업 커밋에서 이 파일 '합의된 원칙'에 한 줄로 추가·수정한다. 한 번만 쓰는 지시(특정 글 문구 수정 등)는 적지 않는다.
- 상대 도구가 남긴 지침 변경은 작업 전 `git pull --rebase`로 받아 그대로 따른다. 어긋나는 원칙이 보이면 임의로 고치지 말고 간사님께 확인한다.
