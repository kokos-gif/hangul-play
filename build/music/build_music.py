# 음악 놀이 조립. science 공통 셸 + 음악 엔진/콘텐츠 + 삽화/음성 -> music.html
import base64
import io
import json
import os
import pathlib
import re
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
code = (HERE.parent / "shell_legacy.html").read_text(encoding="utf-8")   # 과학 v2 개편 전 셸 고정본 (과학 셸이 바뀌어도 깨지지 않게)
code = code.replace("과학 놀이", "음악 놀이").replace("🔬", "🎵").replace("sciDone", "musicDone")
for old, new in {
    "#eef7ee": "#f3edff", "#d8eed0": "#e6d8ff", "#8ec87a": "#a884e8",
    "#2e5a1a": "#5b367f", "#9cc888": "#b99be8", "#245d18": "#5b367f",
}.items():
    code = code.replace(old, new)


def replace_once(old, new, label):
    global code
    count = code.count(old)
    if count != 1:
        print(f"[중단] {label} 교체 위치를 {count}회 찾음")
        sys.exit(1)
    code = code.replace(old, new)


# 음악은 1·2단계 각각 10과정을 같은 5×2 메뉴에서 보여 준다.
replace_once(
    '<div id="menu" class="show"><div id="mgrid"></div></div>',
    '<div id="menu" class="show"><div id="levelTabs">'
    '<button class="leveltab on" data-level="1">1단계 · 소리 탐험</button>'
    '<button class="leveltab" data-level="2">2단계 · 멜로디 만들기</button>'
    '</div><div id="mgrid"></div></div>',
    "단계 메뉴",
)

# 공통 과학 셸의 기기 내장 TTS 대체 경로를 음악 앱에서는 제거한다.
# 음성 파일이 없으면 조용히 다음 동작으로 이어지며 엄격 빌드가 누락을 따로 막는다.
speech_pattern = re.compile(
    r"function speak\(text, onEnd\)\{.*?\n\}\nfunction sysSpeak\(text, onEnd\)\{.*?\n\}\nlet actx = null;",
    re.S,
)
speech_replacement = """function speak(text, onEnd){
  if(!soundOn || !text){ if(onEnd) onEnd(); return; }
  const src = VOICE_B64[text];
  if(!src){ stopAudio(); if(onEnd) onEnd(); return; }
  stopAudio();
  try{
    const a = new Audio(src); curAudio = a;
    const fin = () => { if(curAudio === a) curAudio = null; if(onEnd) onEnd(); };
    a.onended = fin;
    a.onerror = fin;
    const p = a.play();
    if(p && p.catch) p.catch(fin);
  }catch(e){ if(onEnd) onEnd(); }
}
let actx = null;"""
code, speech_count = speech_pattern.subn(speech_replacement, code)
if speech_count != 1:
    print(f"[중단] 로컬 음성 전용 교체 위치를 {speech_count}회 찾음")
    sys.exit(1)

replace_once(
    "const LEVEL = D.level || 1;\nconst SECTORS = D.sectors;",
    "let ACTIVE_LEVEL = 1;\nconst SECTORS = D.sectors;",
    "단계 데이터",
)
replace_once(
    "function loadDone(){ try{ return JSON.parse(localStorage.getItem('musicDone' + LEVEL)||'{}'); }catch(e){ return {}; } }\n"
    "function saveDone(m){ try{ localStorage.setItem('musicDone' + LEVEL, JSON.stringify(m)); }catch(e){} }\n"
    "let DONE = loadDone();",
    "function loadDone(level){ try{ return JSON.parse(localStorage.getItem('musicDone' + level)||'{}'); }catch(e){ return {}; } }\n"
    "function saveDone(m){ try{ localStorage.setItem('musicDone' + ACTIVE_LEVEL, JSON.stringify(m)); }catch(e){} }\n"
    "let DONE = loadDone(ACTIVE_LEVEL);\n"
    "function updateLevelTabs(){ document.querySelectorAll('.leveltab').forEach(b => b.classList.toggle('on', Number(b.dataset.level) === ACTIVE_LEVEL)); }\n"
    "function setLevel(level){ ACTIVE_LEVEL = level; DONE = loadDone(level); updateLevelTabs(); renderMenu(); }",
    "단계별 진행 기록",
)
replace_once(
    "  G.epoch++;\n  G.sec = null;",
    "  G.epoch++;\n  stopMusic();\n  G.sec = null;",
    "메뉴 소리 중단",
)
replace_once(
    "  renderMenu();\n}\nfunction renderMenu(){",
    "  updateLevelTabs();\n  renderMenu();\n}\nfunction renderMenu(){",
    "단계 탭 갱신",
)
replace_once(
    "  SECTORS.forEach((s, i) => {",
    "  SECTORS.filter(s => s.level === ACTIVE_LEVEL).forEach((s, i) => {",
    "단계별 과정 표시",
)
replace_once(
    "  G.sec = sec; G.round = 0;",
    "  G.sec = Object.assign({}, sec, {rounds: shuffle(sec.rounds.slice())}); sec = G.sec; G.round = 0;",
    "라운드 무작위화",
)
replace_once(
    "  const all = SECTORS.every(s => DONE[s.key]);",
    "  const all = SECTORS.filter(s => s.level === ACTIVE_LEVEL).every(s => DONE[s.key]);",
    "단계 완료 판정",
)
replace_once(
    "/* ── 시작 ── */\nrenderMenu();\nspeak(D.phrase.welcome);",
    "/* ── 시작 ── */\n"
    "document.querySelectorAll('.leveltab').forEach(b => b.onclick = () => setLevel(Number(b.dataset.level)));\n"
    "updateLevelTabs();\nrenderMenu();\nspeak(D.phrase.welcome);",
    "단계 탭 시작",
)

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
