"""영어 놀이터 검토용 단일 HTML 조립."""
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from content import data

DEST = pathlib.Path(os.environ.get("ENGLISH_OUT", str(ROOT / "english.html")))
code = (HERE / "code.html").read_text(encoding="utf-8")
style = (HERE / "style.css").read_text(encoding="utf-8")
engines = (HERE / "engines.js").read_text(encoding="utf-8")

blocks = {
    "/*__ENG_STYLE__*/": style,
    "{/*__ENG_DATA__*/}": json.dumps(data(), ensure_ascii=False),
    "/*__ENG_ENGINES__*/": engines,
}
for token, value in blocks.items():
    if code.count(token) != 1:
        raise SystemExit(f"[중단] 영어 앱 토큰 위치 오류: {token} {code.count(token)}회")
    code = code.replace(token, value)

DEST.write_text(code, encoding="utf-8")
print("영어 기본 골격: 알파벳 26자 · 단어 16개 · 문장 10개 · 6장 동화 2편")
print(f"{DEST}  {DEST.stat().st_size / 1048576:.2f} MB")
