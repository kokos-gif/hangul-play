"""만들어 줘! 놀이터 조립: 자체 셸 + 스타일 + 엔진 + 데이터 + 음성 -> vibe.html.

공용 셸(science/code.html)은 다른 작업이 고치는 중이라 쓰지 않는다 (PLAN.md 결정 4).
"""
import json
import os
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from content import data, utterances  # noqa: E402

DEST = pathlib.Path(os.environ.get("VIBE_OUT", str(ROOT / "vibe.html")))
VOICE_FILE = ROOT / "assets" / "voice_vibe.json"


def js_json(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")


def main():
    shell = (HERE / "shell.html").read_text(encoding="utf-8")
    voice_all = json.loads(VOICE_FILE.read_text(encoding="utf-8")) if VOICE_FILE.exists() else {}
    want = utterances()
    missing = [t for t in want if t not in voice_all]
    if missing:
        print(f"[안내] 만들어 줘 음성 없음 {len(missing)}개 - 해당 안내는 글자로만 진행")
        if os.environ.get("STRICT_VOICE") == "1": sys.exit(1)
    voice = {t: voice_all[t] for t in want if t in voice_all}
    parts = {
        "/*__STYLE__*/": (HERE / "style.css").read_text(encoding="utf-8"),
        "/*__DATA__*/": js_json(data()),
        "/*__VOICE__*/": js_json(voice),
        "/*__ENGINE__*/": (HERE / "engines.js").read_text(encoding="utf-8"),
    }
    for token, blob in parts.items():
        if shell.count(token) != 1:
            print(f"[중단] 삽입 위치 오류: {token}"); sys.exit(1)
        shell = shell.replace(token, blob)
    DEST.write_text(shell, encoding="utf-8")
    print(f"완료 -> {DEST} ({DEST.stat().st_size / 1024:.0f} KB, 음성 {len(voice)}/{len(want)})")


if __name__ == "__main__":
    main()
