# 음악 놀이 조립. science 공통 셸 + 음악 엔진/콘텐츠 + 삽화/음성 -> music.html
import base64
import io
import json
import os
import pathlib
import sys
from PIL import Image

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from content import data, utterances
from scenes import SCENES

DEST = pathlib.Path(os.environ.get("MUSIC_OUT", str(ROOT / "music.html")))
ASSETS = ROOT / "assets"
QUALITY = 82

# 수학·과학과 같은 검증된 화면 뼈대를 공유하고 음악 전용 스타일·엔진만 삽입한다.
code = (HERE.parent / "science" / "code.html").read_text(encoding="utf-8")
code = code.replace("과학 놀이", "음악 놀이").replace("🔬", "🎵").replace("sciDone", "musicDone")
for old, new in {
    "#eef7ee": "#f3edff", "#d8eed0": "#e6d8ff", "#8ec87a": "#a884e8",
    "#2e5a1a": "#5b367f", "#9cc888": "#b99be8", "#245d18": "#5b367f",
}.items():
    code = code.replace(old, new)

style = (HERE / "style.css").read_text(encoding="utf-8")
marker = "</style>"
if code.count(marker) != 1:
    print(f"[중단] 스타일 삽입 위치를 {code.count(marker)}회 찾음"); sys.exit(1)
code = code.replace(marker, style + "\n</style>")

engines = (HERE / "engines.js").read_text(encoding="utf-8")
marker = "/* ── 시작 ── */"
if code.count(marker) != 1:
    print(f"[중단] 엔진 삽입 위치를 {code.count(marker)}회 찾음"); sys.exit(1)
code = code.replace(marker, engines + "\n" + marker)

imgs, tot_png, tot_webp, missing = {}, 0, 0, []
for scene in SCENES:
    src = ASSETS / "img" / "music" / f"{scene['n']}.png"
    if not src.exists():
        missing.append(scene["n"]); continue
    tot_png += src.stat().st_size
    im = Image.open(src).convert("RGB")
    buf = io.BytesIO(); im.save(buf, "WEBP", quality=QUALITY, method=6)
    tot_webp += len(buf.getvalue())
    imgs[scene["n"]] = "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode()
if missing:
    print(f"[중단] 음악 삽화 없음: {missing}  (gen_music.py 먼저)"); sys.exit(1)

voice_file = ASSETS / "voice_music.json"
voice_all = json.loads(voice_file.read_text(encoding="utf-8")) if voice_file.exists() else {}
want = utterances()
missing_voice = [text for text in want if text not in voice_all]
if missing_voice:
    print(f"[경고] 음악 음성 없는 발화 {len(missing_voice)}개: {missing_voice[:5]} ...")
    if os.environ.get("STRICT_VOICE") == "1": sys.exit(1)
stale = [text for text in voice_all if text not in set(want)]
if stale:
    print(f"음성 거르기 : 사용하지 않는 발화 {len(stale)}개 제외")
voice = {text: voice_all[text] for text in want if text in voice_all}

blocks = {
    "{/*__DATA_BLOCK__*/}": json.dumps(data(), ensure_ascii=False),
    "{/*__IMG_BLOCK__*/}": json.dumps(imgs, ensure_ascii=False),
    "{/*__VOICE_BLOCK__*/}": json.dumps(voice, ensure_ascii=False),
}
for token, blob in blocks.items():
    if code.count(token) != 1:
        print(f"[중단] 토큰 {token} 을 {code.count(token)}회 찾음"); sys.exit(1)
    code = code.replace(token, blob)

DEST.write_text(code, encoding="utf-8")
print(f"삽화 {len(imgs)}장 : {tot_png/1048576:.1f} MB(png) -> {tot_webp/1048576:.2f} MB(webp)")
print(f"목소리 {len(voice)}개")
print(f"{DEST}  {DEST.stat().st_size/1048576:.2f} MB")

