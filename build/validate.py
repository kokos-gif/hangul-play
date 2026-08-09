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
POST_EMOJI5 = set("🟡🟢🟥🟦🟫🤏🥵🦮🦺🧊🧩🧪🧭🧱🧸🧼🧽🪆🪑🪞🪟🪨🪵🪽🫥🫧")
emoji_sources = [
    *BUILD.glob("*/content.py"), *BUILD.glob("*/engines.js"),
    *BUILD.glob("*/build_*.py"), BUILD / "math" / "code.html",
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
check("G.roundOrder = shuffle" in math_source and "ENGINES[G.sec.id](problem" in math_source,
      "수학 모든 메뉴의 라운드 순서가 무작위화되지 않았습니다.")
check("countAlong(" not in math_source, "수학 정답 뒤 전수 카운트 연출이 남아 있습니다.")
check("speechSynthesis.speak" not in math_source and "id=\"welcomeBtn\"" in math_source,
      "수학 환영 음성이 로컬 음성 전용 시작 버튼을 사용하지 않습니다.")
check("border-radius:50%" in math_source and "D.splitThemes" in math_source,
      "수학 접시 모양 또는 과일·캐릭터 테마가 적용되지 않았습니다.")
check("speak(D.answer[ans]" in math_source,
      "수학 이야기 계산 정답을 바로 읽는 코드가 없습니다.")

# 과학: 엔진별 정답과 보기의 구조
check(len(science.SECTORS) == 10, "과학 섹터는 10개여야 합니다.")
keys = [sector["key"] for sector in science.SECTORS]
check(len(keys) == len(set(keys)), "과학 섹터 key가 중복되었습니다.")
for sector in science.SECTORS:
    check(sector["engine"] in {"quiz3", "sort2", "shadow"},
          f"알 수 없는 과학 엔진: {sector['key']}/{sector['engine']}")
    check(len(sector["rounds"]) == 8, f"과학 {sector['key']} 라운드는 8개여야 합니다.")
    for index, item in enumerate(sector["rounds"], 1):
        where = f"과학 {sector['key']} {index}번"
        if sector["engine"] == "quiz3":
            options = [item["a"], *item["w"]]
            check(len(options) == 3 and len(options) == len(set(options)),
                  f"{where} 정답·오답 보기가 중복되었습니다.")
        elif sector["engine"] == "sort2":
            check(item["ans"] in {"A", "B"}, f"{where} 정답은 A 또는 B여야 합니다.")
        else:
            options = [item["qe"], *item["w"]]
            check(len(options) == len(set(options)), f"{where} 그림자 보기가 중복되었습니다.")
check(len(science.utterances()) == len(set(science.utterances())), "과학 발화가 중복되었습니다.")

# 음악: 10개 엔진, 영역별 8라운드, 필수 데이터 범위
music_engines = {"tapbeat", "stopgo", "echo", "tempo", "dynamics", "pitch",
                 "contour", "same", "syllable", "compose"}
check(len(music.SECTORS) == 10, "음악 섹터는 10개여야 합니다.")
music_keys = [sector["key"] for sector in music.SECTORS]
check(len(music_keys) == len(set(music_keys)), "음악 섹터 key가 중복되었습니다.")
check({sector["engine"] for sector in music.SECTORS} == music_engines,
      "음악 엔진 10종이 정확히 한 번씩 연결되어야 합니다.")
for sector in music.SECTORS:
    check(len(sector["rounds"]) == 8, f"음악 {sector['key']} 라운드는 8개여야 합니다.")
    for index, item in enumerate(sector["rounds"], 1):
        where = f"음악 {sector['key']} {index}번"
        if sector["engine"] == "echo":
            keys = [tuple(pattern) for pattern in item["opts"]]
            check(tuple(item["p"]) in keys and len(keys) == len(set(keys)), f"{where} 리듬 보기를 확인하세요.")
        elif sector["engine"] == "syllable":
            check(item["n"] == len(item["word"]), f"{where} 낱말 음절 수가 맞지 않습니다.")
        elif sector["engine"] == "compose":
            check(0 <= item["min"] <= item["max"] <= 4, f"{where} 작곡 조건 범위가 잘못됐습니다.")
check(len(music.utterances()) == len(set(music.utterances())), "음악 발화가 중복되었습니다.")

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
            candidates = sorted((ROOT / "assets" / "img" / story_key).glob(f"{page['n']}_*.png"))
            check(len(candidates) >= 2,
                  f"{story_key}/{page['n']} 장면 전환용 이미지가 두 장 이상 필요합니다.")
            selected = f"{page['n']}_{int(story_picks.get(story_key, {}).get(page['n'], 0))}.png"
            check(any(path.name == selected for path in candidates),
                  f"{story_key}/{page['n']} 대표 이미지가 없습니다: {selected}")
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

if ERRORS:
    print("검사 실패")
    for error in ERRORS:
        print(f"  - {error}")
    raise SystemExit(1)

print(f"검사 통과: 수학 발화 {len(math.utterances())}개, 과학 발화 {len(science.utterances())}개, "
      f"음악 10섹터·80라운드·발화 {len(music.utterances())}개, "
      f"미술 명화 20점·20영역·140라운드·발화 {len(art.utterances())}개, "
      f"AI 10영역·80활동·발화 {len(ai.utterances())}개, "
      f"코딩 10영역·80활동·발화 {len(coding.utterances())}개")
