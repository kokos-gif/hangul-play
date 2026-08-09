"""과학 음성 호환 실행기 — 공통 Supertonic 3 엔진 사용."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from tts_supertonic import compat_entry

compat_entry("science")
