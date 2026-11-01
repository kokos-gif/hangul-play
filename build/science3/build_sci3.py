"""과학 v3.0 분야별 앱 조립 : 과학 셸 + v2 실험 엔진 + v3 공용 엔진 + 분야 콘텐츠 -> sci_<key>.html

    python build/science3/build_sci3.py matter        한 분야
    python build/science3/build_sci3.py all           만들어 둔 분야 전부

메뉴 그림은 코드로 그린 SVG 카드다(ComfyUI 불필요). 음성은 assets/voice_sci3_<key>.json.
"""
import base64
import html
import importlib.util
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
BUILD = HERE.parent
ROOT = BUILD.parent
ASSETS = ROOT / "assets"
KEYS = ["basic", "physics", "matter", "life", "earth", "eng"]


def load(key):
    path = HERE / key / "content.py"
    spec = importlib.util.spec_from_file_location(f"sci3_{key}", path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(HERE))
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.path.pop(0)
    return mod


def card_svg(title, left, right, caption, level):
    title, caption = html.escape(title), html.escape(caption)
    accent = "#16877f" if level == 1 else "#7a5bd6"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="768" viewBox="0 0 1024 768">
<rect width="1024" height="768" rx="56" fill="{'#e6f6f1' if level == 1 else '#efeaff'}"/>
<rect x="90" y="72" width="844" height="608" rx="52" fill="#fff"/>
<rect x="362" y="102" width="300" height="58" rx="29" fill="{accent}"/>
<text x="512" y="141" text-anchor="middle" fill="#fff" font-family="Malgun Gothic,Arial" font-size="28" font-weight="700">{html.escape(caption)}</text>
<circle cx="330" cy="370" r="112" fill="#f1fbf8" stroke="{accent}" stroke-width="8"/>
<circle cx="694" cy="370" r="112" fill="#fff8e6" stroke="#efbd4f" stroke-width="8"/>
<text x="330" y="410" text-anchor="middle" font-family="Segoe UI Emoji,Noto Color Emoji,sans-serif" font-size="112">{html.escape(left)}</text>
<text x="694" y="410" text-anchor="middle" font-family="Segoe UI Emoji,Noto Color Emoji,sans-serif" font-size="112">{html.escape(right)}</text>
<text x="512" y="560" text-anchor="middle" fill="#1d4f49" font-family="Malgun Gothic,Arial" font-size="52" font-weight="800">{title}</text>
</svg>'''


def uri(svg):
    return "data:image/svg+xml;base64," + base64.b64encode(svg.encode("utf-8")).decode("ascii")


def build(key):
    mod = load(key)
    data = mod.data()
    name = f"{mod.TITLE} v{data['version']}"
    code = (BUILD / "science" / "code.html").read_text(encoding="utf-8")
    for old, new in [("과학 놀이", name), ("🔬 과학 실험실", f"{mod.EMOJI} {name}"), ("🔬", mod.EMOJI),
                     ("1단계 · 관찰 실험", "1단계 · 처음"), ("2단계 · 탐구 설계", "2단계 · 넓히기"),
                     ("실험실 메뉴로", "메뉴로")]:
        code = code.replace(old, new)
    style = (BUILD / "science" / "style.css").read_text(encoding="utf-8") + "\n" + (HERE / "common.css").read_text(encoding="utf-8")
    engines = (BUILD / "science" / "engines.js").read_text(encoding="utf-8") + "\n" + (HERE / "common.js").read_text(encoding="utf-8")
    for token, blob in [("/*__SCI_STYLE__*/", style), ("/*__SCI_ENGINES__*/", engines)]:
        if code.count(token) != 1:
            raise SystemExit(f"[중단] {token} 위치를 {code.count(token)}회 찾음")
        code = code.replace(token, blob)

    imgs = {}
    for i, s in enumerate(data["sectors"]):
        s["img"] = f"c{i:02d}"
        imgs[s["img"]] = uri(card_svg(s["title"], s["emo"][0], s["emo"][1], s["standard"], s["level"]))
    imgs["fin"] = uri(card_svg("모두 해냈어!", "🏅", mod.EMOJI, name, 1))

    vf = ASSETS / f"voice_sci3_{key}.json"
    voice_all = json.loads(vf.read_text(encoding="utf-8")) if vf.exists() else {}
    want = mod.utterances()
    miss = [t for t in want if t not in voice_all]
    if miss:
        print(f"[경고] {key} 음성 없는 발화 {len(miss)}개: {miss[:3]} ...")
        if os.environ.get("STRICT_VOICE") == "1":
            raise SystemExit(1)
    voice = {t: voice_all[t] for t in want if t in voice_all}

    for token, blob in [("{/*__DATA_BLOCK__*/}", data), ("{/*__IMG_BLOCK__*/}", imgs), ("{/*__VOICE_BLOCK__*/}", voice)]:
        if code.count(token) != 1:
            raise SystemExit(f"[중단] 토큰 {token} 을 {code.count(token)}회 찾음")
        code = code.replace(token, json.dumps(blob, ensure_ascii=False))
    out_dir = pathlib.Path(os.environ.get("SCI3_OUT", str(ROOT)))
    dest = out_dir / f"sci_{key}.html"
    dest.write_text(code, encoding="utf-8")
    print(f"{name} : 10과정 · 목소리 {len(voice)}/{len(want)} · {dest}  {dest.stat().st_size/1048576:.2f} MB")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"
    keys = [k for k in KEYS if (HERE / k / "content.py").exists()] if arg == "all" else [arg]
    for k in keys:
        build(k)
