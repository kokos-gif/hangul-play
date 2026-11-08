# 최근 완성본 모으기 : 빌드된 앱을 버전을 붙인 이름으로 한 폴더에 복사하고,
# 그 이름으로 연결된 시작 화면(시작.html)과 목록·체크섬(목록.md)을 남긴다.
#   python build/collect.py                  모든 앱 → 완성본/<오늘 날짜>/
#   python build/collect.py 2026-11-01       모든 앱 → 완성본/2026-11-01/
#   python build/collect.py --class CLASS_V2 최근 작업한 앱만 → CLASS_V2/
# 모은 폴더는 용량이 커서 깃에서 제외한다(.gitignore). 갤럭시탭에는 폴더째 넣고 시작.html 을 연다.
import datetime, hashlib, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build" / "launcher"))
from apps import apps                 # noqa: E402  앱 목록은 시작 화면과 같은 곳에서 읽는다
from build_launcher import render     # noqa: E402

# 묶음 이름 → 넣을 앱 파일. CLASS_V2 = 미국 교육 연구 기준으로 새로 만든 앱(수학 · AI · 과학 6분야 · 마음과 생활)
CLASSES = {
    "CLASS_V2": ["math.html", "ai.html", "sci_basic.html", "sci_physics.html", "sci_matter.html",
                 "sci_life.html", "sci_earth.html", "sci_eng.html", "mind.html"],
}


def copy_name(app):
    """수학_v3.0.html · 과학_물리_v3.0.html · 한글.html 처럼 보이는 이름"""
    name = app["name"].replace(" (검토판)", "").replace(" ", "")
    if app["group"] == "과학":
        name = "과학_" + name
    return f"{name}_v{app['version']}.html" if app["version"] else f"{name}.html"


args = sys.argv[1:]
if args[:1] == ["--class"]:
    label = args[1]
    if label not in CLASSES:
        raise SystemExit(f"[중단] 모르는 묶음: {label} (있는 것: {', '.join(CLASSES)})")
    picked = [a for a in apps() if a["file"] in CLASSES[label]]
    missing = set(CLASSES[label]) - {a["file"] for a in picked}
    if missing:
        raise SystemExit(f"[중단] 앱 목록에 없는 파일: {', '.join(sorted(missing))}")
    out = ROOT / label
else:
    label = args[0] if args else datetime.date.today().isoformat()
    picked = apps()
    out = ROOT / "완성본" / label

out.mkdir(parents=True, exist_ok=True)
rows, names = [], {}
for app in picked:
    src = ROOT / app["file"]
    if not src.exists():
        print(f"[건너뜀] 아직 빌드 안 됨: {app['file']}")
        continue
    dest = out / copy_name(app)
    shutil.copy2(src, dest)
    names[app["file"]] = dest.name
    rows.append((dest.name, src.stat().st_size / 1048576, hashlib.sha256(dest.read_bytes()).hexdigest()))
    print(f"{dest.name}  {rows[-1][1]:.2f} MB")

html, shown = render(picked, lambda a: names.get(a["file"]))
(out / "시작.html").write_text(html, encoding="utf-8")

lines = [f"# {label}", "",
         "갤럭시탭에 이 폴더를 통째로 넣고 `시작.html` 을 연다. 모든 앱이 인터넷 없이 동작한다.", "",
         "| 파일 | 크기 | SHA-256 |", "|---|---|---|"]
lines += [f"| {n} | {mb:.2f} MB | `{h}` |" for n, mb, h in rows]
(out / "목록.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"{out}  (앱 {len(rows)}개 + 시작.html)")
# 예전 판 파일(예: 수학_v3.0.html)은 지우지 않고 알리기만 한다 — 휴지통으로 보내는 것은 사람이 정한다
stale = sorted(f.name for f in out.glob("*.html") if f.name != "시작.html" and f.name not in names.values())
if stale:
    print(f"[정리 필요] 지금 목록에 없는 예전 파일 {len(stale)}개: {', '.join(stale)}")
