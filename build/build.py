# 최종 조립.  code.html + 동화(본문·삽화) + voice.json  ->  index_g.html
#
#   include.json  : 빌드에 넣을 동화 이름 목록   ["mermaid", "pigs3", "tortoise"]
#   picks.json    : 동화별로 고른 후보 번호      {"cinderella": {"01": 1, ...}, ...}
#
# 동화를 넣고 빼려면 include.json 만 고치고 다시 돌리면 된다.
import base64, importlib, io, json, pathlib, sys
from PIL import Image

import os
HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent
STORIES_DIR = HERE / "stories"
ASSETS = ROOT / "assets"
sys.path.insert(0, str(STORIES_DIR))
DEST = pathlib.Path(os.environ.get("HANGUL_OUT", str(ROOT / "index_g.html")))
QUALITY = 82

include = json.loads((HERE / "include.json").read_text(encoding="utf-8"))
picks_f = HERE / "picks.json"
picks   = json.loads(picks_f.read_text(encoding="utf-8")) if picks_f.exists() else {}

code = (HERE / "code.html").read_text(encoding="utf-8")

def q(t):
    return "'" + t.replace("\\", "\\\\").replace("'", "\\'") + "'"

stories_js, imgs, tot_png, tot_webp = [], {}, 0, 0

for key in include:
    mod = importlib.import_module(key)
    sel = picks.get(key, {})
    pages_js = []
    imgs[key] = {}
    frames2 = getattr(mod, "FRAMES", 1) >= 2      # 장당 2장(낭독 중간 교체) 쓰는 동화
    for p in mod.PAGES:
        picked = sel.get(p["n"], 0)
        def put(slot, fname):
            global tot_png, tot_webp
            src = ASSETS / "img" / key / fname
            if not src.exists():
                print(f"[중단] {src} 없음"); sys.exit(1)
            tot_png += src.stat().st_size
            im = Image.open(src).convert("RGB")   # ComfyUI 프롬프트 메타데이터 제거
            b = io.BytesIO(); im.save(b, "WEBP", quality=QUALITY, method=6)
            tot_webp += len(b.getvalue())
            imgs[key][slot] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()
        if frames2 and p.get("frame_prompts"):
            if isinstance(picked, dict):
                va, vb = int(picked.get("a", 0)), int(picked.get("b", 0))
            else:
                va = vb = 0
            put(p["n"], f"{p['n']}_a_{va}.png")
            put(p["n"] + "b", f"{p['n']}_b_{vb}.png")
        else:
            v = int(picked)
            first_name = f"{p['n']}_{v}.png"
            put(p["n"], first_name)
        if frames2 and not p.get("frame_prompts"):
            # 대표 이미지와 다른 후보를 두 번째 장면으로 넣는다.
            # 예전 방식은 대표가 _1일 때 같은 그림을 두 번 넣을 수 있었다.
            candidates = sorted((ASSETS / "img" / key).glob(f"{p['n']}_*.png"))
            second = next((f.name for f in candidates if f.name != first_name), None)
            if not second:
                print(f"[중단] {key}/{p['n']} 두 번째 그림 후보 없음"); sys.exit(1)
            put(p["n"] + "b", second)

        lines = ",\n        ".join(q(l) for l in p["lines"])
        pages_js.append(f"      {{img:'{p['n']}.png', word:{q(p['word'])}, lines:[\n        {lines}]}}")

    stories_js.append(
        f"  {key}: {{\n    title:{q(mod.TITLE)}, emoji:{q(getattr(mod, 'EMOJI', '📖'))},\n"
        f"    dir:'img/story/{key}/',\n    pages:[\n" + ",\n".join(pages_js) + "\n    ]\n  }")
    print(f"  {key:12s} {mod.TITLE}  {len(mod.PAGES)}장  낱말: {' '.join(p['word'] for p in mod.PAGES)}")

# ── 낱말이 DICT 에 다 있는지 (그림이 없으면 물음표가 뜬다) ──
missing = []
for key in include:
    for p in importlib.import_module(key).PAGES:
        if f"'{p['word']}':" not in code:
            missing.append(f"{key}/{p['word']}")
if missing:
    print(f"[중단] DICT 에 그림이 없는 낱말: {missing}"); sys.exit(1)

# ── 동화끼리 낱말이 겹치는지 알려 준다 (막지는 않는다) ──
seen = {}
for key in include:
    for p in importlib.import_module(key).PAGES:
        seen.setdefault(p["word"], []).append(key)
dup = {w: ks for w, ks in seen.items() if len(ks) > 1}
if dup:
    print(f"  [참고] 동화끼리 겹치는 낱말: " + ", ".join(f"{w}({'/'.join(ks)})" for w, ks in dup.items()))

voice_all = json.loads((ASSETS / "voice.json").read_text(encoding="utf-8")) if (ASSETS / "voice.json").exists() else {}

# ── 음성 거르기 : 안 담는 동화의 전용 문장(대사·마무리·안내문)은 빼고 담는다 ──
#    낱말·음절·자모는 공용이라 그대로 둔다.
def eul_py(w):
    t = ord(w[-1]) - 0xAC00
    return "을" if (0 <= t <= 11171 and t % 28) else "를"

def story_texts(mod):
    out = set()
    out.add(f"{mod.TITLE} 이야기를 다 읽었어요. 참 잘했어요!")
    for p in mod.PAGES:
        out.update(p["lines"])
        out.add(f"{p['word']}{eul_py(p['word'])} 써 보세요")
    return out

keep_story, drop_story = set(), set()
for f in sorted(STORIES_DIR.glob("*.py")):
    mod = importlib.import_module(f.stem)
    (keep_story if f.stem in include else drop_story).update(story_texts(mod))
drop = drop_story - keep_story
voice = {k: v for k, v in voice_all.items() if k not in drop}
print(f"음성 거르기 : 전체 {len(voice_all)}개 중 미포함 동화 전용 {len(voice_all)-len(voice)}개 제외 -> {len(voice)}개")

blocks = {
    "{/*__STORIES_BLOCK__*/}": "{\n" + ",\n".join(stories_js) + "\n}",
    "{/*__IMG_BLOCK__*/}":     json.dumps(imgs,  ensure_ascii=False),
    "{/*__VOICE_BLOCK__*/}":   json.dumps(voice, ensure_ascii=False),
}
for token, data in blocks.items():
    if code.count(token) != 1:
        print(f"[중단] 토큰 {token} 을 {code.count(token)}회 찾음"); sys.exit(1)
    code = code.replace(token, data)

DEST.write_text(code, encoding="utf-8")
mb = DEST.stat().st_size / 1048576
print(f"\n삽화 {sum(len(v) for v in imgs.values())}장 : {tot_png/1048576:.1f} MB(png) -> {tot_webp/1048576:.2f} MB(webp)")
print(f"목소리 {len(voice)}개")
print(f"{DEST}  {mb:.2f} MB")
