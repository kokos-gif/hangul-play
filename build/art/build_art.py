"""Build the art subject as one fully offline HTML file."""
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
from content import ARTWORKS, data, utterances

DEST = pathlib.Path(os.environ.get("ART_OUT", str(ROOT / "art.html")))
ASSETS = ROOT / "assets"
QUALITY = 88

code = (HERE.parent / "shell_legacy.html").read_text(encoding="utf-8")   # 과학 v2 개편 전 셸 고정본 (과학 셸이 바뀌어도 깨지지 않게)
code = code.replace("과학 놀이", "미술 놀이").replace("🔬", "🎨").replace("sciDone", "artDone")
viewport = '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">'
csp = (viewport + '\n<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; '
       "img-src data:; media-src data:; style-src 'unsafe-inline'; script-src 'unsafe-inline'; "
       "connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'\">")
if code.count(viewport) != 1:
    print("[중단] 보안 정책 삽입 위치가 달라졌습니다."); raise SystemExit(1)
code = code.replace(viewport, csp)
for old, new in {
    "#eef7ee": "#fbf4e8", "#d8eed0": "#f1ddc2", "#8ec87a": "#d09a62",
    "#2e5a1a": "#6d3b28", "#9cc888": "#c99663", "#245d18": "#6d3b28",
    "#f2fbee": "#fff7e8", "#2e4a20": "#4d352d",
}.items():
    code = code.replace(old, new)

style = (HERE / "style.css").read_text(encoding="utf-8")
if code.count("</style>") != 1:
    print("[중단] 스타일 삽입 위치가 달라졌습니다."); raise SystemExit(1)
code = code.replace("</style>", style + "\n</style>")

engines = (HERE / "engines.js").read_text(encoding="utf-8")
marker = "/* ── 시작 ── */"
if code.count(marker) != 1:
    print("[중단] 엔진 삽입 위치가 달라졌습니다."); raise SystemExit(1)
code = code.replace(marker, engines + "\n" + marker)

meta_path = ASSETS / "artworks.json"
if not meta_path.exists():
    print("[중단] 작품 메타데이터가 없습니다. fetch_art.py를 먼저 실행하세요."); raise SystemExit(1)
official = json.loads(meta_path.read_text(encoding="utf-8"))

imgs, total_source, total_webp, missing = {}, 0, 0, []
for key, item in ARTWORKS.items():
    record = official.get(key, {})
    license_name = str(record.get("image_license", "")).lower()
    if (record.get("id") != item["id"] or record.get("is_public_domain") is not True or
            ("public domain" not in license_name and "cc0" not in license_name)):
        print(f"[중단] 작품 출처 검증 실패: {key}"); raise SystemExit(1)
    src = ASSETS / "img" / "art" / f"{key}.jpg"
    if not src.exists():
        missing.append(key); continue
    total_source += src.stat().st_size
    im = Image.open(src).convert("RGB")
    if im.width > 1200:
        im.thumbnail((1200, 1200), Image.Resampling.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "WEBP", quality=QUALITY, method=6)
    payload = buf.getvalue(); total_webp += len(payload)
    imgs[key] = "data:image/webp;base64," + base64.b64encode(payload).decode()
if missing:
    print(f"[중단] 작품 이미지 없음: {missing}"); raise SystemExit(1)

voice_file = ASSETS / "voice_art.json"
voice_all = json.loads(voice_file.read_text(encoding="utf-8")) if voice_file.exists() else {}
want = utterances(); want_set = set(want)
missing_voice = [text for text in want if text not in voice_all]
if missing_voice:
    print(f"[경고] 미술 음성 없는 발화 {len(missing_voice)}개: {missing_voice[:4]}")
    if os.environ.get("STRICT_VOICE") == "1": raise SystemExit(1)
voice = {text: voice_all[text] for text in want if text in voice_all}
stale = [text for text in voice_all if text not in want_set]
if stale:
    print(f"음성 거르기: 사용하지 않는 발화 {len(stale)}개 제외")

for token, blob in {
    "{/*__DATA_BLOCK__*/}": json.dumps(data(), ensure_ascii=False),
    "{/*__IMG_BLOCK__*/}": json.dumps(imgs, ensure_ascii=False),
    "{/*__VOICE_BLOCK__*/}": json.dumps(voice, ensure_ascii=False),
}.items():
    if code.count(token) != 1:
        print(f"[중단] 토큰 {token} 개수 오류"); raise SystemExit(1)
    code = code.replace(token, blob)

DEST.write_text(code, encoding="utf-8")
print(f"퍼블릭 도메인 명화 {len(imgs)}점: {total_source/1048576:.2f} MB(jpg) -> {total_webp/1048576:.2f} MB(webp)")
print(f"목소리 {len(voice)}개")
print(f"{DEST.resolve()}  {DEST.stat().st_size/1048576:.2f} MB")
