# 수 놀이 조립.  code.html + content.py 데이터 + 삽화 + voice_math.json  ->  math.html
#   python build_math.py
import base64, io, json, pathlib, sys, os
from PIL import Image

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from content import data, utterances
from scenes import SCENES

DEST    = pathlib.Path(os.environ.get("MATH_OUT", str(ROOT / "math.html")))
ASSETS  = ROOT / "assets"
QUALITY = 82

code = (HERE / "code.html").read_text(encoding="utf-8")

imgs, tot_png, tot_webp = {}, 0, 0
missing = []
# 레벨 3 메뉴 그림은 없어도 된다 — engines.js 가 그림문자 카드로 대신 그린다.
OPTIONAL = {f"s{i}" for i in range(21, 31)}
optional_missing = []
for s in SCENES:
    src = ASSETS / "img" / "math" / f"{s['n']}.png"
    if not src.exists():
        (optional_missing if s["n"] in OPTIONAL else missing).append(s["n"]); continue
    tot_png += src.stat().st_size
    im = Image.open(src).convert("RGB")          # ComfyUI 프롬프트 메타데이터 제거
    b = io.BytesIO(); im.save(b, "WEBP", quality=QUALITY, method=6)
    tot_webp += len(b.getvalue())
    imgs[s["n"]] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()
if missing:
    print(f"[중단] 삽화 없음: {missing}  (gen_math.py 먼저)"); sys.exit(1)
if optional_missing:
    print(f"[알림] 레벨 3 메뉴 그림 없음 {len(optional_missing)}장 — 그림문자 카드로 대신 표시")

vf = ASSETS / "voice_math.json"
voice = json.loads(vf.read_text(encoding="utf-8")) if vf.exists() else {}
if not voice:
    print("[경고] voice_math.json 이 비어 있음 — 시스템 음성 폴백 없이 무음으로 동작")

# 앱이 말하는 문장이 전부 구워져 있는지 검사하고, 더는 쓰지 않는 클립은 결과물에서 제외한다.
want = utterances()
miss_v = [t for t in want if t not in voice]
if miss_v:
    print(f"[경고] 음성 없는 발화 {len(miss_v)}개: {miss_v[:5]} ...")
    if os.environ.get("STRICT_VOICE") == "1": sys.exit(1)
stale_v = [t for t in voice if t not in set(want)]
if stale_v:
    print(f"음성 거르기 : 사용하지 않는 발화 {len(stale_v)}개 제외")
voice = {t: voice[t] for t in want if t in voice}

# 레벨 3 엔진·스타일은 따로 두고 조립할 때 끼운다 (code.html 이 너무 커지지 않게)
# 레벨 4 엔진(numsense.js·numsense.css)은 레벨 3 뒤에 이어 붙인다
js = "\n".join((HERE / f).read_text(encoding="utf-8") for f in ("engines.js", "numsense.js"))
css = "\n".join((HERE / f).read_text(encoding="utf-8") for f in ("shapes.css", "numsense.css"))
code = code.replace("/*__SHAPES_JS__*/", js, 1)
code = code.replace("/*__SHAPES_CSS__*/", css, 1)

blocks = {
    "{/*__DATA_BLOCK__*/}":  json.dumps(data(), ensure_ascii=False),
    "{/*__IMG_BLOCK__*/}":   json.dumps(imgs, ensure_ascii=False),
    "{/*__VOICE_BLOCK__*/}": json.dumps(voice, ensure_ascii=False),
}
for token, blob in blocks.items():
    if code.count(token) != 1:
        print(f"[중단] 토큰 {token} 을 {code.count(token)}회 찾음"); sys.exit(1)
    code = code.replace(token, blob)

DEST.write_text(code, encoding="utf-8")
mb = DEST.stat().st_size / 1048576
print(f"삽화 {len(imgs)}장 : {tot_png/1048576:.1f} MB(png) -> {tot_webp/1048576:.2f} MB(webp)")
print(f"목소리 {len(voice)}개")
print(f"{DEST}  {mb:.2f} MB")
