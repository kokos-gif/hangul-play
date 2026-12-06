# 한글 조합 놀이 + 영어 놀이터 + 수 놀이 + 과학 놀이 + 음악 놀이 + 미술 놀이 + AI 탐험대 + 코딩 놀이터

5~7살 아이용 완성 앱 일곱 개와 검토용 영어 앱 한 개. 각각 **파일 하나**만 갤럭시탭에 넣으면
완전 오프라인으로 동작한다. 영어 v0.1은 구조 검토판이라 전용 음성과 삽화를 다음 수정에서 연결한다.

- `index_g.html` — 한글 : 자유 놀이 · 그림 낱말(퀴즈 99) · 🔤 첫소리 · ✍️ 써보기 · 📖 동화
- `english.html` — 영어 v0.1 검토판 : ABC 26자 · 기초 글자 소리 · 그림 단어 16개 · 따라 쓰기 ·
  초단문 10개 · 6장 영어동화 2편. 한국 6~7세의 정규 영어 이전 놀이형 입문 수준이다.
  설계 = `build/english/PLAN.md`, 빌드 = `build/english/build_english.py`.
- `math.html` — 수학 v3.1 : 1단계 10과정 + 2단계 10과정 + 🔷 모양·규칙 10과정 + 🎲 수 감각 3과정, 총 33과정.
  모양·규칙(만 5~6세)은 도형·위치·입체·모양 퍼즐·무늬·분류·무게·들이를 끌어 놓기로 익힌다(CCSS K.G·K.MD, 학습궤적).
  수 감각은 일자 숫자길 보드게임(Siegler & Ramani)·수직선 어림(Siegler & Booth)·여러 모양의 이야기 문제(CGI, 1.OA.1)다.
  직산·세기·비교·가르기·10보수부터 십과 낱개·뛰어 세기·홀짝·시계·길이·숫자표까지 익힌다.
  CCSS 유치원~초1 표준 대조 완료. 빌드와 문제 설계 = `build/math/` (`build_math.py`, `PLAN.md` 참조).
  음성 검수 : `python review_tts.py` → check_tts.html 열어 듣고 → redo.txt 저장 → `python tts_math.py redo.txt` → 재빌드.
- `science.html` — 과학 : NGSS K–1 핵심 경험을 연결한 1단계 관찰 실험 10과정 + 2단계 탐구 설계 10과정,
  총 160실험. 비커 색 혼합·부력·얼음·식물·날씨 측정·그림자 조작·힘·진동·재료·물길·서식지·경사로·
  빛 투과·신호·유전·비버 댐을 HTML/CSS/Web Audio 실험 기구로 직접 만지고 비교한다.
  색 혼합·재료는 2-PS1 **선행 체험**이며 앱만으로 성취기준을 달성·평가한다는 뜻이 아니다.
  연구 근거와 설계 = `build/science/PLAN.md`, 빌드 = `build/science/build_science.py`.
- `sci_basic.html`·`sci_physics.html`·`sci_matter.html`·`sci_life.html`·`sci_earth.html`·`sci_eng.html` — 과학 v3.0 :
  과학자 기초·물리·물질과 변화·생명·지구와 우주·공학과 환경 6개 앱, 각 10과정·80판. NGSS K–2 수행기대를 분야별로 빠짐없이 다룬다.
  설계 = `build/science/PLAN_V3.md`, 빌드 = `python build/science3/build_sci3.py all`, 음성 = `.	ts_local.cmd sci3_<분야>`.
- `music.html` — 음악 : 만 6~7세용 1단계 10과정 + 2단계 10과정, 총 160활동.
  여덟 음 피아노·기타줄·멜로디 모방·악기 음색·합주·박자·표현·창작과 수정을 익힌다.
  Web Audio로 소리를 즉석 합성하며 완전 오프라인으로 동작한다.
  연구 근거와 설계 = `build/music/PLAN.md`, 빌드 = `build/music/build_music.py`.
- `art.html` — 미술 : AIC API로 퍼블릭 도메인을 확인한 해외 명화 20점으로
  감상 10과정과 터치·펜 그리기 10과정, 총 20과정 140라운드를 익힌다.
  작품 출처와 연구 근거 = `build/art/PLAN.md`, 빌드 = `build/art/build_art.py`.
- `ai.html` — AI v1.1 : (v1.1 = 아이가 로봇을 직접 가르치고 시험·고치는 판 추가) 한글을 아직 잘 읽지 못하는 만 5세용 1단계 10과정 + 2단계 10과정,
  총 20과정 160활동. 보고 듣기·분류·예시·새 카드 시험·오류·확인·개인정보 안전을 익힌 뒤,
  목표 정하기·또렷한 자료·정확한 이름표·골고루 모으기·어려운 시험·AI 생성물 확인·수정·가족 약속으로 확장한다.
  기존 6~7세용 딥러닝·LLM 과정은 `ai_v2.html`과 `build/ai/content_v2.py`로 보존한다.
  연구 근거와 설계 = `build/ai/PLAN.md`, 빌드 = `build/ai/build_ai.py`.
- `coding.html` — 코딩 v1.0 : 한글을 아직 잘 읽지 못하는 만 5세용 1단계 10과정 + 2단계 10과정,
  총 20과정 160활동. 한 동작·순서·화살표·반복·시작 신호·오류 찾기를 익힌 뒤,
  계획·긴 길·무늬 반복·조건·여러 신호·기억 상자·다른 길·협력·시험·작품 만들기로 확장한다.
  기존 6~7세용 고급 과정은 `coding_v2.html`과 `build/coding/content_v2.py`로 보존한다.
  연구 근거와 설계 = `build/coding/PLAN.md`, 빌드 = `build/coding/build_coding.py`.
- `mind.html` — 마음과 생활 v1.0 : 만 5~6세 사회정서 학습(CASEL) 4과정 32판.
  내 마음 이름 붙이기(PATHS·Denham), 멈추고 생각하기(Go/No-Go·낮-밤 과제), 친구는 어디를 찾을까?(Wellman & Liu 마음 이론 척도),
  다툼을 푸는 여러 방법(ICPS). 과학 셸 위에 `build/mind/mind.js` 엔진. 설계 = `build/mind/PLAN.md`, 빌드 = `build/mind/build_mind.py`.
  음성(`voice_mind.json`)은 아직 없다 — 지금은 소리 없이 동작한다.

## 통합 시작 화면과 완성본

- `python build/launcher/build_launcher.py` → `start.html` : 모든 앱을 큰 그림 타일로 고르는 시작 화면.
  보호자 버튼을 2초 누르면 앱별 진행·과정별 완료·끝낸 과정의 '집에서 해 보기'를 본다(기록은 태블릿 안에만 있다).
- `python build/collect.py` → `완성본/<날짜>/` : 앱을 `수학_v3.0.html`처럼 버전 붙은 이름으로 모으고,
  그 이름으로 연결된 `시작.html`과 `목록.md`(SHA-256)를 만든다. 태블릿에는 이 폴더를 통째로 넣는다.
- `python build/collect.py --class CLASS_V2` → `CLASS_V2/` : 최근 작업한 앱(수학·AI·과학 6분야·마음과 생활)만 같은 방식으로 모은다.
- `python build/onefile.py` → `CLASS_V2/놀이통합_CLASS_V2.html` : 같은 앱들을 **파일 하나**에 넣는다(약 39MB).
  패드에는 이 파일만 넘긴다. 시작 화면 → 타일을 누르면 같은 파일 안에서 앱이 화면 전체로 열리고,
  패드의 뒤로 가기 또는 왼쪽 아래 🏠 1초 누르기로 돌아온다. 파일끼리 링크로 넘어가지 않으므로 기기·여는 방법에 덜 탄다.
  묶음 목록은 `build/launcher/apps.py` 의 `CLASSES`.
- 앱 목록은 `build/launcher/apps.py` 한 곳에서 관리한다.

## 음성 — Supertonic 3 완전 로컬 모드

현재 완성된 일곱 앱은 API 키나 인터넷 호출 없이 로컬 Supertonic 3로 음성을 만든다.
기본 목소리는 한국어 여성 `F1`, 속도 0.95, 품질 10단계이며 설정은 `build/tts_config.json` 한 곳에서 관리한다.
모델 원본은 `%USERPROFILE%\.cache\supertonic3`에서 읽고, 앱에는 재생용 MP3만 내장한다.

```powershell
# 전체 과목의 기존 음성을 로컬 음성으로 처음 교체할 때
.\tts_local.cmd all --reset

# 이후 새 문장만 추가
.\tts_local.cmd all

# 한 과목만 생성하거나 특정 문장을 다시 생성
.\tts_local.cmd music
.\tts_local.cmd math --redo build\math\redo.txt
```

기존 과목 폴더의 `tts_math.py` 같은 명령도 같은 공통 로컬 엔진을 호출한다. 중간에 종료해도
한 묶음마다 저장하므로 다시 실행하면 이어서 만든다. 생성 이력과 공급자 정보는
`assets/tts_manifest.json`에 기록되어 서로 다른 공급자의 음성이 실수로 섞이지 않게 한다.

새 PC에서는 다음처럼 환경을 준비한다. MP3 변환용 `ffmpeg`가 PATH에 있어야 하며, Supertonic 3 모델은
`~/.cache/supertonic3`에 미리 받아 두거나 현재 PC의 캐시를 복사한다. 제작 중 모델을 자동 다운로드하지
않으므로 네트워크가 끊겨 있어도 동작하고, 모델 누락 시에는 합성을 시작하지 않는다.

```powershell
python -m venv .venv-supertonic
.\.venv-supertonic\Scripts\python.exe -m pip install -r build\requirements-tts.txt
```

Supertonic 모델의 OpenRAIL-M 이용 조건과 음성 스타일의 동의·사칭 금지 조건은 배포 전 함께 확인한다.

## 동화 넣고 빼기

```
build/include.json   ←  ["mermaid", "pigs3", "tortoise"]  원하는 조합으로 고친다
```

```bash
cd build
python build.py      #  → ../index_g.html
```

빌드가 알아서 하는 것 : 낱말이 DICT 에 있는지 검사(없으면 중단) · 동화끼리 겹치는 낱말 경고 ·
**미포함 동화의 음성 자동 제외** · 삽화 webp 변환 + ComfyUI 메타데이터 제거.

준비된 동화 (`build/stories/`):

| key | 제목 | 낱말 |
|---|---|---|
| cinderella | 👠 신데렐라 (현재 미포함) | 불 쥐 달 요정 호박 말 손 시계 구두 반지 |
| mermaid | 🧜 인어공주 (현재 포함·장당 2이미지) | 바다 인어 돌고래 돛단배 왕자 문어 발 성 하트 해 |
| pigs3 | 🐷 아기돼지 삼형제 (현재 포함·장당 2이미지) | 돼지 새 나무 집 늑대 문 불 물 밥 꽃 |
| tortoise | 🐢 토끼와 거북이 (현재 포함·장당 2이미지) | 토끼 거북이 해 산 나무 개미 달팽이 왕관 무지개 하트 |
| bremen | 🎸 브레멘 음악대 | 말 강아지 고양이 닭 달 집 기타 북 문 종 |

피노키오는 새 삽화로 다시 만들 예정이라 현재 프로젝트에서 제거했다. 현재 포함한 3편은 각 10장 이야기이며,
한 장의 낭독 중간에 그림이 한 번 바뀌어 편당 실제 이미지 20장을 사용한다. 앞 그림 A는 1~2번째 문장,
뒤 그림 B는 3~4번째 문장의 사건을 그린다. 같은 프롬프트에서 시드만 바꾼 후보를 A/B로 사용하지 않는다.

## 새 동화 만들기

1. `build/stories/<key>.py` 작성 — 기존 파일 형식 그대로 (TITLE·EMOJI·KEY·PAGES 10장).
   각 장에 `frame_prompts = [A, B]`를 둔다. A는 앞 문장, B는 뒤 문장의 사건을 분석해 행동·장소·시간·구도를
   적어도 하나 이상 확실히 바꾼다. 같은 장면을 말만 바꾸거나 시드만 바꾼 프롬프트는 허용하지 않는다.
   장마다 카메라·시간대·조명·색조도 다르게 지정한다.
   낱말은 반드시 `code.html` 의 DICT 에 있는 것으로.
2. 삽화 생성 (ComfyUI 켜 둘 것) : `python gen.py 1 <key>` → `assets/img/<key>/`
   기본 파일명은 `01_a_0.png`, `01_b_0.png`이다. 숫자를 2 이상 주면 A/B 각각에 후보가 추가된다.
   `validate.py --assets`는 A/B 프롬프트의 분리 여부와 두 파일의 존재를 함께 검사한다.
3. 음성 생성 : `python tts_extra.py <key>` → `assets/voice.json` 에 추가 (있는 문장은 건너뜀)
4. `include.json` 에 key 추가 → `python build.py`

## 폴더

```
build/            빌드 도구 (깃에 포함)
  code.html         앱 본체 (토큰 3개 자리에 빌드가 데이터 주입)
  build.py          조립
  gen.py            ComfyUI 삽화 생성 (qwen 2512 + Lightning 4step, 1024×768)
  tts_supertonic.py 공통 Supertonic 3 로컬 음성 엔진
  tts_config.json   목소리·속도·품질·출력 설정
  tts_extra.py      동화 음성 호환 실행기
  make_voice.mjs    기존 Node 명령 호환 실행기
  sheet.py          A/B 삽화 후보를 따로 고르는 시트 (후보 여러 장일 때만)
  stories/*.py      이야기 모듈
  include.json      담을 동화 목록
  picks.json        동화별 고른 삽화 번호
assets/           생성 자산 (깃 제외 — PNG 원본 67MB + voice.json 5.8MB)
index_g.html      빌드 결과 (깃 제외)
```

`assets/` 를 잃어버리면 : 삽화는 `gen.py`, 음성은 루트의 `tts_local.cmd all --reset`으로 재생성한다.
음성은 로컬에서 비용 없이 만들며, ComfyUI 삽화는 편당 약 10~20분 걸린다.

## 검사와 배포 빌드

```bash
python build/validate.py --assets  # 문제 구조·조사·음성 누락 검사
$env:STRICT_VOICE='1'             # PowerShell: 음성 누락 시 빌드 중단
python build/math/build_math.py
python build/science/build_science.py
python build/music/build_music.py
python build/art/build_art.py
python build/ai/build_ai.py
python build/coding/build_coding.py
```

`assets/` 와 완성 HTML은 용량 때문에 깃에서 제외된다. 다른 PC에서도 같은 결과를 재현하려면
이 폴더와 배포 HTML을 별도로 백업하고, 배포본에는 SHA-256 체크섬을 함께 보관한다.

## 주의 (한 번 밟은 함정들)

- **써보기 채점** : 채점 마스크는 `SCORE_W=0`(글자 심만). 표시용 굵기(GUIDE)로 채점하면
  완벽하게 따라 써도 coverage 상한이 0.46 이라 통과가 불가능하다.
- **자판 그리드** : `auto-fit` 필수. `auto-fill` 은 빈 트랙을 만들어 키를 좁게 가둔다.
- 음성 스타일을 바꾸면 과목마다 섞지 말고 `tts_local.cmd all --reset --voice F2`처럼 전체를 다시 만든다.
- 갤럭시탭은 dpr 2 라 CSS 뷰포트가 960×560. `--u` 는 setU() 가 계산해 CSS 변수로 넣는다.

## 공개 저장소 안내 — 라이선스와 자산

- 이 저장소의 **소스 코드와 문서**는 [MIT 라이선스](LICENSE)를 따른다.
- **그림·음성·완성 HTML은 들어 있지 않다**(`assets/`와 빌드 결과는 깃 제외). 이 저장소만으로는 앱을 바로 실행할 수 없고, 위 순서대로 삽화와 음성을 다시 만들어야 한다.
- 동화 다섯 편(브레멘 음악대·신데렐라·인어공주·아기돼지 삼형제·토끼와 거북이)은 퍼블릭 도메인 옛이야기(그림 형제·페로·안데르센·이솝 등)를 아이용 짧은 문장으로 다시 쓴 글이다.
- 음악 활동은 코드로 합성한 소리만 쓰며, 실제 동요나 상업 음원을 옮기지 않았다.
- 미술 앱의 명화는 빌드할 때 Art Institute of Chicago API에서 `is_public_domain=true`인 CC0 작품만 받아 쓴다. 저장소에는 이미지가 없다.
- 안내 음성은 로컬 [Supertonic 3](https://huggingface.co/Supertone/supertonic-3)(OpenRAIL-M)로 만든다. 모델과 생성 음성은 저장소에 없다.
- 삽화는 로컬 ComfyUI의 Qwen-Image 모델로 만든다(`build/gen.py`, `build/wf_template.json`).
- 아이의 이름·사진·목소리·학습 기록은 저장소에 없다. 앱 코드(JS·HTML)에는 외부로 데이터를 보내는 코드(`fetch`·XHR·WebSocket)가 없다.
