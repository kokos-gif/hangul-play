# 음성 검수 페이지 생성 — voice_math.json 의 클립을 전부 눌러 들어보고 불량을 고른다.
#   python review_tts.py   ->  check_tts.html (브라우저로 열기)
#
# 자동 의심 표시 : mp3 길이가 글자 수 대비 너무 길거나 짧으면 ⚠ 로 맨 위에 올린다.
#   (ElevenLabs 오류의 대부분 = 웅얼거림/반복/침묵 → 길이가 어긋난다)
# 고른 것은 [불량 목록 저장] 버튼으로 redo.txt 다운로드 → build/math 에 놓고
#   python tts_math.py redo.txt   로 그 클립만 다시 굽는다 (재생성만으로 대개 고쳐짐).
import base64, json, pathlib, sys

HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE))
from content import utterances

vf = HERE.parent.parent / "assets" / "voice_math.json"
voice = json.loads(vf.read_text(encoding="utf-8"))
order = [t for t in utterances() if t in voice]

def dur_sec(data_uri):                      # mp3_22050_32 : 32kbps ≈ 4000 byte/s
    raw = len(base64.b64decode(data_uri.split(",", 1)[1]))
    return raw / 4000.0

rows = []
for t in order:
    d = dur_sec(voice[t])
    exp = 0.55 + len(t) * 0.14              # 대략 기대 길이
    bad = d > exp * 2.2 + 1.0 or d < 0.35
    rows.append((t, d, bad))
rows.sort(key=lambda r: not r[2])           # 의심부터

items = []
for i, (t, d, bad) in enumerate(rows):
    items.append(
        f'<div class="row{" sus" if bad else ""}"><button onclick="play({i})">▶</button>'
        f'<label><input type="checkbox" data-t="{t.replace(chr(34), "&quot;")}">'
        f'{"⚠ " if bad else ""}{t} <small>{d:.1f}s</small></label></div>')

html = """<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>수 놀이 음성 검수</title>
<style>
body{font-family:'Malgun Gothic',sans-serif;background:#fdf6ec;margin:20px;max-width:760px}
h2{color:#7a4a12} .row{display:flex;gap:10px;align-items:center;padding:6px 10px;border-radius:8px}
.row.sus{background:#ffe9e0} .row button{font-size:16px;width:38px;height:32px;border-radius:8px;border:1px solid #d8b070;background:#fff;cursor:pointer}
label{cursor:pointer;font-size:15px} small{color:#a08050;margin-left:6px}
#bar{position:sticky;top:0;background:#ffe9c7;padding:10px;border-radius:10px;margin-bottom:12px;display:flex;gap:12px;align-items:center}
#bar button{padding:8px 16px;border-radius:8px;border:none;background:#ffb84d;font-weight:bold;cursor:pointer}
</style></head><body>
<h2>🔊 수 놀이 음성 검수 (의심 클립이 맨 위)</h2>
<div id="bar"><button onclick="saveList()">💾 불량 목록 저장 (redo.txt)</button>
<span id="cnt"></span></div>
""" + "\n".join(items) + """
<script>
const V = __VOICES__;
let cur = null;
function play(i){ if(cur){cur.pause();} cur = new Audio(V[i]); cur.play(); }
function saveList(){
  const bad = [].map.call(document.querySelectorAll('input:checked'), c=>c.dataset.t);
  if(!bad.length){ alert('체크된 클립이 없습니다'); return; }
  const a = document.createElement('a');
  a.href = URL.createObjectURL(new Blob([bad.join('\\n')], {type:'text/plain'}));
  a.download = 'redo.txt'; a.click();
}
document.addEventListener('change', () => {
  document.getElementById('cnt').textContent = document.querySelectorAll('input:checked').length + '개 선택됨';
});
</script></body></html>"""

html = html.replace("__VOICES__", json.dumps([voice[t] for t, d, b in rows], ensure_ascii=False))
out = HERE / "check_tts.html"
out.write_text(html, encoding="utf-8")
sus = sum(1 for r in rows if r[2])
print(f"{out}  클립 {len(rows)}개 (의심 {sus}개)")
