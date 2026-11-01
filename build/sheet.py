"""동화 삽화 후보를 눈으로 비교하고 picks.json용 선택값을 만드는 시트."""

import base64
import html
import importlib
import io
import json
import pathlib
import sys

from PIL import Image


HERE = pathlib.Path(__file__).parent
sys.path.insert(0, str(HERE / "stories"))

STORY = sys.argv[1] if len(sys.argv) > 1 else "cinderella"
PAGES = importlib.import_module(STORY).PAGES
SRC = HERE.parent / "assets" / "img" / STORY
OUT = HERE / f"pick_{STORY}.html"


def thumb(path: pathlib.Path, width: int = 420) -> str:
    image = Image.open(path).convert("RGB")
    image = image.resize((width, int(width * image.height / image.width)), Image.LANCZOS)
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", quality=80, method=4)
    return "data:image/webp;base64," + base64.b64encode(buffer.getvalue()).decode()


def candidate_group(page_n: str, frame: str | None) -> str:
    prefix = f"{page_n}_{frame}_" if frame else f"{page_n}_"
    files = sorted(SRC.glob(f"{prefix}*.png"))
    cards = []
    group_name = f"p{page_n}{frame or ''}"
    for index, path in enumerate(files):
        suffix = path.stem.removeprefix(prefix)
        if not suffix.isdigit():
            continue
        value = int(suffix)
        cards.append(
            f'<label class="card"><input type="radio" name="{group_name}" '
            f'value="{value}"{" checked" if index == 0 else ""}>'
            f'<img src="{thumb(path)}" alt=""><span class="tag">{value}</span></label>'
        )
    if not cards:
        cards.append('<div class="missing">후보 없음</div>')
    title = f'<h3>{frame.upper()} 장면</h3>' if frame else ""
    return f'<div class="frame" data-frame="{frame or "single"}">{title}<div class="row">{"".join(cards)}</div></div>'


sections = []
for page in PAGES:
    has_frames = len(page.get("frame_prompts", [])) == 2
    groups = candidate_group(page["n"], "a") + candidate_group(page["n"], "b") if has_frames else candidate_group(page["n"], None)
    lines = "<br>".join(html.escape(line) for line in page["lines"])
    sections.append(
        f'<section data-page="{page["n"]}" data-mode="{"frames" if has_frames else "single"}">'
        f'<h2><b>{page["n"]}</b> 낱말 <em>{html.escape(page["word"])}</em></h2>'
        f'<p class="story">{lines}</p>{groups}</section>'
    )

OUT.write_text(
    f"""<!doctype html><html lang="ko"><head><meta charset="utf-8">
<title>{html.escape(STORY)} 삽화 고르기</title><style>
body{{font-family:"Malgun Gothic",system-ui,sans-serif;background:#faf6ef;color:#3d2b1f;margin:0;padding:24px}}
h1{{margin:0 0 4px}} .hint{{color:#8a7562;margin:0 0 20px}}
section{{background:#fff;border-radius:14px;padding:16px 18px;margin-bottom:18px;box-shadow:0 2px 0 rgba(0,0,0,.08)}}
h2{{margin:0 0 6px;font-size:17px}} h2 b{{color:#c08a3e}} h2 em{{font-style:normal;color:#2e8be4}}
h3{{margin:12px 0 7px;font-size:15px;color:#73573e}} .story{{margin:0 0 12px;font-size:13px;line-height:1.6;color:#7d6a58}}
.frame{{border-top:1px solid #eee3d5;padding-top:1px;margin-top:10px}} .row{{display:flex;gap:12px;flex-wrap:wrap}}
.card{{position:relative;cursor:pointer;border:4px solid transparent;border-radius:12px;overflow:hidden;line-height:0}}
.card img{{width:420px;max-width:43vw;display:block}} .card input{{position:absolute;opacity:0;pointer-events:none}}
.card:has(input:checked){{border-color:#4cc38a}} .tag{{position:absolute;left:8px;top:8px;background:rgba(0,0,0,.6);color:#fff;font-size:12px;padding:2px 8px;border-radius:99px;line-height:1.6}}
.card:has(input:checked) .tag{{background:#4cc38a}} .missing{{width:420px;height:315px;display:grid;place-items:center;background:#f0e8db;color:#a08a72;border-radius:12px}}
#bar{{position:sticky;bottom:0;background:#fff;border-top:2px solid #e6d5bd;padding:14px 18px;margin:0 -24px -24px;display:flex;gap:14px;align-items:center}}
#out{{flex:1;font:13px monospace;padding:9px 12px;border:2px solid #e6d5bd;border-radius:9px}} button{{border:0;background:#4aa3ff;color:#fff;font-weight:800;padding:10px 18px;border-radius:9px;cursor:pointer}}
</style></head><body>
<h1>{html.escape(STORY)} 삽화 고르기</h1>
<p class="hint">A는 이야기 앞부분, B는 뒷부분입니다. 각 장면의 후보를 따로 골라 주세요.</p>
{"".join(sections)}
<div id="bar"><input id="out" readonly><button onclick="copyOutput()">복사</button></div>
<script>
function updateOutput(){{
  const picks={{}};
  document.querySelectorAll('section').forEach(section=>{{
    const page=section.dataset.page;
    if(section.dataset.mode==='frames'){{
      const a=section.querySelector(`input[name="p${{page}}a"]:checked`);
      const b=section.querySelector(`input[name="p${{page}}b"]:checked`);
      picks[page]={{a:a?Number(a.value):null,b:b?Number(b.value):null}};
    }}else{{
      const pick=section.querySelector(`input[name="p${{page}}"]:checked`);
      picks[page]=pick?Number(pick.value):null;
    }}
  }});
  document.getElementById('out').value=JSON.stringify(picks);
}}
function copyOutput(){{const output=document.getElementById('out');output.select();document.execCommand('copy')}}
document.addEventListener('change',updateOutput);updateOutput();
</script></body></html>""",
    encoding="utf-8",
)

print(f"{OUT.resolve()}  {OUT.stat().st_size / 1048576:.2f} MB")
