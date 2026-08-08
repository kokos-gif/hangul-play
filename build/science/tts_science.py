# 과학 놀이 음성 생성 — content.py 의 발화 목록을 ElevenLabs 로 구워 voice_science.json 에 저장.
# 한글 앱의 voice.json 과 파일을 분리한다(서로의 빌드를 무겁게 하지 않도록).
#   python tts_math.py            없는 클립만 받는다
#   python tts_math.py redo.txt   목록의 클립을 지우고 다시 굽는다 (검수에서 고른 불량,
#                                 ElevenLabs 는 매번 결과가 달라 재생성만으로 대개 고쳐진다)
import json, os, pathlib, sys, time, urllib.request, urllib.error, base64
from concurrent.futures import ThreadPoolExecutor

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from content import utterances

KEY   = os.environ["ELEVENLABS_API_KEY"]
VOICE = "uyVNoMrnUku1dZyVEXwD"
MODEL = "eleven_multilingual_v2"
FMT   = "mp3_22050_32"

vf = HERE.parent.parent / "assets" / "voice_science.json"
voice = json.loads(vf.read_text(encoding="utf-8")) if vf.exists() else {}
want = utterances()
if len(sys.argv) > 1:                        # 불량 목록 → 지우고 다시 받는다
    redo = [l.strip() for l in pathlib.Path(sys.argv[1]).read_text(encoding="utf-8").splitlines() if l.strip()]
    for t in redo: voice.pop(t, None)
    print(f"다시 굽기 {len(redo)}개")
todo = [t for t in want if t not in voice]
print(f"대상 {len(want)}개 중 새로 받을 것 {len(todo)}개, {sum(len(t) for t in todo):,}자")

def one(text):
    body = json.dumps({"text": text, "model_id": MODEL,
        "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0, "use_speaker_boost": True}}).encode("utf-8")
    req = urllib.request.Request(
        f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE}?output_format={FMT}",
        data=body, headers={"xi-api-key": KEY, "content-type": "application/json"})
    for attempt in range(4):
        try:
            d = urllib.request.urlopen(req, timeout=90).read()
            return text, "data:audio/mpeg;base64," + base64.b64encode(d).decode()
        except urllib.error.HTTPError as e:
            if e.code == 429 or e.code >= 500:
                time.sleep(1.5 * (attempt + 1)); continue
            print(f"  실패 [{text[:30]}] {e.code} {e.read().decode()[:120]}")
            return text, None
        except Exception:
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
print(f"완료 : 전체 {len(voice)}개, {sum(len(v) for v in voice.values())/1048576:.2f} MB, 실패 {fails}")

