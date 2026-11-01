"""통합 시작 화면 : 앱 목록(apps.py) -> start.html (같은 폴더의 앱 파일로 이동하는 단일 파일)

    python build/launcher/build_launcher.py        루트에 start.html (원래 파일 이름으로 연결)

완성본 폴더용 시작 화면은 collect.py 가 render() 로 만든다(버전 붙인 파일 이름으로 연결).
"""
import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from apps import ROOT, apps  # noqa: E402


def render(app_list, href_of):
    """href_of(app) 가 None 이면 그 앱은 빼고 그린다(그 폴더에 파일이 없음)"""
    shown = []
    for app in app_list:
        href = href_of(app)
        if href:
            shown.append(dict(app, href=href))
    code = (HERE / "launcher.html").read_text(encoding="utf-8")
    token = "{/*__APPS__*/}"
    if code.count(token) != 1:
        raise SystemExit("[중단] 시작 화면 앱 목록 자리를 찾지 못함")
    return code.replace(token, json.dumps({"apps": shown}, ensure_ascii=False)), shown


if __name__ == "__main__":
    html, shown = render(apps(), lambda a: a["file"] if (ROOT / a["file"]).exists() else None)
    dest = ROOT / "start.html"
    dest.write_text(html, encoding="utf-8")
    print(f"시작 화면 : 앱 {len(shown)}개 · {dest}")
