"""일곱 과목 음성을 Supertonic 3로 완전 로컬 생성한다.

    tts_local.cmd all --reset
    tts_local.cmd math
    tts_local.cmd science --redo build/math/redo.txt

기존 앱과 호환되는 {발화: data:audio/mpeg;base64,...} JSON을 만든다.
네트워크 API와 API 키는 사용하지 않는다.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import importlib.util
import json
import math
import os
import pathlib
import re
import shutil
import subprocess
import sys
from typing import Iterable

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD, ASSETS = ROOT / "build", ROOT / "assets"
CONFIG_PATH = BUILD / "tts_config.json"
MANIFEST_PATH = ASSETS / "tts_manifest.json"
SUBJECTS = {
    "math": ("수학", BUILD / "math" / "content.py", "voice_math.json"),
    "science": ("과학", BUILD / "science" / "content.py", "voice_science.json"),
    "music": ("음악", BUILD / "music" / "content.py", "voice_music.json"),
    "art": ("미술", BUILD / "art" / "content.py", "voice_art.json"),
    "ai": ("AI", BUILD / "ai" / "content.py", "voice_ai.json"),
    "coding": ("코딩", BUILD / "coding" / "content.py", "voice_coding.json"),
    "ai_v2": ("AI v2.0", BUILD / "ai" / "content_v2.py", "voice_ai_v2.json"),
    "coding_v2": ("코딩 v2.0", BUILD / "coding" / "content_v2.py", "voice_coding_v2.json"),
    "mind": ("마음과 생활", BUILD / "mind" / "content.py", "voice_mind.json"),
}
# 과학 v3.0 분야별 앱 : sci3_<분야> (build/science3/<분야>/content.py 가 있는 것만)
for _c in sorted((BUILD / "science3").glob("*/content.py")):
    SUBJECTS[f"sci3_{_c.parent.name}"] = (f"과학 v3 {_c.parent.name}", _c, f"voice_sci3_{_c.parent.name}.json")
ALL_TARGETS = ["hangul", *SUBJECTS]


def read_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


def write_json(path, value):
    """중단돼도 캐시가 깨지지 않도록 원자적으로 저장한다."""
    path.parent.mkdir(parents=True, exist_ok=True)
    temp = path.with_suffix(path.suffix + ".tmp")
    temp.write_text(json.dumps(value, ensure_ascii=False), encoding="utf-8")
    temp.replace(path)


def unique(items: Iterable[str]):
    out, seen = [], set()
    for item in items:
        item = str(item).strip()
        if item and item not in seen:
            seen.add(item); out.append(item)
    return out


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"모듈을 불러올 수 없습니다: {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def bracket_literal(source, marker, opening, closing):
    marker_at = source.find(marker)
    if marker_at < 0:
        raise RuntimeError(f"한글 화면에서 {marker}를 찾지 못했습니다.")
    start = source.find(opening, marker_at)
    depth, quote, escaped = 0, None, False
    for index in range(start, len(source)):
        char = source[index]
        if quote:
            if escaped: escaped = False
            elif char == "\\": escaped = True
            elif char == quote: quote = None
        elif char in {"'", '"'}: quote = char
        elif char == opening: depth += 1
        elif char == closing:
            depth -= 1
            if depth == 0: return source[start:index + 1]
    raise RuntimeError(f"{marker}의 닫는 괄호가 없습니다.")


def js_strings(literal):
    values = re.findall(r"'((?:\\.|[^'])*)'", literal)
    return [value.replace("\\'", "'").replace("\\\\", "\\") for value in values]


def eul_reul(word):
    code = ord(word[-1]) - 0xAC00
    return "을" if 0 <= code <= 11171 and code % 28 else "를"


def collect_hangul(tier=2, extra_stories=()):
    """기존 한글 생성기와 같은 규칙으로 화면 소스에서 발화를 계산한다."""
    source = (BUILD / "code.html").read_text(encoding="utf-8")
    cons = js_strings(bracket_literal(source, "const CONS_NAME", "{", "}"))[1::2]
    vowels = js_strings(bracket_literal(source, "const VOW_NAME", "{", "}"))[1::2]
    dictionary = js_strings(bracket_literal(source, "const DICT", "{", "}"))[0::2]
    quiz = js_strings(bracket_literal(source, "const QUIZ", "[", "]"))
    story_names = unique([*read_json(BUILD / "include.json", []), *extra_stories])
    wanted, story_words = [*cons, *vowels], []
    for name in story_names:
        story = load_module("tts_story_" + name, BUILD / "stories" / f"{name}.py")
        wanted.append(f"{story.TITLE} 이야기를 다 읽었어요. 참 잘했어요!")
        for page in story.PAGES:
            wanted.extend(page["lines"]); wanted.append(page["word"])
            story_words.append(page["word"])
            wanted.append(f"{page['word']}{eul_reul(page['word'])} 써 보세요")
    wanted.extend(quiz)
    for word in [*quiz, *story_words]: wanted.extend(word)
    wanted.extend(["안녕하세요", "나비, 개미, 파인애플", "받침을 빼 볼까요"])
    if tier >= 2:
        for word in dictionary: wanted.append(word); wanted.extend(word)
    if tier >= 3:
        for first in range(19):
            for middle in range(21):
                wanted.append(chr(0xAC00 + (first * 21 + middle) * 28))
    return unique(wanted)


def collect_target(target, tier, extra_stories):
    if target == "hangul":
        return "한글", ASSETS / "voice.json", collect_hangul(tier, extra_stories)
    label, content_path, filename = SUBJECTS[target]
    module = load_module("tts_content_" + target, content_path)
    return label, ASSETS / filename, unique(module.utterances())


def resolve_model_dir(config):
    raw = os.environ.get("SUPERTONIC_CACHE_DIR", config["model_cache"])
    path = pathlib.Path(os.path.expandvars(os.path.expanduser(raw))).resolve()
    required = [
        path / "onnx" / "duration_predictor.onnx", path / "onnx" / "text_encoder.onnx",
        path / "onnx" / "vector_estimator.onnx", path / "onnx" / "vocoder.onnx",
        path / "voice_styles" / f"{config['voice']}.json",
    ]
    missing = [str(item) for item in required if not item.exists()]
    if missing: raise RuntimeError("Supertonic 모델 파일 없음:\n  " + "\n  ".join(missing))
    return path


def locate_ffmpeg():
    executable = shutil.which("ffmpeg")
    if executable: return executable
    base = pathlib.Path.home() / "AppData/Local/Microsoft/WinGet/Packages"
    found = sorted(base.glob("Gyan.FFmpeg*/ffmpeg-*/bin/ffmpeg.exe")) if base.exists() else []
    if found: return str(found[-1])
    raise RuntimeError("MP3 압축에 필요한 ffmpeg를 찾지 못했습니다.")


def mp3_uri(waveform, source_rate, output, ffmpeg):
    import numpy as np
    samples = np.asarray(waveform, dtype=np.float32).reshape(-1)
    command = [ffmpeg, "-hide_banner", "-loglevel", "error", "-f", "f32le",
               "-ar", str(source_rate), "-ac", "1", "-i", "pipe:0", "-map_metadata", "-1",
               "-ar", str(output["sample_rate"]), "-ac", str(output["channels"]),
               "-codec:a", "libmp3lame", "-b:a", output["bitrate"], "-write_xing", "0",
               "-f", "mp3", "pipe:1"]
    result = subprocess.run(command, input=samples.tobytes(), capture_output=True)
    if result.returncode or not result.stdout:
        raise RuntimeError("ffmpeg 실패: " + result.stderr.decode(errors="replace")[:300])
    return "data:audio/mpeg;base64," + base64.b64encode(result.stdout).decode("ascii")


def signature(config):
    return {key: config[key] for key in ("provider", "model", "voice", "language", "steps", "speed", "output")}


def prepare_manifest(config, model_dir, reset=False):
    manifest = read_json(MANIFEST_PATH, {})
    if manifest and manifest.get("provider") != "supertonic3":
        if not reset:
            raise RuntimeError("제작 정보가 Supertonic이 아닙니다. --reset으로 전환하세요.")
        manifest = {}
    manifest.update(provider="supertonic3", model=config["model"], model_dir=str(model_dir),
                    local_only=True, api_key_required=False, license="OpenRAIL-M",
                    settings=signature(config), subjects=manifest.get("subjects", {}),
                    updated_at=dt.datetime.now().astimezone().isoformat(timespec="seconds"))
    write_json(MANIFEST_PATH, manifest)
    return manifest


class LocalSynthesizer:
    def __init__(self, config, model_dir):
        os.environ["HF_HUB_OFFLINE"] = "1"
        from supertonic import TTS
        self.config = config
        self.tts = TTS(model=config["model"], model_dir=model_dir, auto_download=False)
        self.style = self.tts.get_voice_style(config["voice"])
        self.ffmpeg = locate_ffmpeg()

    def validate(self, texts):
        bad = []
        for text in texts:
            valid, unsupported = self.tts.model.text_processor.validate_text(text)
            if not valid: bad.append((text, unsupported))
        if bad:
            detail = "\n".join(f"  {text!r}: {chars}" for text, chars in bad[:10])
            raise RuntimeError("Supertonic 비지원 문자:\n" + detail)

    def batch(self, texts):
        import numpy as np
        from supertonic.core import Style
        count = len(texts)
        style = Style(np.repeat(self.style.ttl, count, axis=0), np.repeat(self.style.dp, count, axis=0))
        waves, durations = self.tts.model(texts, style, self.config["steps"],
                                          self.config["speed"], self.config["language"])
        result = []
        for index, duration in enumerate(durations):
            samples = min(waves.shape[1], math.ceil(float(duration) * self.tts.sample_rate)
                          + int(.06 * self.tts.sample_rate))
            result.append(mp3_uri(waves[index, :samples], self.tts.sample_rate,
                                  self.config["output"], self.ffmpeg))
        return result


def generate_target(synth, config, manifest, target, tier, extras, reset, redo_file):
    label, voice_file, wanted = collect_target(target, tier, extras)
    existing, old_info, sig = read_json(voice_file, {}), manifest["subjects"].get(target), signature(config)
    if existing and not reset:
        if not old_info or old_info.get("settings") != sig:
            raise RuntimeError(f"{label}은 기존 공급자 음성입니다. --reset을 사용하세요.")
        voice = {text: existing[text] for text in wanted if text in existing}
    else: voice = {}
    if redo_file:
        redo = unique(redo_file.read_text(encoding="utf-8").splitlines())
        for text in redo: voice.pop(text, None)
        print(f"{label}: 다시 만들기 {len(redo)}개")
    manifest["subjects"][target] = {"label": label, "voice_file": voice_file.name,
        "status": "generating", "wanted": len(wanted), "complete": len(voice), "settings": sig}
    write_json(MANIFEST_PATH, manifest); write_json(voice_file, voice)
    todo = [text for text in wanted if text not in voice]
    print(f"{label}: 전체 {len(wanted)} · 보유 {len(voice)} · 로컬 생성 {len(todo)}")
    if todo:
        synth.validate(todo)
        ordered, size = sorted(todo, key=len), config["batch_size"]
        for start in range(0, len(ordered), size):
            texts = ordered[start:start + size]
            try: audio_items = synth.batch(texts)
            except Exception:
                audio_items = []
                for text in texts:
                    try: audio_items.extend(synth.batch([text]))
                    except Exception as error:
                        write_json(voice_file, voice)
                        raise RuntimeError(f"{label} 생성 실패 {text!r}: {error}") from error
            voice.update(zip(texts, audio_items)); write_json(voice_file, voice)
            manifest["subjects"][target]["complete"] = len(voice); write_json(MANIFEST_PATH, manifest)
            print(f"  {min(start + len(texts), len(ordered))}/{len(ordered)}", flush=True)
    voice = {text: voice[text] for text in wanted}; write_json(voice_file, voice)
    mb = sum(len(value) for value in voice.values()) / 1048576
    manifest["subjects"][target].update(status="complete", complete=len(voice), base64_mb=round(mb, 3))
    manifest["updated_at"] = dt.datetime.now().astimezone().isoformat(timespec="seconds")
    write_json(MANIFEST_PATH, manifest)
    print(f"{label} 완료: {len(voice)}개 · {mb:.2f} MB")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description="Supertonic 3 로컬 음성 생성")
    parser.add_argument("targets", nargs="*", default=["all"], choices=["all", *ALL_TARGETS])
    parser.add_argument("--reset", action="store_true", help="기존 음성을 버리고 전부 로컬 재생성")
    parser.add_argument("--redo", type=pathlib.Path, help="다시 만들 발화 목록(한 과목만)")
    parser.add_argument("--tier", type=int, choices=[1, 2, 3], default=2)
    parser.add_argument("--extra-stories", nargs="*", default=[])
    parser.add_argument("--voice", choices=[f"F{i}" for i in range(1, 6)] + [f"M{i}" for i in range(1, 6)])
    parser.add_argument("--steps", type=int, choices=range(5, 13))
    parser.add_argument("--speed", type=float)
    parser.add_argument("--batch-size", type=int)
    parser.add_argument("--dry-run", action="store_true")
    return parser.parse_args(argv)


def run(argv=None):
    args, config = parse_args(argv), read_json(CONFIG_PATH, None)
    if not config: raise RuntimeError(f"설정 파일 없음: {CONFIG_PATH}")
    if args.voice: config["voice"] = args.voice
    if args.steps: config["steps"] = args.steps
    if args.speed:
        if not .7 <= args.speed <= 2: raise RuntimeError("속도는 0.7~2.0 사이여야 합니다.")
        config["speed"] = args.speed
    if args.batch_size: config["batch_size"] = max(1, args.batch_size)
    targets = ALL_TARGETS if "all" in args.targets else unique(args.targets)
    if args.redo and len(targets) != 1: raise RuntimeError("--redo는 한 과목만 지정하세요.")
    print("Supertonic 3 완전 로컬 모드 (API 키·외부 호출 없음)")
    print(f"목소리 {config['voice']} · 속도 {config['speed']} · 품질 {config['steps']}단계")
    if args.dry_run:
        for target in targets:
            label, _, wanted = collect_target(target, args.tier, args.extra_stories)
            print(f"{label}: {len(wanted)}개 · {sum(map(len, wanted)):,}자")
        return 0
    model_dir = resolve_model_dir(config)
    manifest, synth = prepare_manifest(config, model_dir, args.reset), LocalSynthesizer(config, model_dir)
    for target in targets:
        generate_target(synth, config, manifest, target, args.tier, args.extra_stories,
                        args.reset, args.redo)
    print("모든 요청 음성 생성 완료")
    return 0


def compat_entry(subject):
    argv = [subject]
    if len(sys.argv) > 1:
        argv.extend(sys.argv[1:] if sys.argv[1].startswith("--") else ["--redo", sys.argv[1]])
    raise SystemExit(run(argv))


if __name__ == "__main__":
    try: raise SystemExit(run())
    except KeyboardInterrupt:
        print("\n중단됨: 다음 실행에서 이어서 생성합니다."); raise SystemExit(130)
    except Exception as error:
        print(f"[중단] {error}", file=sys.stderr); raise SystemExit(1)
