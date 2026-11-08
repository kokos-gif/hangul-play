"""마음과 생활 조립 : 과학 셸 + science3 공용 도우미 + mind.js + content.py -> mind.html

    python build/mind/build_mind.py

메뉴 그림은 과학 v3.0 과 같은 코드 SVG 카드다(ComfyUI 불필요). 음성은 assets/voice_mind.json.
음성이 없으면 소리 없이 동작한다(STRICT_VOICE=1 이면 빌드를 멈춘다).
"""
import importlib.util
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
BUILD = HERE.parent
ROOT = BUILD.parent
ASSETS = ROOT / "assets"


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


content = load("mind_content", HERE / "content.py")
sci3 = load("sci3_builder", BUILD / "science3" / "build_sci3.py")      # card_svg · uri 재사용

data = content.data()
name = f"{content.TITLE} v{data['version']}"
code = (BUILD / "science" / "code.html").read_text(encoding="utf-8")
tabs_old = ('<div id="levelTabs"><button class="leveltab on" data-level="1">1단계 · 관찰 실험</button>'
            '<button class="leveltab" data-level="2">2단계 · 탐구 설계</button></div>')
if code.count(tabs_old) != 1:
    raise SystemExit("[중단] 셸의 단계 단추 자리를 찾지 못함")
code = code.replace(tabs_old, '<div id="levelTabs"><button class="leveltab on" data-level="1">💗 마음 놀이 네 가지</button></div>')
for old, new in [("과학 놀이", name), ("🔬 과학 실험실", f"{content.EMOJI} {name}"), ("🔬", content.EMOJI),
                 ("실험실 메뉴로", "메뉴로")]:
    code = code.replace(old, new)
style = "\n".join((p).read_text(encoding="utf-8") for p in
                  (BUILD / "science" / "style.css", BUILD / "science3" / "common.css", HERE / "mind.css"))
engines = "\n".join((p).read_text(encoding="utf-8") for p in (BUILD / "science3" / "common.js", HERE / "mind.js"))
for token, blob in [("/*__SCI_STYLE__*/", style), ("/*__SCI_ENGINES__*/", engines)]:
    if code.count(token) != 1:
        raise SystemExit(f"[중단] {token} 위치를 {code.count(token)}회 찾음")
    code = code.replace(token, blob)

imgs = {}
for i, s in enumerate(data["sectors"]):
    s["img"] = f"c{i:02d}"
    imgs[s["img"]] = sci3.uri(sci3.card_svg(s["title"], s["emo"][0], s["emo"][1], s["standard"], 2))
imgs["fin"] = sci3.uri(sci3.card_svg("모두 해냈어!", "🏅", content.EMOJI, name, 2))

vf = ASSETS / "voice_mind.json"
voice_all = json.loads(vf.read_text(encoding="utf-8")) if vf.exists() else {}
want = content.utterances()
miss = [t for t in want if t not in voice_all]
if miss:
    print(f"[알림] 음성 없는 발화 {len(miss)}/{len(want)}개 — 소리 없이 동작 (TTS 는 나중에)")
    if os.environ.get("STRICT_VOICE") == "1":
        raise SystemExit(1)
voice = {t: voice_all[t] for t in want if t in voice_all}

for token, blob in [("{/*__DATA_BLOCK__*/}", data), ("{/*__IMG_BLOCK__*/}", imgs), ("{/*__VOICE_BLOCK__*/}", voice)]:
    if code.count(token) != 1:
        raise SystemExit(f"[중단] 토큰 {token} 을 {code.count(token)}회 찾음")
    code = code.replace(token, json.dumps(blob, ensure_ascii=False))
dest = pathlib.Path(os.environ.get("MIND_OUT", str(ROOT / "mind.html")))
dest.write_text(code, encoding="utf-8")
print(f"{name} : {len(data['sectors'])}과정 · 목소리 {len(voice)}/{len(want)} · {dest}  {dest.stat().st_size/1048576:.2f} MB")
