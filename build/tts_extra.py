"""동화 음성 호환 실행기 — 공통 Supertonic 3 엔진 사용."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from tts_supertonic import run

raise SystemExit(run(["hangul", "--extra-stories", *sys.argv[1:]]))
