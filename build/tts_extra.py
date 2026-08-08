# 아직 빌드에 안 들어간 동화 모듈의 음성을 미리 받아 voice.json 에 합쳐 둔다.
#   python tts_extra.py mermaid pigs3 tortoise bremen
# make_voice.mjs 와 같은 규칙 : 이미 있는 문장은 건너뛴다 (문장·낱말·음절·안내문).
import importlib, json, os, pathlib, sys, time, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE / "stories"))
KEY   = os.environ["ELEVENLABS_API_KEY"]
VOICE = "uyVNoMrnUku1dZyVEXwD"
MODEL = "eleven_multilingual_v2"
FMT   = "mp3_22050_32"

def eul(w):
    t = ord(w[-1]) - 0xAC00
    return "을" if (0 <= t <= 11171 and t % 28) else "를"

want = []
def add(t):
    if t and t.strip() and t not in want: want.append(t)

for name in sys.argv[1:]:
    m = importlib.import_module(name)
    add(f"{m.TITLE} 이야기를 다 읽었어요. 참 잘했어요!")
    for p in m.PAGES:
        for l in p["lines"]: add(l)
        add(p["word"])
        for ch in p["word"]: add(ch)
        add(f"{p['word']}{eul(p['word'])} 써 보세요")

vf = HERE.parent / "assets" / "voice.json"
voice = json.loads(vf.read_text(encoding="utf-8")) if vf.exists() else {}
todo = [t for t in want if t not in voice]
chars = sum(len(t) for t in todo)
print(f"대상 {len(want)}개 중 새로 받을 것 {len(todo)}개, {chars:,}자")

lock_n = [0]
def one(text):
    body = json.dumps({"text": text, "model_id": MODEL,
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0, "use_speaker_boost": True}}).encode("utf-8")
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format={FMT}",
        data=body, headers={"xi-api-key": KEY, "content-type": "application/json"})
    for attempt in range(4):
        try:
            d = urllib.request.urlopen(req, timeout=90).read()
            import base64
            return text, "data:audio/mpeg;base64," + base64.b64encode(d).decode()
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(1.5 * (attempt + 1)); continue
            print(f"  실패 [{text[:30]}] {e.code} {e.read().decode()[:120]}")
            return text, None
        except Exception as ex:
            time.sleep(1.5 * (attempt + 1))
    return text, None

fails = 0
with ThreadPoolExecutor(max_workers=3) as ex:
    for i, (text, data) in enumerate(ex.map(one, todo), 1):
        if data: voice[text] = data
        else: fails += 1
        if i % 25 == 0 or i == len(todo):
            vf.write_text(json.dumps(voice, ensure_ascii=False), encoding="utf-8")
            print(f"  {i}/{len(todo)}")

vf.write_text(json.dumps(voice, ensure_ascii=False), encoding="utf-8")
tot = sum(len(v) for v in voice.values())
print(f"완료 : 전체 {len(voice)}개, voice.json {tot/1048576:.2f} MB (base64), 실패 {fails}")
