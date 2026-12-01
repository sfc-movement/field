# field — SFC 영역운동

SFC 영역협의체(의료 · 통일 · 환경 · 공학)의 홍보물과 모임 스케치를 모으는 홈페이지입니다.

- 홈: https://sfc-movement.github.io/field/
- 영역 방: `/field/<영역>/` (예: `/field/environment/`)
- 게시물: `/field/<영역>/<연-월-이름>/` (예: `/field/environment/2026-11-bookclub/`)

| 영역 | 폴더 |
|---|---|
| F15 의료 | `medical/` |
| F03 통일 | `unification/` |
| F18 환경 | `environment/` |
| F08 공학 | `engineering/` |

공통 스타일과 로고는 `assets/`에 있습니다.

선언문·영역장 인사·영역 로고 출처: 제356차 전국위원회 자료 「S.F.C 영역운동 이야기」(2026. 11. 20.)

## 글꼴 경량화
`assets/fonts`의 글꼴은 KS X 1001 한글 2,350자와 사이트에 쓰인 글자만 남긴 경량판이다(원본은 `.github/fonts-src`).
드문 글자가 다른 글꼴로 보이면 `python3 .github/scripts/subset_fonts.py`를 다시 돌린다(fonttools·brotli 필요).
