# 한글 조합 놀이 + 수 놀이

6살 아이용 학습 앱 두 개. 각각 **파일 하나**만 갤럭시탭에 넣으면 완전 오프라인으로 동작한다
(삽화·음성·코드 전부 내장, 외부 참조 0건).

- `index_g.html` — 한글 : 자유 놀이 · 그림 낱말(퀴즈 69) · 🔤 첫소리 · ✍️ 써보기 · 📖 동화
- `math.html` — 수학 : 10섹터 (직산→세기→양·숫자→비교→순서→가르기→덧셈→뺄셈→10보수→숫자쓰기).
  CCSS 유치원 표준 대조 완료. 빌드/문제/레벨2 계획 = `build/math/` (`build_math.py`, `PLAN.md` 참조).
  음성 검수 : `python review_tts.py` → check_tts.html 열어 듣고 → redo.txt 저장 → `python tts_math.py redo.txt` → 재빌드.
- `science.html` — 과학 : NGSS 유치원~1학년 성취기준 10섹터 (아기와엄마 1-LS3 · 먹이 K-LS1 ·
  서식지 K-ESS3 · 몸의비밀 1-LS1 · 날씨 K-ESS2/3 · 해와그늘 K-PS3 · 낮과밤 1-ESS1 ·
  그림자 1-PS4-2 · 힘 K-PS2 · 소리 1-PS4-1). 빌드 = `build/science/build_science.py`.
  엔진 3종(3지선다·두 바구니·그림자)이 content.py 데이터로 움직인다 — 문제 수정은 content.py 만.

## 동화 넣고 빼기

```
build/include.json   ←  ["cinderella", "pinocchio"]  원하는 조합으로 고친다
```

```bash
cd build
python build.py      #  → ../index_g.html
```

빌드가 알아서 하는 것 : 낱말이 DICT 에 있는지 검사(없으면 중단) · 동화끼리 겹치는 낱말 경고 ·
**미포함 동화의 음성 자동 제외** · 삽화 webp 변환 + ComfyUI 메타데이터 제거.

준비된 동화 (`build/stories/`, 편당 약 1.7MB):

| key | 제목 | 낱말 |
|---|---|---|
| cinderella | 👠 신데렐라 | 불 쥐 달 요정 호박 말 손 시계 구두 반지 |
| pinocchio | 🪆 피노키오 | 나무 인형 별 요정 책 여우 코 바다 고래 집 |
| mermaid | 🧜 인어공주 | 바다 인어 돌고래 돛단배 왕자 문어 발 성 하트 해 |
| pigs3 | 🐷 아기돼지 삼형제 | 돼지 새 나무 집 늑대 문 불 물 밥 꽃 |
| tortoise | 🐢 토끼와 거북이 | 토끼 거북이 해 산 나무 개미 달팽이 왕관 무지개 하트 |
| bremen | 🎸 브레멘 음악대 | 말 강아지 고양이 닭 달 집 기타 북 문 종 |

용량 기준 : 6편 전부 약 12.6MB. 갤럭시탭 Advanced2(3GB RAM) 실질 목표 15MB, 상한 20MB.

## 새 동화 만들기

1. `build/stories/<key>.py` 작성 — 기존 파일 형식 그대로 (TITLE·EMOJI·KEY·PAGES 10장).
   장마다 카메라·시간대·조명·색조를 다르게 지정할 것 (안 그러면 10장이 비슷하게 나온다).
   낱말은 반드시 `code.html` 의 DICT 에 있는 것으로.
2. 삽화 생성 (ComfyUI 켜 둘 것) : `python gen.py 1 <key>` → `assets/img/<key>/`
   ※ Lightning 4step 은 시드를 바꿔도 구도가 거의 같아 후보를 여러 장 뽑을 이유가 없다.
3. 음성 생성 : `python tts_extra.py <key>` → `assets/voice.json` 에 추가 (있는 문장은 건너뜀)
4. `include.json` 에 key 추가 → `python build.py`

## 폴더

```
build/            빌드 도구 (깃에 포함)
  code.html         앱 본체 (토큰 3개 자리에 빌드가 데이터 주입)
  build.py          조립
  gen.py            ComfyUI 삽화 생성 (qwen 2512 + Lightning 4step, 1024×768)
  tts_extra.py      ElevenLabs 음성 생성 (voice uyVNoMrnUku1dZyVEXwD)
  make_voice.mjs    전체 음성 일괄 생성 (초기 구축용)
  sheet.py          삽화 후보 고르기 시트 (후보 여러 장일 때만)
  stories/*.py      이야기 모듈
  include.json      담을 동화 목록
  picks.json        동화별 고른 삽화 번호
assets/           생성 자산 (깃 제외 — PNG 원본 67MB + voice.json 5.8MB)
index_g.html      빌드 결과 (깃 제외)
```

`assets/` 를 잃어버리면 : 삽화는 `gen.py`, 음성은 `tts_extra.py` + `make_voice.mjs` 로 재생성
(ElevenLabs 약 2,400자, ComfyUI 편당 10~20분).

## 주의 (한 번 밟은 함정들)

- **써보기 채점** : 채점 마스크는 `SCORE_W=0`(글자 심만). 표시용 굵기(GUIDE)로 채점하면
  완벽하게 따라 써도 coverage 상한이 0.46 이라 통과가 불가능하다.
- **자판 그리드** : `auto-fit` 필수. `auto-fill` 은 빈 트랙을 만들어 키를 좁게 가둔다.
- ElevenLabs 키는 TTS 전용 제한키 — 목소리 목록 조회(`voices_read`)가 안 된다.
- 갤럭시탭은 dpr 2 라 CSS 뷰포트가 960×560. `--u` 는 setU() 가 계산해 CSS 변수로 넣는다.
