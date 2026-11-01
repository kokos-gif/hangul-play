"""AI 탐험대 조립: 공통 셸 + AI 엔진/콘텐츠 + 경량 벡터 삽화 -> ai.html."""
import base64
import html
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
VERSION = os.environ.get("AI_VERSION", "1.1")
if VERSION == "2.0":
    from content_v2 import data, utterances
elif VERSION in ("1.0", "1.1"):        # 1.0 은 1.1 로 대체됨 — 같은 content.py
    VERSION = "1.1"
    from content import data, utterances
else:
    raise SystemExit(f"[중단] 알 수 없는 AI_VERSION: {VERSION}")

DEFAULT_NAME = "ai_v2.html" if VERSION == "2.0" else "ai.html"
DEST = pathlib.Path(os.environ.get("AI_OUT", str(ROOT / DEFAULT_NAME)))
ASSETS = ROOT / "assets"


SCENES_V2 = [
    ("s01", "AI일까?", "🤖", "🔍", "도구의 작동 방법을 살펴봐요"),
    ("s02", "기계의 감각", "📷", "🎤", "센서가 신호를 자료로 바꿔요"),
    ("s03", "예시가 선생님", "🏷️", "📚", "예시와 이름표로 가르쳐요"),
    ("s04", "무늬를 찾아요", "🔴", "🔷", "특징과 패턴을 찾아요"),
    ("s05", "처음 보는 시험", "🔬", "✨", "새 자료로 꼭 시험해요"),
    ("s06", "딥러닝 신호길", "○", "➜", "신호가 여러 계산층을 지나가요"),
    ("s07", "LLM 말 이어가기", "💬", "…", "다음 말 조각을 예상해요"),
    ("s08", "골고루 가르치기", "⚖️", "🌈", "빠진 예시가 없는지 살펴봐요"),
    ("s09", "그럴듯해도 확인", "🔎", "✅", "중요한 사실은 다시 확인해요"),
    ("s10", "안전한 AI 약속", "🛡️", "🤝", "사람이 질문하고 확인하고 책임져요"),
]

SCENES_V1 = [
    ("s01", "사람이 가르쳐요", "🧑", "🤖", "AI는 사람이 만든 도구예요"),
    ("s02", "보고 들어요", "📷", "🎤", "카메라와 마이크로 받아요"),
    ("s03", "같은 것 모아요", "🍎", "📦", "같은 종류를 함께 모아요"),
    ("s04", "예시를 보고 골라요", "👀", "✨", "먼저 본 그림을 따라 골라요"),
    ("s05", "새 카드도 해 봐요", "🆕", "🔍", "처음 보는 그림으로 살펴봐요"),
    ("s06", "틀릴 수도 있어요", "🤖", "❌", "틀리면 사람이 다시 살펴봐요"),
    ("s07", "말을 이어 봐요", "💬", "🍎", "앞말을 보고 다음 말을 골라요"),
    ("s08", "여러 모습 보여줘요", "🌈", "📚", "다른 모습도 함께 보여줘요"),
    ("s09", "한 번 더 물어봐요", "❓", "🧑", "중요한 말은 어른과 확인해요"),
    ("s10", "어른과 안전하게", "🛡️", "🤝", "내 정보는 소중하게 지켜요"),
    ("s11", "할 일을 정해요", "🎯", "☝️", "사람이 먼저 목표를 정해요"),
    ("s12", "또렷하게 보여줘요", "📷", "✨", "밝고 알맞은 자료를 골라요"),
    ("s13", "이름표를 살펴봐요", "🏷️", "✅", "그림과 이름이 맞는지 봐요"),
    ("s14", "골고루 모아요", "📚", "🌈", "여러 모습과 크기를 모아요"),
    ("s15", "어려운 카드도 시험해요", "🆕", "🔬", "헷갈리는 새 카드도 살펴봐요"),
    ("s16", "왜 틀렸는지 찾아요", "❌", "🔍", "사진과 이름표를 하나씩 봐요"),
    ("s17", "AI로 만든 것을 살펴봐요", "🖼️", "🔎", "진짜처럼 보여도 확인해요"),
    ("s18", "고른 까닭을 말해요", "💬", "👀", "내가 본 단서를 말해요"),
    ("s19", "함께 고쳐 나가요", "🔬", "🔧", "시험하고 다시 고쳐요"),
    ("s20", "우리의 AI 약속", "🛡️", "🏠", "가족과 안전 약속을 지켜요"),
]
SCENES = SCENES_V2 if VERSION == "2.0" else SCENES_V1


def scene_svg(title, left, right, caption, variant=False):
    title, caption = html.escape(title), html.escape(caption)
    left, right = html.escape(left), html.escape(right)
    accent = "#8b5cf6" if variant else "#3975d6"
    accent2 = "#ec8fbe" if variant else "#65a9ee"
    badge = "다시 생각해요" if variant else "AI 탐험대"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="768" viewBox="0 0 1024 768">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#eef5ff"/><stop offset="1" stop-color="#dbe8ff"/></linearGradient>
<filter id="s"><feDropShadow dx="0" dy="12" stdDeviation="12" flood-color="#31558b" flood-opacity=".18"/></filter></defs>
<rect width="1024" height="768" rx="56" fill="url(#g)"/><circle cx="90" cy="100" r="54" fill="#fff" opacity=".7"/>
<circle cx="940" cy="660" r="105" fill="#fff" opacity=".55"/><path d="M180 420 C330 250 690 250 844 420" fill="none" stroke="{accent2}" stroke-width="22" stroke-linecap="round" opacity=".55"/>
<g filter="url(#s)"><rect x="90" y="72" width="844" height="608" rx="52" fill="#fff"/></g>
<rect x="354" y="102" width="316" height="58" rx="29" fill="{accent}"/><text x="512" y="140" text-anchor="middle" fill="#fff" font-family="Malgun Gothic,Arial" font-size="28" font-weight="700">{badge}</text>
<circle cx="330" cy="380" r="112" fill="#edf3ff" stroke="{accent2}" stroke-width="8"/><circle cx="694" cy="380" r="112" fill="#fff5dc" stroke="#efbd4f" stroke-width="8"/>
<text x="330" y="420" text-anchor="middle" font-family="Segoe UI Emoji,Malgun Gothic" font-size="112" fill="#365b9d">{left}</text>
<text x="694" y="420" text-anchor="middle" font-family="Segoe UI Emoji,Malgun Gothic" font-size="112" fill="#72508f">{right}</text>
<g fill="{accent}"><circle cx="485" cy="370" r="10"/><circle cx="512" cy="370" r="10"/><circle cx="539" cy="370" r="10"/></g>
<text x="512" y="535" text-anchor="middle" fill="#244579" font-family="Malgun Gothic,Arial" font-size="48" font-weight="800">{title}</text>
<text x="512" y="594" text-anchor="middle" fill="#58709b" font-family="Malgun Gothic,Arial" font-size="27" font-weight="600">{caption}</text>
</svg>'''


def data_uri(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("ascii")


# 수학·과학·음악과 같은 검증된 화면 셸을 공유한다.
code = (HERE.parent / "science" / "code.html").read_text(encoding="utf-8")
APP_TITLE = "AI 탐험대 v2.0" if VERSION == "2.0" else "쉬운 AI 놀이터 v1.1"
DONE_KEY = "aiDoneV2" if VERSION == "2.0" else "aiDoneV1"
code = code.replace("과학 놀이", APP_TITLE).replace("🔬", "🤖").replace("sciDone", DONE_KEY)
code = code.replace("과학 실험실", "AI 놀이터").replace("실험실 메뉴로", "AI 메뉴로")
code = code.replace("1단계 · 관찰 실험", "1단계 · AI 첫걸음").replace("2단계 · 탐구 설계", "2단계 · AI 활용")
for old, new in {
    "#eef7ee": "#edf4ff", "#d8eed0": "#dce8ff", "#8ec87a": "#82a9ea",
    "#2e5a1a": "#284a83", "#9cc888": "#9fb8e5", "#245d18": "#244a8a",
    "#2e4a20": "#263d69", "rgba(40,90,20": "rgba(42,75,135", "rgba(20,50,10": "rgba(27,48,88",
    "#f2fbee": "#f1f6ff", "#1e3a10": "#173466", "#5a9a48": "#587fbe",
}.items():
    code = code.replace(old, new)

style = (HERE / "style.css").read_text(encoding="utf-8")
if code.count("</style>") != 1:
    print("[중단] 스타일 삽입 위치 오류"); sys.exit(1)
code = code.replace("</style>", style + "\n</style>")

engines = (HERE / "engines.js").read_text(encoding="utf-8")
if VERSION != "2.0":                      # v1.1 가르치는 로봇
    engines += "\n" + (HERE / "teach.js").read_text(encoding="utf-8")
marker = "/*__SCI_ENGINES__*/"
if code.count(marker) != 1:
    print("[중단] 엔진 삽입 위치 오류"); sys.exit(1)
code = code.replace(marker, engines)

imgs = {}
for key, title, left, right, caption in SCENES:
    imgs[key] = data_uri(scene_svg(title, left, right, caption, False))
    imgs[key + "b"] = data_uri(scene_svg(title, right, left, caption, True))
imgs["fin"] = data_uri(scene_svg("탐험 완료!", "🏅", "🤖", "확인하고 책임지는 AI 탐험가", False))

voice_file = ASSETS / ("voice_ai_v2.json" if VERSION == "2.0" else "voice_ai.json")
voice_all = json.loads(voice_file.read_text(encoding="utf-8")) if voice_file.exists() else {}
want = utterances()
missing_voice = [text for text in want if text not in voice_all]
if missing_voice:
    print(f"[안내] AI 녹음 음성 없음 {len(missing_voice)}개 - 해당 안내는 음성 없이 진행")
    if os.environ.get("STRICT_VOICE") == "1": sys.exit(1)
voice = {text: voice_all[text] for text in want if text in voice_all}

blocks = {
    "{/*__DATA_BLOCK__*/}": json.dumps(data(), ensure_ascii=False),
    "{/*__IMG_BLOCK__*/}": json.dumps(imgs, ensure_ascii=False),
    "{/*__VOICE_BLOCK__*/}": json.dumps(voice, ensure_ascii=False),
}
for token, blob in blocks.items():
    if code.count(token) != 1:
        print(f"[중단] 토큰 {token} 위치 오류"); sys.exit(1)
    code = code.replace(token, blob)

DEST.write_text(code, encoding="utf-8")
print(f"AI v{VERSION} 벡터 삽화 {len(imgs)}장, 목소리 {len(voice)}개")
print(f"{DEST}  {DEST.stat().st_size / 1048576:.2f} MB")
