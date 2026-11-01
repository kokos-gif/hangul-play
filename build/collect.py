# 최근 완성본 모으기 : 빌드된 앱을 버전을 붙인 이름으로 '완성본/<날짜>/' 에 복사하고,
# 그 이름으로 연결된 시작 화면(시작.html)과 목록·체크섬(목록.md)을 남긴다.
#   python build/collect.py            오늘 날짜 폴더
#   python build/collect.py 2026-11-01 날짜 지정
# 완성본 폴더는 용량이 커서 깃에서 제외한다(.gitignore). 갤럭시탭에는 폴더째 넣고 시작.html 을 연다.
import datetime, hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build" / "launcher"))
from apps import apps                 # noqa: E402  앱 목록은 시작 화면과 같은 곳에서 읽는다
from build_launcher import render     # noqa: E402


def copy_name(app):
    """수학_v3.0.html · 과학_물리_v3.0.html · 한글.html 처럼 보이는 이름"""
    name = app["name"].replace(" (검토판)", "").replace(" ", "")
    if app["group"] == "과학":
        name = "과학_" + name
    return f"{name}_v{app['version']}.html" if app["version"] else f"{name}.html"


day = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
out = ROOT / "완성본" / day
out.mkdir(parents=True, exist_ok=True)
rows, names = [], {}
for app in apps():
    src = ROOT / app["file"]
    if not src.exists():
        print(f"[건너뜀] 아직 빌드 안 됨: {app['file']}")
        continue
    dest = out / copy_name(app)
    shutil.copy2(src, dest)
    names[app["file"]] = dest.name
    rows.append((dest.name, src.stat().st_size / 1048576, hashlib.sha256(dest.read_bytes()).hexdigest()))
    print(f"{dest.name}  {rows[-1][1]:.2f} MB")

html, shown = render(apps(), lambda a: names.get(a["file"]))
(out / "시작.html").write_text(html, encoding="utf-8")

lines = [f"# 완성본 {day}", "",
         "갤럭시탭에 이 폴더를 통째로 넣고 `시작.html` 을 연다. 모든 앱이 인터넷 없이 동작한다.", "",
         "| 파일 | 크기 | SHA-256 |", "|---|---|---|"]
lines += [f"| {n} | {mb:.2f} MB | `{h}` |" for n, mb, h in rows]
(out / "목록.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"{out}  (앱 {len(rows)}개 + 시작.html)")
