"""만들어 줘 음성 실행기 — 공통 Supertonic 3 엔진에 vibe 과목을 붙여 호출한다.

공통 엔진 파일(tts_supertonic.py)은 다른 작업이 고치는 중이라 목록을 직접 고치지 않고 여기서 덧붙인다.
실행: .venv-supertonic 의 python 으로 `python build/vibe/tts_vibe.py` (무거운 작업이므로 heavyq 로)
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
import tts_supertonic as T  # noqa: E402

T.SUBJECTS["vibe"] = ("만들어 줘", pathlib.Path(__file__).resolve().parent / "content.py", "voice_vibe.json")
if "vibe" not in T.ALL_TARGETS: T.ALL_TARGETS.append("vibe")
T.compat_entry("vibe")
