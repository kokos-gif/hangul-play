# 과학 놀이 조립.  code.html + content.py + 삽화 + voice_science.json  ->  science.html
#   python build_science.py
import base64, io, json, pathlib, sys, os
from PIL import Image

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from content import data, utterances
from scenes import SCENES

DEST    = pathlib.Path(os.environ.get("SCI_OUT", str(ROOT / "science.html")))
ASSETS  = ROOT / "assets"
QUALITY = 82

code = (HERE / "code.html").read_text(encoding="utf-8")

style = (HERE / "style.css").read_text(encoding="utf-8")
if code.count("/*__SCI_STYLE__*/") != 1:
    print("[중단] 과학 스타일 삽입 위치를 확인하세요."); sys.exit(1)
code = code.replace("/*__SCI_STYLE__*/", style)

engines = (HERE / "engines.js").read_text(encoding="utf-8")
if code.count("/*__SCI_ENGINES__*/") != 1:
    print("[중단] 과학 엔진 삽입 위치를 확인하세요."); sys.exit(1)
code = code.replace("/*__SCI_ENGINES__*/", engines)

imgs, tot_png, tot_webp = {}, 0, 0
missing = []
for s in SCENES:
    src = ASSETS / "img" / "science" / f"{s['n']}.png"
    if not src.exists():
        missing.append(s["n"]); continue
    tot_png += src.stat().st_size
    im = Image.open(src).convert("RGB")          # ComfyUI 프롬프트 메타데이터 제거
    b = io.BytesIO(); im.save(b, "WEBP", quality=QUALITY, method=6)
    tot_webp += len(b.getvalue())
    imgs[s["n"]] = "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()
if missing:
    print(f"[중단] 삽화 없음: {missing}  (gen_science.py 먼저)"); sys.exit(1)

vf = ASSETS / "voice_science.json"
voice = json.loads(vf.read_text(encoding="utf-8")) if vf.exists() else {}
want = utterances()
miss_v = [t for t in want if t not in voice]
if miss_v:
    print(f"[경고] 음성 없는 발화 {len(miss_v)}개: {miss_v[:5]} ...")
    if os.environ.get("STRICT_VOICE") == "1": sys.exit(1)
stale_v = [t for t in voice if t not in set(want)]
if stale_v:
    print(f"음성 거르기 : 사용하지 않는 발화 {len(stale_v)}개 제외")
voice = {t: voice[t] for t in want if t in voice}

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
