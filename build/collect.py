# 최근 완성본 모으기 : 빌드된 앱을 버전을 붙인 이름으로 '완성본/<날짜>/' 에 복사하고 목록·체크섬을 남긴다.
#   python build/collect.py            오늘 날짜 폴더
#   python build/collect.py 2026-11-01 날짜 지정
# 완성본 폴더는 용량이 커서 깃에서 제외한다(.gitignore). 갤럭시탭에는 이 폴더의 파일을 그대로 넣으면 된다.
import datetime, hashlib, importlib.util, pathlib, shutil, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BUILD = ROOT / "build"


def version_of(path, name="VERSION"):
    spec = importlib.util.spec_from_file_location(f"v_{path.parent.name}_{path.stem}", path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(path.parent))
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.path.pop(0)
    return getattr(mod, name)


# (결과 파일, 보여 줄 이름, 버전 읽을 곳) — 새 앱이 완성되면 여기에 더한다
APPS = [
    ("math.html", "수학", lambda: version_of(BUILD / "math" / "content.py")),
    ("ai.html", "AI", lambda: version_of(BUILD / "ai" / "content.py")),
]
# 과학 v3.0 분야별 앱 : build/science3/<key>/content.py 의 VERSION·TITLE
for c in sorted((BUILD / "science3").glob("*/content.py")) if (BUILD / "science3").exists() else []:
    key = c.parent.name
    APPS.append((f"sci_{key}.html", f"과학_{version_of(c, 'TITLE')}", lambda c=c: version_of(c)))

day = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
out = ROOT / "완성본" / day
out.mkdir(parents=True, exist_ok=True)
rows = []
for fname, label, ver in APPS:
    src = ROOT / fname
    if not src.exists():
        print(f"[건너뜀] 아직 빌드 안 됨: {fname}")
        continue
    dest = out / f"{label}_v{ver()}.html"
    shutil.copy2(src, dest)
    digest = hashlib.sha256(dest.read_bytes()).hexdigest()
    rows.append((dest.name, src.stat().st_size / 1048576, digest))
    print(f"{dest.name}  {rows[-1][1]:.2f} MB")

lines = [f"# 완성본 {day}", "", "갤럭시탭에 파일 하나씩 넣으면 인터넷 없이 동작한다.", "",
         "| 파일 | 크기 | SHA-256 |", "|---|---|---|"]
lines += [f"| {n} | {mb:.2f} MB | `{h}` |" for n, mb, h in rows]
(out / "목록.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
print(f"{out}  ({len(rows)}개)")
