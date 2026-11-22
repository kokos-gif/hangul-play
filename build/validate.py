"""일곱 앱의 콘텐츠 구조와 선택형 문항을 빠르게 검사한다.

    python build/validate.py
    python build/validate.py --assets   # 현재 음성 캐시의 누락도 검사
"""
import importlib.util
import collections
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"
ERRORS = []


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check(ok, message):
    if not ok:
        ERRORS.append(message)


math = load("math_content_validate", BUILD / "math" / "content.py")
science = load("science_content_validate", BUILD / "science" / "content.py")
music = load("music_content_validate", BUILD / "music" / "content.py")
art = load("art_content_validate", BUILD / "art" / "content.py")
ai = load("ai_content_validate", BUILD / "ai" / "content.py")
coding = load("coding_content_validate", BUILD / "coding" / "content.py")

# 한글: 99개 낱말(기존 69 + 만 7세 확장 30), 무작위 시작, 현재 동화 3편의 2장면 구성
hangul_source = (BUILD / "code.html").read_text(encoding="utf-8")
quiz_start = hangul_source.index("const QUIZ = [")
quiz_end = hangul_source.index("];", quiz_start)
hangul_words = re.findall(r"'([^']+)'", hangul_source[quiz_start:quiz_end])
check(len(hangul_words) == 99 and len(hangul_words) == len(set(hangul_words)),
      f"한글 낱말은 중복 없이 99개여야 합니다: {len(hangul_words)}개")
check("Math.random()" in hangul_source[quiz_end:quiz_end + 400],
      "한글 낱말 목록이 로딩 때 무작위로 섞이지 않습니다.")
check("setTimeout(() => {" in hangul_source and "nextWriteWord();" in hangul_source,
      "낱말 쓰기 통과 후 자동 진행 코드가 없습니다.")
hangul_include = json.loads((BUILD / "include.json").read_text(encoding="utf-8"))
check(hangul_include == ["mermaid", "pigs3", "tortoise"],
      f"현재 한글 동화 구성이 다릅니다: {hangul_include}")
hangul_stories = {}
for story_key in hangul_include:
    story = load("hangul_story_validate_" + story_key, BUILD / "stories" / f"{story_key}.py")
    hangul_stories[story_key] = story
    check(len(story.PAGES) == 10 and getattr(story, "FRAMES", 1) == 2,
          f"{story_key}는 10장·장당 2이미지 구성이어야 합니다.")
    for page in story.PAGES:
        frame_prompts = page.get("frame_prompts", [])
        check(len(frame_prompts) == 2 and frame_prompts[0] != frame_prompts[1],
              f"{story_key}/{page['n']} 앞·뒤 장면 프롬프트가 분리되지 않았습니다.")
        if len(frame_prompts) == 2:
            words_a = set(re.findall(r"[a-z]+", frame_prompts[0].lower()))
            words_b = set(re.findall(r"[a-z]+", frame_prompts[1].lower()))
            overlap = len(words_a & words_b) / max(1, len(words_a | words_b))
            check(overlap < .7,
                  f"{story_key}/{page['n']} 앞·뒤 프롬프트가 너무 비슷합니다: {overlap:.0%}")
guide_match = re.search(r"const PEN\s*=\s*[0-9.]+,\s*GUIDE\s*=\s*([0-9.]+)", hangul_source)
check(guide_match is not None and float(guide_match.group(1)) <= 0.02,
      "한글 따라쓰기 안내선이 다시 두꺼워졌습니다.")


def run_subject_validator(label, path):
    """완성 HTML까지 보는 과목별 정밀 검사를 같은 명령에서 실행한다."""
    result = subprocess.run(
        [sys.executable, "-X", "utf8", str(path)],
        cwd=ROOT, capture_output=True, text=True, encoding="utf-8",
    )
    if result.returncode:
        detail = (result.stdout + result.stderr).strip().replace("\n", " / ")
        ERRORS.append(f"{label} 정밀 검사 실패: {detail}")


run_subject_validator("AI", BUILD / "ai" / "validate_ai.py")
run_subject_validator("코딩", BUILD / "coding" / "validate_coding.py")

# 갤럭시탭 Advanced2(안드로이드 8.1)의 Emoji 5 글꼴보다 늦게 추가된
# 그림문자는 □로 깨질 수 있다. 프로젝트에서 실제로 발견된 문자들을 회귀 방지한다.
POST_EMOJI5 = set("🟡🟢🟥🟦🟫🤏🥵🦮🦺🧊🧩🧪🧭🧱🧸🧼🧽🪆🪑🪞🪟🪨🪵🪽🫥🫧"
                  "🧲🧈🧂🧁🧃🧴🧶🧵🧹🧯🦷🦠🦚🦜🦘🦢🪣🪙🦴🥽🧻🧺🦩🦥🦦🦨🪱🪲🪳🪴🫐🫑")  # 이모지 11 이후
emoji_sources = [
    *BUILD.glob("*/content.py"), *BUILD.glob("*/engines.js"), BUILD / "math" / "numsense.js", BUILD / "mind" / "mind.js",
    *BUILD.glob("*/build_*.py"), BUILD / "math" / "code.html",
    *BUILD.glob("science3/*/content.py"), BUILD / "science3" / "common.js", BUILD / "ai" / "teach.js",
]
for path in emoji_sources:
    if not path.exists():
        continue
    found = sorted(POST_EMOJI5.intersection(path.read_text(encoding="utf-8")))
    check(not found, f"구형 태블릿 비호환 이모지 {''.join(found)}: {path.relative_to(ROOT)}")

# 수학: 데이터 개수와 한국어 조사 생성 규칙
check(len(math.BORROW) == 8, "수학 받아내림 라운드는 8개여야 합니다.")
for item in math.BORROW:
    divisor = math.SINO[item["b"] - 1]
    check(f"빼기 {math.eun(divisor)} " in item["fact"],
          f"수학 받아내림 조사 오류: {item['fact']}")
check(len(math.utterances()) == len(set(math.utterances())), "수학 발화가 중복되었습니다.")
check(len(math.FEED) == 8 and len({item["who"] for item in math.FEED}) == 8,
      "수학 먹이 주기는 서로 다른 캐릭터 8개여야 합니다.")
check(len(math.SPLIT_THEMES) == 8 and len({item["item"] for item in math.SPLIT_THEMES}) == 8,
      "수학 접시 나누기는 서로 다른 과일 8종이어야 합니다.")
check(len(math.ANSWER) == 21, "수학 정답 발화는 0~20까지 있어야 합니다.")
math_source = (BUILD / "math" / "code.html").read_text(encoding="utf-8")
check("if(!sec.seq) shuffle(G.roundOrder)" in math_source and "ENGINES[G.sec.id](problem" in math_source,
      "수학 1·2단계 메뉴의 라운드 순서가 무작위화되지 않았습니다.")
# 수학 레벨 3 (모양·규칙) : 10과정 × 8판, 학습궤적 순서(seq)·재출제(redo)·화면 밖 놀이·엔진 등록
l3_rows = re.findall(r"\{id:'(\w+)',\s*level:3,[^}]*rounds:8,[^}]*seq:true, redo:true\}", math_source)
check(len(l3_rows) == 10, f"수학 레벨 3 과정은 seq·redo 가 붙은 10개여야 합니다: {len(l3_rows)}개")
math_engines = (BUILD / "math" / "engines.js").read_text(encoding="utf-8")
for sid in l3_rows:
    check(f"ENGINES.{sid} = function" in math_engines, f"수학 레벨 3 엔진이 없습니다: {sid}")
check(len(math.INTRO3) == 10 and len(math.HOME3) == 10, "수학 레벨 3 안내·화면 밖 놀이는 10개씩이어야 합니다.")
check(len(math.INTRO + math.INTRO2 + math.INTRO3) == 30, "수학 1~3단계 안내 문장은 30개여야 합니다.")
# 수학 레벨 4 (수 감각) : 3과정 × 8판, seq·redo, 엔진은 numsense.js, home 은 HOMES 10~12번
l4_rows = re.findall(r"\{id:'(\w+)',\s*level:4,[^}]*rounds:8,[^}]*intro:(\d+), home:(\d+), seq:true, redo:true(?:, wide:true)?\}",
                     math_source)
check(len(l4_rows) == 3, f"수학 레벨 4 과정은 seq·redo 가 붙은 3개여야 합니다: {len(l4_rows)}개")
math_l4 = (BUILD / "math" / "numsense.js").read_text(encoding="utf-8")
for sid, intro, home in l4_rows:
    check(f"ENGINES.{sid} = function" in math_l4, f"수학 레벨 4 엔진이 없습니다: {sid}")
    check(int(intro) < len(math.INTRO + math.INTRO2 + math.INTRO3 + math.INTRO4) and int(home) < len(math.HOMES),
          f"수학 레벨 4 안내·집에서 해 보기 번호가 범위를 벗어났습니다: {sid}")
check(len(math.INTRO4) == 3 and len(math.HOME4) == 3 and math.HOMES == math.HOME3 + math.HOME4,
      "수학 레벨 4 안내·화면 밖 놀이는 3개씩이어야 합니다.")
check(len(math.BOARD) == 8 and len(math.LINE) == 8 and len(math.STORY4) == 8, "수학 레벨 4 과정은 8판씩이어야 합니다.")
STORY_ANS = {"add": lambda r: r["total"] - r["start"], "sep": lambda r: r["start"] - r["left"],
             "cmp": lambda r: r["big"] - r["small"], "part": lambda r: r["whole"] - r["red"],
             "start": lambda r: r["total"] - r["added"]}
for item in math.STORY4 + list(math.STORY4_EASY.values()):
    check(item["ans"] == STORY_ANS[item["t"]](item) and item["eq"].count("▢") == 1,
          f"수학 이야기 문제 답·식이 맞지 않습니다: {item['text']}")
check(set(math.STORY4_EASY) == {item["t"] for item in math.STORY4}, "수학 이야기 문제 유형마다 쉬운 변형이 있어야 합니다.")
for row in math.BOARD:
    check(set(row["die"]) <= set(math.L4["go"]) and 0 <= row["start"] < row["n"], f"수학 숫자길 판 설정 오류: {row}")
check('"numsense.js"' in (BUILD / "math" / "build_math.py").read_text(encoding="utf-8"),
      "수학 레벨 4 엔진이 빌드에 포함되지 않습니다.")
check("http" not in math_l4, "수학 레벨 4 엔진에 외부 주소가 있습니다.")
check("/*__SHAPES_JS__*/" in math_source and "/*__SHAPES_CSS__*/" in math_source,
      "수학 레벨 3 엔진·스타일 삽입 자리가 없습니다.")
check("http" not in math_engines.replace("http://www.w3.org/2000/svg", ""),
      "수학 레벨 3 엔진에 외부 주소가 있습니다.")
check("countAlong(" not in math_source, "수학 정답 뒤 전수 카운트 연출이 남아 있습니다.")
check("speechSynthesis.speak" not in math_source and "id=\"welcomeBtn\"" in math_source,
      "수학 환영 음성이 로컬 음성 전용 시작 버튼을 사용하지 않습니다.")
check("border-radius:50%" in math_source and "D.splitThemes" in math_source,
      "수학 접시 모양 또는 과일·캐릭터 테마가 적용되지 않았습니다.")
check("speak(D.answer[ans]" in math_source,
      "수학 이야기 계산 정답을 바로 읽는 코드가 없습니다.")

# 과학: 1·2단계 각 10과정, 과정별 8회, 실제 조작형 실험 데이터
science_engines = {
    "mix", "float", "melt", "grow", "biomimic", "weather", "sunshade",
    "shadow_lab", "force", "vibration", "material", "waterway", "habitat",
    "weather_chart", "shelter", "ramp", "light", "signal", "traits", "dam",
}
check(len(science.SECTORS) == 20, "과학 과정은 20개여야 합니다.")
check(sum(sector.get("level") == 1 for sector in science.SECTORS) == 10 and
      sum(sector.get("level") == 2 for sector in science.SECTORS) == 10,
      "과학 단계별 과정은 각각 10개여야 합니다.")
keys = [sector["key"] for sector in science.SECTORS]
check(len(keys) == len(set(keys)), "과학 섹터 key가 중복되었습니다.")
check({sector["engine"] for sector in science.SECTORS} == science_engines,
      "과학 20과정의 실험 엔진 연결을 확인하세요.")
for sector in science.SECTORS:
    check(sector["engine"] in science_engines,
          f"알 수 없는 과학 엔진: {sector['key']}/{sector['engine']}")
    check(len(sector["rounds"]) == 8, f"과학 {sector['key']} 라운드는 8개여야 합니다.")
    for index, item in enumerate(sector["rounds"], 1):
        where = f"과학 {sector['key']} {index}번"
        engine = sector["engine"]
        check(bool(item.get("q")) and bool(item.get("fact")), f"{where} 안내·관찰 문장이 필요합니다.")
        if engine == "mix":
            check(item["a"] in science.COLORS and item["b"] in science.COLORS and
                  item["result"] in science.COLORS and item["a"] != item["b"],
                  f"{where} 비커 색 혼합을 확인하세요.")
        elif engine == "float":
            check(isinstance(item["floats"], bool) and bool(item["obj"]) and bool(item["shape"]),
                  f"{where} 뜨기·가라앉기 예상을 확인하세요.")
        elif engine == "melt":
            check(0 < item["coolRate"] < item["warmRate"] <= 10,
                  f"{where} 얼음 녹는 속도를 확인하세요.")
        elif engine == "grow":
            check(isinstance(item["startWater"], bool) and isinstance(item["startLight"], bool),
                  f"{where} 식물 시작 조건을 확인하세요.")
        elif engine == "biomimic":
            check(item["answer"] in item["opts"] and len(item["opts"]) == len(set(item["opts"])) == 3,
                  f"{where} 생체 모방 부품을 확인하세요.")
        elif engine == "weather":
            check(-20 <= item["temp"] <= 45 and 0 <= item["wind"] <= 3 and
                  0 <= item["rain"] <= 3 and 0 <= item["cloud"] <= 3,
                  f"{where} 기상 관측값을 확인하세요.")
        elif engine == "sunshade":
            check(item["sun"] > item["shade"], f"{where} 햇빛·그늘 온도를 확인하세요.")
        elif engine == "shadow_lab":
            check(item["target"] in {"bigger", "smaller", "left", "right"},
                  f"{where} 그림자 조작 목표를 확인하세요.")
        elif engine == "force":
            check(0 < item["weak"] < item["strong"], f"{where} 밀기 힘의 세기를 확인하세요.")
        elif engine == "vibration":
            check(100 <= item["freq"] <= 1000, f"{where} 진동 주파수를 확인하세요.")
        elif engine == "material":
            check(all(bool(item[name]) for name in ("material", "bend", "press", "water")),
                  f"{where} 재료 시험 결과를 확인하세요.")
        elif engine == "waterway":
            check(len(item["path"]) == 3 and all(turn in {-1, 1} for turn in item["path"]),
                  f"{where} 물길 방향을 확인하세요.")
        elif engine == "habitat":
            check(len(item["needs"]) == 3 and set(item["needs"]) <= set(item["options"]) and
                  len(item["options"]) == len(set(item["options"])),
                  f"{where} 서식지 자원을 확인하세요.")
        elif engine == "weather_chart":
            check(len(item["days"]) == 4 and set(item["days"]) <=
                  {"sun", "cloud", "rain", "wind", "warm", "mild", "cold"},
                  f"{where} 나흘 날씨 기록을 확인하세요.")
        elif engine == "shelter":
            check(set(item["required"]) <= set(item["options"]) and len(item["required"]) >= 2,
                  f"{where} 날씨 집의 필수 부품을 확인하세요.")
        elif engine == "ramp":
            check(0 < item["low"] < item["high"], f"{where} 경사로 거리를 확인하세요.")
        elif engine == "light":
            check(len(item["samples"]) == 3 and all(0 <= amount <= 1 for _, amount in item["samples"]),
                  f"{where} 빛 투과 재료를 확인하세요.")
        elif engine == "signal":
            check(3 <= len(item["seq"]) <= 5 and set(item["seq"]) <= {"light", "sound"},
                  f"{where} 빛·소리 신호를 확인하세요.")
        elif engine == "traits":
            check(len(item["parent1"]) == len(item["parent2"]) == len(item["child"]) == 3 and
                  item["child"] != item["parent1"] and item["child"] != item["parent2"],
                  f"{where} 부모·새끼 특징을 확인하세요.")
        elif engine == "dam":
            check(1 <= item["target"] <= 3, f"{where} 비버 댐 목표를 확인하세요.")
check(len(science.utterances()) == len(set(science.utterances())), "과학 발화가 중복되었습니다.")
science_source = (BUILD / "science" / "code.html").read_text(encoding="utf-8")
check("rounds:sec.seq?sec.rounds.slice():shuffle(sec.rounds.slice())" in science_source and
      "localStorage.setItem(DONE_KEY+ACTIVE_LEVEL" in science_source and "class=\"leveltab" in science_source,
      "과학 단계별 기록 또는 실험 순서 무작위화가 없습니다.")
science_html_path = ROOT / "science.html"
if science_html_path.exists():
    science_html = science_html_path.read_text(encoding="utf-8")
    check("speechSynthesis.speak" not in science_html and "SpeechSynthesisUtterance" not in science_html,
          "과학 완성 파일에 기기 내장 TTS 경로가 남아 있습니다.")
    check("fetch(" not in science_html and "XMLHttpRequest" not in science_html and "WebSocket" not in science_html,
          "과학 완성 파일에 네트워크 호출 경로가 남아 있습니다.")
    check(all(f"ENGINES.{engine}=" in science_html for engine in science_engines),
          "과학 완성 파일에 누락된 실험 엔진이 있습니다.")

# 음악: 1·2단계 각 10과정, 과정별 8활동, 연주·듣기·창작 엔진 데이터
music_engines = {
    "tapbeat", "stopgo", "echo", "piano_free", "piano_path", "melody_echo",
    "strings", "timbre", "expression", "melody_compose", "piano_order",
    "contour_path", "answer_phrase", "instrument_detective", "ensemble", "meter",
    "ostinato", "expression_lab", "concert",
}
check(len(music.SECTORS) == 20, "음악 과정은 20개여야 합니다.")
check(sum(sector.get("level") == 1 for sector in music.SECTORS) == 10 and
      sum(sector.get("level") == 2 for sector in music.SECTORS) == 10,
      "음악 단계별 과정은 각각 10개여야 합니다.")
music_keys = [sector["key"] for sector in music.SECTORS]
check(len(music_keys) == len(set(music_keys)), "음악 섹터 key가 중복되었습니다.")
check({sector["engine"] for sector in music.SECTORS} == music_engines,
      "음악 20과정의 엔진 연결을 확인하세요.")
for sector in music.SECTORS:
    check(len(sector["rounds"]) == 8, f"음악 {sector['key']} 라운드는 8개여야 합니다.")
    for index, item in enumerate(sector["rounds"], 1):
        where = f"음악 {sector['key']} {index}번"
        if sector["engine"] == "echo":
            keys = [tuple(pattern) for pattern in item["opts"]]
            check(tuple(item["p"]) in keys and len(keys) == len(set(keys)), f"{where} 리듬 보기를 확인하세요.")
        elif sector["engine"] == "stopgo":
            check(len(item["seq"]) == 8 and set(item["seq"]) == {0, 1}, f"{where} 소리·쉼 배열을 확인하세요.")
        elif sector["engine"] in {"piano_path", "melody_echo", "contour_path"}:
            check(3 <= len(item["notes"]) <= 5 and all(0 <= note <= 7 for note in item["notes"]),
                  f"{where} 멜로디 음 범위를 확인하세요.")
        elif sector["engine"] == "piano_free":
            check(4 <= item["min_taps"] <= 8, f"{where} 자유 건반 횟수를 확인하세요.")
        elif sector["engine"] == "strings":
            check(2 <= len(item["strings"]) <= 5 and all(0 <= string <= 4 for string in item["strings"]),
                  f"{where} 기타줄 순서를 확인하세요.")
        elif sector["engine"] == "timbre":
            check(item["instrument"] in item["opts"] and len(set(item["opts"])) == 3,
                  f"{where} 악기 음색 보기를 확인하세요.")
        elif sector["engine"] == "expression":
            expected = {"tempo": {"slow", "fast"}, "dynamics": {"soft", "loud"}}
            check(item["kind"] in expected and item["ans"] in expected.get(item["kind"], set()),
                  f"{where} 빠르기·세기 정답을 확인하세요.")
        elif sector["engine"] in {"melody_compose", "concert"}:
            check(3 <= item["min"] <= item["max"] <= 6 and
                  3 <= len(set(item["allowed"])) <= 5 and all(0 <= note <= 7 for note in item["allowed"]),
                  f"{where} 멜로디 만들기 범위를 확인하세요.")
        elif sector["engine"] == "piano_order":
            check(0 <= item["target"] <= 7, f"{where} 목표 건반을 확인하세요.")
        elif sector["engine"] == "answer_phrase":
            check(len(item["question"]) == 3 and item["length"] == 3 and
                  all(0 <= note <= 7 for note in item["question"] + item["allowed"]),
                  f"{where} 질문·대답 가락을 확인하세요.")
        elif sector["engine"] == "instrument_detective":
            check(item["mode"] in {"family", "method"} and len(set(item["opts"])) == 3,
                  f"{where} 악기 탐정 보기를 확인하세요.")
        elif sector["engine"] == "ensemble":
            check(item["role"] in {"melody", "rhythm", "bass"} and item["ans"] in item["opts"] and
                  len(set(item["opts"])) == 3, f"{where} 합주 역할을 확인하세요.")
        elif sector["engine"] == "meter":
            check(item["beats"] in {2, 3, 4}, f"{where} 박자 묶음을 확인하세요.")
        elif sector["engine"] == "ostinato":
            check(2 <= len(item["base"]) <= 4 and 3 <= len(set(item["allowed"])) <= 4 and
                  4 <= item["min_taps"] <= 6, f"{where} 반복 반주 구성을 확인하세요.")
        elif sector["engine"] == "expression_lab":
            check(item["target"] in {"fast", "slow", "loud", "soft"} and 3 <= len(item["notes"]) <= 4,
                  f"{where} 음악 표정 목표를 확인하세요.")
check(len(music.utterances()) == len(set(music.utterances())), "음악 발화가 중복되었습니다.")
music_build_source = (BUILD / "music" / "build_music.py").read_text(encoding="utf-8")
check("rounds: shuffle(sec.rounds.slice())" in music_build_source,
      "음악 과정 재진입 때 라운드 순서를 섞는 코드가 없습니다.")
check("leveltab" in music_build_source and "musicDone' + ACTIVE_LEVEL" in music_build_source,
      "음악 단계 탭 또는 단계별 진행 기록이 없습니다.")
music_html_path = ROOT / "music.html"
if music_html_path.exists():
    music_html = music_html_path.read_text(encoding="utf-8")
    check("speechSynthesis.speak" not in music_html and "SpeechSynthesisUtterance" not in music_html,
          "음악 완성 파일에 기기 내장 TTS 경로가 남아 있습니다.")
    check("fetch(" not in music_html and "XMLHttpRequest" not in music_html and "WebSocket" not in music_html,
          "음악 완성 파일에 네트워크 호출 경로가 남아 있습니다.")
    check("class=\"piano\"" not in music_html and "function makePiano" in music_html,
          "음악 건반은 정적 이미지가 아닌 코드 생성 UI여야 합니다.")

# 미술: 퍼블릭 도메인 명화 20점, 1·2단계 각 10영역, 감상과 드로잉 구조
check(len(art.ARTWORKS) == 20, "미술 명화는 20점이어야 합니다.")
art_ids = [item["id"] for item in art.ARTWORKS.values()]
check(len(art_ids) == len(set(art_ids)), "미술 작품 ID가 중복되었습니다.")
check(len(art.SECTORS) == 20, "미술 영역은 20개여야 합니다.")
check(sum(sector.get("level", 1) == 1 for sector in art.SECTORS) == 10 and
      sum(sector.get("level", 1) == 2 for sector in art.SECTORS) == 10,
      "미술 단계별 영역은 각각 10개여야 합니다.")
art_keys = [sector["key"] for sector in art.SECTORS]
check(len(art_keys) == len(set(art_keys)), "미술 영역 key가 중복되었습니다.")
check({sector["engine"] for sector in art.SECTORS} == {"memory", "palette", "quiz", "compare", "curate", "studio"},
      "미술 엔진 구성을 확인하세요.")
used_art = set()
art_uses = collections.Counter()
for sector in art.SECTORS:
    expected_rounds = 8 if sector.get("level", 1) == 1 else 6
    check(len(sector["rounds"]) == expected_rounds,
          f"미술 {sector['key']} 라운드는 {expected_rounds}개여야 합니다.")
    for index, item in enumerate(sector["rounds"], 1):
        where = f"미술 {sector['key']} {index}번"
        if sector["engine"] in {"compare", "curate"}:
            check(item["a"] in art.ARTWORKS and item["b"] in art.ARTWORKS and item["a"] != item["b"],
                  f"{where} 비교 작품을 확인하세요.")
            used_art.update([item["a"], item["b"]])
            art_uses.update([item["a"], item["b"]])
        else:
            check(item["art"] in art.ARTWORKS, f"{where} 작품 key가 없습니다.")
            used_art.add(item["art"])
            art_uses.update([item["art"]])
        if sector["engine"] == "studio":
            check(bool(item.get("guide")) and bool(item.get("q")) and bool(item.get("fact")),
                  f"{where} 드로잉 안내를 확인하세요.")
            check(8 <= item.get("brush", 0) <= 48, f"{where} 펜 굵기를 확인하세요.")
        elif sector["engine"] != "curate":
            values = [option["value"] for option in item["opts"]]
            check(len(values) == 3 and len(values) == len(set(values)) and item["ans"] in values,
                  f"{where} 정답·보기 구성을 확인하세요.")
check(used_art == set(art.ARTWORKS), "미술 명화 20점이 콘텐츠에서 모두 사용되어야 합니다.")
check(art_uses["wave"] <= sum(art_uses.values()) / len(art_uses),
      "호쿠사이 큰 파도 작품이 평균보다 자주 등장합니다.")
check(len(art.utterances()) == len(set(art.utterances())), "미술 발화가 중복되었습니다.")

# 현재 프로젝트에는 외부 유료 TTS 호출 경로가 남아 있으면 안 된다.
tts_sources = [
    ROOT / "README.md", BUILD / "make_voice.mjs", BUILD / "tts_extra.py",
    BUILD / "tts_supertonic.py", *BUILD.glob("*/tts_*.py"),
]
for path in tts_sources:
    source = path.read_text(encoding="utf-8").lower()
    for forbidden in ("elevenlabs", "api.elevenlabs.io", "xi-api-key"):
        check(forbidden not in source,
              f"외부 TTS 참조가 남아 있습니다({forbidden}): {path.relative_to(ROOT)}")

# 선택 사항: 자산이 있는 제작 환경에서는 필요한 음성이 모두 있는지 확인
if "--assets" in sys.argv:
    manifest_path = ROOT / "assets" / "tts_manifest.json"
    check(manifest_path.exists(), f"로컬 TTS 제작 이력이 없습니다: {manifest_path}")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8")) if manifest_path.exists() else {}
    check(manifest.get("provider") == "supertonic3", "TTS 공급자가 Supertonic 3가 아닙니다.")
    check(manifest.get("local_only") is True, "TTS가 완전 로컬 모드로 기록되지 않았습니다.")
    check(manifest.get("api_key_required") is False, "TTS 제작 이력에 API 키 사용이 기록되어 있습니다.")

    story_picks = json.loads((BUILD / "picks.json").read_text(encoding="utf-8"))
    for story_key, story in hangul_stories.items():
        for page in story.PAGES:
            picked = story_picks.get(story_key, {}).get(page["n"], 0)
            if page.get("frame_prompts"):
                va = int(picked.get("a", 0)) if isinstance(picked, dict) else 0
                vb = int(picked.get("b", 0)) if isinstance(picked, dict) else 0
                first = ROOT / "assets" / "img" / story_key / f"{page['n']}_a_{va}.png"
                second = ROOT / "assets" / "img" / story_key / f"{page['n']}_b_{vb}.png"
                check(first.exists(), f"{story_key}/{page['n']} 전반부 이미지가 없습니다: {first.name}")
                check(second.exists(), f"{story_key}/{page['n']} 후반부 이미지가 없습니다: {second.name}")
            else:
                candidates = sorted((ROOT / "assets" / "img" / story_key).glob(f"{page['n']}_*.png"))
                check(len(candidates) >= 2,
                      f"{story_key}/{page['n']} 장면 전환용 이미지가 두 장 이상 필요합니다.")
    hangul_html_path = ROOT / "index_g.html"
    check(hangul_html_path.exists(), f"한글 완성 파일이 없습니다: {hangul_html_path}")
    if hangul_html_path.exists():
        embedded_frames = hangul_html_path.read_text(encoding="utf-8").count("data:image/webp;base64,")
        check(embedded_frames == 60, f"한글 동화 삽화는 60장이 내장되어야 합니다: {embedded_frames}장")

    voice_specs = [
        ("한글", None, "voice.json", "hangul"),
        ("수학", math.utterances(), "voice_math.json", "math"),
        ("과학", science.utterances(), "voice_science.json", "science"),
        ("음악", music.utterances(), "voice_music.json", "music"),
        ("미술", art.utterances(), "voice_art.json", "art"),
        ("AI", ai.utterances(), "voice_ai.json", "ai"),
        ("코딩", coding.utterances(), "voice_coding.json", "coding"),
    ]
    for label, wanted, filename, subject in voice_specs:
        path = ROOT / "assets" / filename
        check(path.exists(), f"{label} 음성 파일이 없습니다: {path}")
        if path.exists():
            voice = json.loads(path.read_text(encoding="utf-8"))
            if wanted is not None:
                missing = [text for text in wanted if text not in voice]
                check(not missing, f"{label} 음성 {len(missing)}개 누락: {missing[:3]}")
            invalid = [text for text, audio in voice.items()
                       if not isinstance(audio, str) or not audio.startswith("data:audio/mpeg;base64,")]
            check(not invalid, f"{label} MP3 형식 오류 {len(invalid)}개: {invalid[:3]}")
            info = manifest.get("subjects", {}).get(subject, {})
            check(info.get("status") == "complete" and info.get("complete") == len(voice),
                  f"{label} TTS 제작 이력이 완료 상태가 아닙니다.")
    art_meta_path = ROOT / "assets" / "artworks.json"
    check(art_meta_path.exists(), f"미술 작품 출처 파일이 없습니다: {art_meta_path}")
    if art_meta_path.exists():
        art_meta = json.loads(art_meta_path.read_text(encoding="utf-8"))
        for key, item in art.ARTWORKS.items():
            record = art_meta.get(key, {})
            image_license = str(record.get("image_license", "")).lower()
            check(record.get("id") == item["id"] and record.get("is_public_domain") is True and
                  ("public domain" in image_license or "cc0" in image_license),
                  f"미술 작품 출처 검증 실패: {key}")
            check((ROOT / "assets" / "img" / "art" / f"{key}.jpg").exists(),
                  f"미술 작품 이미지가 없습니다: {key}.jpg")

# 과학 v3.0 분야별 앱 : 각 10과정(1·2단계 5개씩)·과정별 8판, 엔진 존재, NGSS 수행기대 빠짐없이
SCI3_REQUIRED = {
    "matter": ["2-PS1-1", "2-PS1-2", "2-PS1-3", "2-PS1-4"],
    "physics": ["K-PS2-1", "K-PS2-2", "K-PS3-1", "1-PS4-1", "1-PS4-2", "1-PS4-3", "1-PS4-4"],
    "life": ["K-LS1-1", "K-ESS3-1", "1-LS1-1", "1-LS1-2", "1-LS3-1", "2-LS2-1", "2-LS2-2", "2-LS4-1"],
    "earth": ["K-ESS2-1", "K-ESS3-2", "1-ESS1-1", "1-ESS1-2", "2-ESS1-1", "2-ESS2-1", "2-ESS2-2", "2-ESS2-3"],
    "eng": ["K-2-ETS1-1", "K-2-ETS1-2", "K-2-ETS1-3", "K-PS3-2", "K-ESS2-2", "K-ESS3-3"],
    "basic": ["SEP 2", "SEP 3", "SEP 4", "SEP 5", "SEP 7", "CCC 1", "CCC 2"],
}
sci3_engine_src = (BUILD / "science" / "engines.js").read_text(encoding="utf-8") +     (BUILD / "science3" / "common.js").read_text(encoding="utf-8")
sci3_done = []
for content_path in sorted((BUILD / "science3").glob("*/content.py")):
    key = content_path.parent.name
    mod = load(f"sci3_{key}_validate", content_path)
    secs = mod.SECTORS
    check(len(secs) == 10 and sum(s["level"] == 1 for s in secs) == 5, f"과학 v3 {key}: 10과정·단계별 5개여야 합니다.")
    check(len({s["key"] for s in secs}) == 10, f"과학 v3 {key}: 과정 key 가 겹칩니다.")
    for sec in secs:
        check(len(sec["rounds"]) == 8, f"과학 v3 {key}/{sec['key']}: 판은 8개여야 합니다.")
        check(bool(sec.get("home")), f"과학 v3 {key}/{sec['key']}: 집에서 해 보기가 없습니다.")
        for rd in sec["rounds"]:
            eng = rd.get("eng", sec["engine"])
            check(f"ENGINES.{eng}=" in sci3_engine_src or f"ENGINES.{eng} =" in sci3_engine_src,
                  f"과학 v3 {key}/{sec['key']}: 엔진 {eng} 이 없습니다.")
    standards = " ".join(s["standard"] for s in secs)
    for pe in SCI3_REQUIRED.get(key, []):
        check(pe in standards, f"과학 v3 {key}: 수행기대 {pe} 를 다루는 과정이 없습니다.")
    check(len(mod.utterances()) == len(set(mod.utterances())), f"과학 v3 {key}: 발화가 겹칩니다.")
    sci3_done.append(f"{key} {len(mod.utterances())}발화")

# 통합 시작 화면 : 앱 목록이 읽히고, 기록을 남기는 앱은 과정 key 가 겹치지 않는지(공용 기록 키 공유 앱 포함)
# 마음과 생활 v1.0 : 4과정 × 8판, 엔진 등록, 정답 번호 범위, 보기마다 읽어 줄 이름
mind = load("mind_content_validate", BUILD / "mind" / "content.py")
mind_js = (BUILD / "mind" / "mind.js").read_text(encoding="utf-8")
check(len(mind.SECTORS) == 4 and all(len(s["rounds"]) == 8 and s["home"] and s["seq"] for s in mind.SECTORS),
      "마음과 생활은 4과정 × 8판이고 과정마다 집에서 해 보기가 있어야 합니다.")
for s in mind.SECTORS:
    for r in s["rounds"]:
        check(f"ENGINES.{r['eng']} = function" in mind_js, f"마음과 생활 엔진이 없습니다: {r['eng']}")
        if "opts" in r:
            check(r["a"] and all(0 <= i < len(r["opts"]) for i in r["a"]) and all(len(o) == 2 and o[1] for o in r["opts"]),
                  f"마음과 생활 보기·정답 번호 오류: {r['q']}")
            check(len(r["a"]) < len(r["opts"]) or not r["multi"], f"마음과 생활 '모두 고르기'에 틀린 보기가 없습니다: {r['q']}")
            check(all(int(k) not in r["a"] for k in r["why"]), f"마음과 생활 정답에 '틀린 까닭'이 붙었습니다: {r['q']}")
        if r["eng"] == "gonogo":
            check(set(r["go"]).isdisjoint(r["nogo"]) and r["ms"] >= 900, f"마음과 생활 누르기·참기 설정 오류: {r['q']}")
check(len(mind.utterances()) == len(set(mind.utterances())), "마음과 생활 발화가 중복되었습니다.")
check("http" not in mind_js, "마음과 생활 엔진에 외부 주소가 있습니다.")
launcher = load("launcher_apps_validate", BUILD / "launcher" / "apps.py")
launcher_apps = launcher.apps()
launcher_src = (BUILD / "launcher" / "launcher.html").read_text(encoding="utf-8")
check("function openApp(" in launcher_src and "addEventListener('popstate'" in launcher_src,
      "시작 화면의 한 파일 모드(앱을 파일 안에서 열고 뒤로 가기로 닫기)가 없습니다.")
check(all(f in {a["file"] for a in launcher_apps} for files in launcher.CLASSES.values() for f in files),
      "묶음(CLASSES)에 시작 화면 목록에 없는 앱이 있습니다.")
check(len(launcher_apps) >= 14, f"시작 화면 앱이 모자랍니다: {len(launcher_apps)}개")
by_store = collections.defaultdict(list)
for app in launcher_apps:
    if app["store"]:
        check(bool(app["sectors"]), f"시작 화면 {app['name']}: 과정 목록이 비었습니다.")
        by_store[app["store"]] += [(s["level"], s["key"]) for s in app["sectors"]]
for store, keys in by_store.items():
    check(len(keys) == len(set(keys)), f"기록 키 {store} 를 함께 쓰는 앱끼리 과정 key 가 겹칩니다.")

if ERRORS:
    print("검사 실패")
    for error in ERRORS:
        print(f"  - {error}")
    raise SystemExit(1)

print(f"과학 v3 : {', '.join(sci3_done) or '아직 없음'}")
print(f"검사 통과: 수학 발화 {len(math.utterances())}개, 과학 발화 {len(science.utterances())}개, "
      f"음악 20과정·160활동·발화 {len(music.utterances())}개, "
      f"미술 명화 20점·20영역·140라운드·발화 {len(art.utterances())}개, "
      f"AI 20영역·160활동·발화 {len(ai.utterances())}개, "
      f"코딩 20영역·160활동·발화 {len(coding.utterances())}개")
