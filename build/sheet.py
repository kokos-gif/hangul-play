# 신데렐라 후보 이미지 고르기용 컨택트시트
import base64, io, pathlib, html
from PIL import Image
import importlib,sys as _s
STORY=_s.argv[1] if len(_s.argv)>1 else "cinderella"
PAGES=importlib.import_module(STORY).PAGES

HERE = pathlib.Path(__file__).parent
_s.path.insert(0, str(HERE / "stories"))
SRC = HERE.parent / "assets" / "img" / STORY
OUT = HERE / f"pick_{STORY}.html"

def thumb(p, w=460):
    im = Image.open(p).convert("RGB")
    im = im.resize((w, int(w * im.height / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "WEBP", quality=80, method=4)
    return "data:image/webp;base64," + base64.b64encode(b.getvalue()).decode()

rows = []
for p in PAGES:
    cells = []
    import glob
    n_var = len(glob.glob(str(SRC / (p["n"]+"_*.png"))))
    for v in range(n_var):
        f = SRC / f"{p['n']}_{v}.png"
        if not f.exists():
            cells.append(f'<div class="c missing">{v} 없음</div>'); continue
        cells.append(
            f'<label class="c"><input type="radio" name="p{p["n"]}" value="{v}"{" checked" if v==0 else ""}>'
            f'<img src="{thumb(f)}" alt=""><span class="tag">{v}</span></label>')
    lines = "<br>".join(html.escape(l) for l in p["lines"])
    rows.append(f"""<section>
  <h2><b>{p['n']}</b> 낱말 <em>{html.escape(p['word'])}</em></h2>
  <p class="story">{lines}</p>
  <div class="row">{''.join(cells)}</div>
</section>""")

OUT.write_text(f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">
<title>삽화 고르기</title><style>
 body{{font-family:"Malgun Gothic",system-ui,sans-serif;background:#faf6ef;color:#3d2b1f;margin:0;padding:24px}}
 h1{{margin:0 0 4px}} .hint{{color:#8a7562;margin:0 0 20px}}
 section{{background:#fff;border-radius:14px;padding:16px 18px;margin-bottom:18px;box-shadow:0 2px 0 rgba(0,0,0,.08)}}
 h2{{margin:0 0 6px;font-size:17px}} h2 b{{color:#c08a3e}} h2 em{{font-style:normal;color:#2e8be4}}
 .story{{margin:0 0 12px;font-size:13px;line-height:1.6;color:#7d6a58}}
 .row{{display:flex;gap:12px;flex-wrap:wrap}}
 .c{{position:relative;cursor:pointer;border:4px solid transparent;border-radius:12px;overflow:hidden;line-height:0}}
 .c img{{width:460px;max-width:44vw;display:block}}
 .c input{{position:absolute;opacity:0;pointer-events:none}}
 .c:has(input:checked){{border-color:#4cc38a}}
 .tag{{position:absolute;left:8px;top:8px;background:rgba(0,0,0,.6);color:#fff;font-size:12px;
       padding:2px 8px;border-radius:99px;line-height:1.6}}
 .c:has(input:checked) .tag{{background:#4cc38a}}
 .missing{{width:460px;height:345px;display:grid;place-items:center;background:#f0e8db;color:#a08a72;border-radius:12px}}
 #bar{{position:sticky;bottom:0;background:#fff;border-top:2px solid #e6d5bd;padding:14px 18px;margin:0 -24px -24px;
      display:flex;gap:14px;align-items:center}}
 #out{{flex:1;font:14px monospace;padding:9px 12px;border:2px solid #e6d5bd;border-radius:9px}}
 button{{border:0;background:#4aa3ff;color:#fff;font-weight:800;padding:10px 18px;border-radius:9px;cursor:pointer}}
</style></head><body>
<h1>삽화 고르기</h1>
<p class="hint">장마다 마음에 드는 걸 클릭하세요. 다 고르면 아래 칸의 문자열을 복사해서 붙여넣어 주시면 됩니다.</p>
{''.join(rows)}
<div id="bar"><input id="out" readonly><button onclick="cp()">복사</button></div>
<script>
 function upd(){{
   document.getElementById('out').value =
     [...document.querySelectorAll('section')].map((s,i)=>{{
       const r = s.querySelector('input:checked');
       return String(i+1).padStart(2,'0') + '-' + (r ? r.value : '?');
     }}).join(' ');
 }}
 function cp(){{ const o=document.getElementById('out'); o.select(); document.execCommand('copy'); }}
 document.addEventListener('change', upd); upd();
</script></body></html>""", encoding="utf-8")

print(f"{OUT.resolve()}  {OUT.stat().st_size/1048576:.2f} MB")
