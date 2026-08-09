"""코딩 놀이터 조립: 공통 셸 + 코딩 엔진/콘텐츠 + 벡터 삽화 -> coding.html."""
import base64
import html
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from content import data, utterances

DEST = pathlib.Path(os.environ.get("CODING_OUT", str(ROOT / "coding.html")))
ASSETS = ROOT / "assets"

SCENES = [
    ("s01", "정확한 명령", "🗣️", "🎯", "무엇을 몇 번 할지 분명하게"),
    ("s02", "순서대로", "1️⃣", "3️⃣", "처음부터 차례차례"),
    ("s03", "방향 로봇", "🤖", "⭐", "화살표로 길을 찾아요"),
    ("s04", "반복 블록", "🔁", "×3", "같은 명령을 짧게"),
    ("s05", "만약 신호", "❓", "💡", "조건이 맞으면 행동해요"),
    ("s06", "작게 나누기", "🔷", "🔷", "큰일을 작은 단계로"),
    ("s07", "버그 탐정", "🐞", "🔧", "한 줄씩 찾아 고쳐요"),
    ("s08", "기억 상자", "📦", "+1", "숫자와 기호를 저장해요"),
    ("s09", "이야기 코딩", "🏁", "📖", "신호와 장면을 이어요"),
    ("s10", "꼬마 개발자", "🧑‍💻", "🚀", "계획하고 시험하고 나눠요"),
]


def scene_svg(title, left, right, caption, variant=False):
    title, caption = html.escape(title), html.escape(caption)
    left, right = html.escape(left), html.escape(right)
    accent = "#f28a48" if variant else "#26959a"
    accent2 = "#f1b65c" if variant else "#69c8c2"
    badge = "다시 실행해요" if variant else "코딩 놀이터"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="768" viewBox="0 0 1024 768">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#edfffc"/><stop offset="1" stop-color="#d6f1ee"/></linearGradient><filter id="s"><feDropShadow dx="0" dy="12" stdDeviation="12" flood-color="#245f65" flood-opacity=".18"/></filter></defs>
<rect width="1024" height="768" rx="56" fill="url(#g)"/><circle cx="88" cy="110" r="58" fill="#fff" opacity=".65"/><circle cx="930" cy="660" r="105" fill="#fff" opacity=".5"/>
<g filter="url(#s)"><rect x="90" y="72" width="844" height="608" rx="52" fill="#fff"/></g><rect x="354" y="102" width="316" height="58" rx="29" fill="{accent}"/><text x="512" y="140" text-anchor="middle" fill="#fff" font-family="Malgun Gothic,Arial" font-size="28" font-weight="700">{badge}</text>
<path d="M340 378 H684" stroke="{accent2}" stroke-width="18" stroke-linecap="round" stroke-dasharray="22 22" opacity=".7"/><circle cx="320" cy="380" r="112" fill="#e5f8f5" stroke="{accent2}" stroke-width="8"/><circle cx="704" cy="380" r="112" fill="#fff2d8" stroke="#efb84f" stroke-width="8"/>
<text x="320" y="420" text-anchor="middle" font-family="Segoe UI Emoji,Malgun Gothic" font-size="108" fill="#275e68">{left}</text><text x="704" y="420" text-anchor="middle" font-family="Segoe UI Emoji,Malgun Gothic" font-size="108" fill="#785129">{right}</text>
<text x="512" y="535" text-anchor="middle" fill="#1d555e" font-family="Malgun Gothic,Arial" font-size="48" font-weight="800">{title}</text><text x="512" y="594" text-anchor="middle" fill="#557b80" font-family="Malgun Gothic,Arial" font-size="27" font-weight="600">{caption}</text></svg>'''


def uri(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("ascii")


code = (HERE.parent / "science" / "code.html").read_text(encoding="utf-8")
code = code.replace("과학 놀이", "코딩 놀이터").replace("🔬", "🔷").replace("sciDone", "codingDone")
for old, new in {
    "#eef7ee": "#eaf8f6", "#d8eed0": "#d7efec", "#8ec87a": "#69bdb6",
    "#2e5a1a": "#205b61", "#9cc888": "#8dc9c4", "#245d18": "#1d666b",
    "#2e4a20": "#234e53", "rgba(40,90,20": "rgba(31,91,97", "rgba(20,50,10": "rgba(20,62,68",
    "#f2fbee": "#f0fbf9", "#1e3a10": "#17474c", "#5a9a48": "#3d8e89",
}.items():
    code = code.replace(old, new)

style = (HERE / "style.css").read_text(encoding="utf-8")
if code.count("</style>") != 1:
    print("[중단] 스타일 삽입 위치 오류"); sys.exit(1)
code = code.replace("</style>", style + "\n</style>")
engines = (HERE / "engines.js").read_text(encoding="utf-8")
marker = "/* ── 시작 ── */"
if code.count(marker) != 1:
    print("[중단] 엔진 삽입 위치 오류"); sys.exit(1)
code = code.replace(marker, engines + "\n" + marker)

imgs = {}
for key, title, left, right, caption in SCENES:
    imgs[key] = uri(scene_svg(title, left, right, caption, False))
    imgs[key + "b"] = uri(scene_svg(title, right, left, caption, True))
imgs["fin"] = uri(scene_svg("코딩 완료!", "🏅", "🔷", "계획하고 고치는 꼬마 개발자", False))

voice_file = ASSETS / "voice_coding.json"
voice_all = json.loads(voice_file.read_text(encoding="utf-8")) if voice_file.exists() else {}
want = utterances()
missing = [text for text in want if text not in voice_all]
if missing:
    print(f"[안내] 코딩 녹음 음성 없음 {len(missing)}개 - 기기 한국어 음성으로 재생")
    if os.environ.get("STRICT_VOICE") == "1": sys.exit(1)
voice = {text: voice_all[text] for text in want if text in voice_all}

for token, blob in {
    "{/*__DATA_BLOCK__*/}": json.dumps(data(), ensure_ascii=False),
    "{/*__IMG_BLOCK__*/}": json.dumps(imgs, ensure_ascii=False),
    "{/*__VOICE_BLOCK__*/}": json.dumps(voice, ensure_ascii=False),
}.items():
    if code.count(token) != 1:
        print(f"[중단] 토큰 {token} 위치 오류"); sys.exit(1)
    code = code.replace(token, blob)

DEST.write_text(code, encoding="utf-8")
print(f"코딩 벡터 삽화 {len(imgs)}장, 목소리 {len(voice)}개")
print(f"{DEST}  {DEST.stat().st_size / 1048576:.2f} MB")
