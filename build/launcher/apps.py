"""앱 목록 — 시작 화면(build_launcher.py)과 완성본 모음(collect.py)이 함께 쓴다.

새 앱이 완성되면 APPS 에 한 줄을 더한다. 각 앱의 과정 목록·진행 기록 키·집에서 해 보기를 읽어
보호자 화면에 쓸 수 있게 정리한다(앱이 저장한 localStorage 를 시작 화면이 읽는다).
"""
import importlib.util
import pathlib
import re
import sys

BUILD = pathlib.Path(__file__).resolve().parent.parent
ROOT = BUILD.parent


# 묶음 이름 → 넣을 앱 파일. CLASS_V2 = 미국 교육 연구 기준으로 새로 만든 앱(수학 · AI · 과학 6분야 · 마음과 생활)
CLASSES = {
    "CLASS_V2": ["math.html", "ai.html", "sci_basic.html", "sci_physics.html", "sci_matter.html",
                 "sci_life.html", "sci_earth.html", "sci_eng.html", "mind.html"],
}


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(pathlib.Path(path).parent))
    try:
        spec.loader.exec_module(mod)
    finally:
        sys.path.pop(0)
    return mod


def shell_sectors(mod):
    """과학 셸 계열 앱 : data()['sectors'] 의 key·단계·제목·집에서 해 보기"""
    return [dict(key=s["key"], level=s.get("level", 1), title=s["title"], home=s.get("home", ""))
            for s in mod.data()["sectors"]]


def math_sectors():
    """수학은 과정 목록이 code.html 의 SECTORS 에 있다. home 은 content.HOMES 번호(3·4단계)"""
    code = (BUILD / "math" / "code.html").read_text(encoding="utf-8")
    home3 = load("launcher_math", BUILD / "math" / "content.py").HOMES
    out = []
    for m in re.finditer(r"\{id:'(\w+)',\s*level:(\d),\s*title:'([^']+)'[^}]*?\}", code):
        home = re.search(r"home:(\d+)", m.group(0))
        out.append(dict(key=m.group(1), level=int(m.group(2)), title=m.group(3),
                        home=home3[int(home.group(1))] if home else ""))
    return out


def apps():
    """(파일, 이름, 그림, 묶음, 버전, 기록 키 앞부분, 과정 목록) — 기록이 없는 앱은 기록 키가 None"""
    math = load("launcher_math_v", BUILD / "math" / "content.py")
    ai = load("launcher_ai", BUILD / "ai" / "content.py")
    out = [
        dict(file="index_g.html", name="한글", emoji="가", group="말과 글", version=None, store=None, sectors=[]),
        dict(file="english.html", name="영어 (검토판)", emoji="🔤", group="말과 글", version="0.1", store=None, sectors=[]),
        dict(file="math.html", name="수학", emoji="🔢", group="수학", version=math.VERSION, store="mathDone",
             sectors=math_sectors()),
    ]
    for key in ["basic", "physics", "matter", "life", "earth", "eng"]:
        path = BUILD / "science3" / key / "content.py"
        if not path.exists():
            continue
        mod = load(f"launcher_sci3_{key}", path)
        out.append(dict(file=f"sci_{key}.html", name=mod.TITLE, emoji=mod.EMOJI, group="과학", version=mod.VERSION,
                        store=f"sci3_{key}_", sectors=shell_sectors(mod)))
    out += [
        dict(file="music.html", name="음악", emoji="🎵", group="예술", version=None, store="musicDone",
             sectors=shell_sectors(load("launcher_music", BUILD / "music" / "content.py"))),
        dict(file="art.html", name="미술", emoji="🎨", group="예술", version=None, store="artDone",
             sectors=shell_sectors(load("launcher_art", BUILD / "art" / "content.py"))),
        # AI·코딩은 과학 셸의 공용 기록 키(scienceDone)를 쓴다. 과정 key 가 서로 겹치지 않아 앱별로 걸러 셀 수 있다
        dict(file="ai.html", name="AI 놀이터", emoji="🤖", group="생각하기", version=ai.VERSION, store="scienceDone",
             sectors=shell_sectors(ai)),
        dict(file="coding.html", name="코딩 놀이터", emoji="🔷", group="생각하기", version=None, store="scienceDone",
             sectors=shell_sectors(load("launcher_coding", BUILD / "coding" / "content.py"))),
    ]
    mind = load("launcher_mind", BUILD / "mind" / "content.py")
    out.append(dict(file="mind.html", name=mind.TITLE, emoji=mind.EMOJI, group="마음", version=mind.VERSION,
                    store=f"{mind.KEY}_", sectors=shell_sectors(mind)))
    return out
