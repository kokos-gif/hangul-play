"""한 파일 묶음 : 묶음(apps.py 의 CLASSES)에 든 앱을 시작 화면과 함께 HTML 파일 하나에 넣는다.

    python build/onefile.py              CLASS_V2 → CLASS_V2/놀이통합_CLASS_V2.html
    python build/onefile.py CLASS_V2

패드에는 이 파일 하나만 넘기면 된다. 시작 화면이 먼저 뜨고, 타일을 누르면 앱이 같은 파일 안에서
화면 전체로 열린다(뒤로 가기 또는 🏠 1초 누르기 = 시작 화면). 앱 기록·별은 한 파일이라 한곳에 모인다.

앱 HTML 은 <script type="text/plain"> 안에 그대로 넣는다(base64 로 늘리지 않는다). 그 안에서 태그가
끝나 버리지 않도록 '</script' → '<\\/script', '<!--' → '<\\!--' 로 바꾸고, 시작 화면이 열 때 되돌린다.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build" / "launcher"))
from apps import apps, CLASSES          # noqa: E402
from build_launcher import render       # noqa: E402

label = sys.argv[1] if len(sys.argv) > 1 else "CLASS_V2"
if label not in CLASSES:
    raise SystemExit(f"[중단] 모르는 묶음: {label} (있는 것: {', '.join(CLASSES)})")
picked = [a for a in apps() if a["file"] in CLASSES[label]]

blocks, embeds, total = [], {}, 0
for i, app in enumerate(picked):
    src = ROOT / app["file"]
    if not src.exists():
        raise SystemExit(f"[중단] 아직 빌드 안 됨: {app['file']}")
    html = src.read_text(encoding="utf-8")
    if "<\\/script" in html.lower() or "<\\!--" in html:
        raise SystemExit(f"[중단] {app['file']} 에 되돌리기 표시와 같은 글자가 들어 있어 안전하게 넣을 수 없음")
    safe = re.sub(r"</(script)", r"<\\/\1", html, flags=re.I).replace("<!--", "<\\!--")
    embeds[app["file"]] = f"app{i}"
    blocks.append(f'<script type="text/plain" id="app{i}">{safe}</script>')
    total += len(html.encode("utf-8"))
    print(f"  {app['name']:<10} {len(html.encode('utf-8'))/1048576:5.2f} MB")

# 앱마다 파일 안 위치(embed)를 붙여 시작 화면에 넘긴다. 타일을 누르면 이 위치의 앱을 연다
page, shown = render([dict(a, embed=embeds[a["file"]]) for a in picked], lambda a: "#")
page = page.replace("<title>놀이 시작</title>", f"<title>놀이 시작 · {label}</title>")
if page.count("</body>") != 1:
    raise SystemExit("[중단] </body> 를 찾지 못함")
page = page.replace("</body>", "\n".join(blocks) + "\n</body>")

out = ROOT / label
out.mkdir(exist_ok=True)
dest = out / f"놀이통합_{label}.html"
dest.write_text(page, encoding="utf-8")
print(f"{dest}  앱 {len(shown)}개 · {dest.stat().st_size/1048576:.1f} MB")
