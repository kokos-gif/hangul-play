"""만들어 줘! 놀이터 데이터 검사 — 카드 참조·과정 구조·풀 수 있는지·오프라인."""
import json
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from content import data, utterances  # noqa: E402

errors = []
D = data()
slots = [s["key"] for s in D["slots"]]
ids = {k: {c["id"] for c in v} for k, v in D["cards"].items()}


def check_spec(where, spec):
    for k, v in spec.items():
        if k not in slots: errors.append(f"{where}: 없는 칸 {k}")
        elif v not in ids[k]: errors.append(f"{where}: {k} 에 없는 카드 {v}")
    if "count" in spec and "act" not in spec: errors.append(f"{where}: 동작 없이 횟수만 있음")


def norm(spec):
    o = {k: spec.get(k) for k in slots}
    if not o["act"]: o["count"] = None
    return o


for c in D["courses"]:
    for i, r in enumerate(c["rounds"], 1):
        at = f'{c["id"]} {i}판'
        if r["type"] not in ("free", "match", "fix", "read", "sentence", "sfree"):
            errors.append(f"{at}: 모르는 판 {r['type']}")
        if r["type"] == "read":
            for k, want, choices in r["items"]:
                if want not in choices: errors.append(f"{at}: 읽기 정답 {want} 이 보기에 없음")
                if len(set(choices)) != len(choices): errors.append(f"{at}: 읽기 보기 중복")
                for v in choices:
                    if v not in ids[k]: errors.append(f"{at}: 읽기 보기에 없는 카드 {v}")
            continue
        if r["type"] in ("sentence", "sfree"):
            tiles = [tuple(t) for t in r["tiles"]]
            if len(tiles) > 6: errors.append(f"{at}: 조각이 6개를 넘음({len(tiles)})")
            if len(set(tiles)) != len(tiles): errors.append(f"{at}: 조각 중복")
            for k, v in tiles:
                if k not in slots or v not in ids[k]: errors.append(f"{at}: 없는 조각 {k}:{v}")
            if not any(k == "act" for k, _ in tiles): errors.append(f"{at}: 하는 말 조각이 없음")
            if r["type"] == "sentence":
                check_spec(at + " 목표", r["target"])
                for k, v in norm(r["target"]).items():
                    if v is not None and (k, v) not in tiles: errors.append(f"{at}: 목표 {k}:{v} 조각이 없음")
                if not any(norm(r["target"])[k] != v for k, v in tiles):
                    errors.append(f"{at}: 헷갈릴 조각이 없음")
            for rule in r.get("literal", []):
                if rule not in D["literal"]: errors.append(f"{at}: 모르는 곧이곧대로 규칙 {rule}")
            continue
        for k in r["slots"]:
            if k not in slots: errors.append(f"{at}: 없는 칸 {k}")
        for k, opts in (r.get("options") or {}).items():
            for v in opts:
                if v not in ids[k]: errors.append(f"{at}: 선택지에 없는 카드 {v}")
        for rule in r.get("literal", []):
            if rule not in D["literal"]: errors.append(f"{at}: 모르는 곧이곧대로 규칙 {rule}")
        if r["type"] == "free": continue
        check_spec(at + " 목표", r["target"])
        # 풀 수 있는지: 열리는 칸·카드만으로 목표를 만들 수 있어야 한다
        unlock = r.get("unlock", {})
        reach = set(r["slots"]) | set(unlock.get("addSlots", []))
        for k, v in r["target"].items():
            if k == "count" and not r["target"].get("act"): continue
            if k not in reach: errors.append(f"{at}: 목표의 {k} 칸을 고를 수 없음")
            opts = set((r.get("options") or {}).get(k, ids[k])) | set(unlock.get("options", {}).get(k, []))
            if v not in opts: errors.append(f"{at}: 목표 카드 {v} 를 고를 수 없음")
        if r["type"] == "fix":
            check_spec(at + " 주어진 주문", r["given"])
            diff = [k for k in slots if norm(r["given"])[k] != norm(r["target"])[k]]
            if not diff: errors.append(f"{at}: 고칠 곳이 없음")
            for k in diff:
                if k not in r["slots"]: errors.append(f"{at}: 다른 칸 {k} 가 화면에 없음")

# 모든 카드에 문장 조각이 있어야 한다
for k, items in D["cards"].items():
    for c in items:
        if not c.get("tile"): errors.append(f"카드 {k}:{c['id']} 에 문장 조각 없음")

# 음성 문장 길이 (만 5세: 한 번에 짧게)
for text in utterances():
    if len(text) > 60: errors.append(f"문장이 김({len(text)}자): {text}")

# 결과물 오프라인 검사
out = ROOT / "vibe.html"
if out.exists():
    html = out.read_text(encoding="utf-8")
    ext = re.findall(r'(?:src|href)\s*=\s*["\'](?:https?:)?//', html) + re.findall(r'fetch\(|XMLHttpRequest|import\(', html)
    if ext: errors.append(f"vibe.html 외부 호출 흔적 {len(ext)}개")
    if "/*__" in html: errors.append("vibe.html 에 채워지지 않은 자리 표시")

voice_file = ROOT / "assets" / "voice_vibe.json"
voice = json.loads(voice_file.read_text(encoding="utf-8")) if voice_file.exists() else {}
miss = [t for t in utterances() if t not in voice]

if errors:
    print("[실패]"); [print("  -", e) for e in errors]; sys.exit(1)
print(f"통과: 과정 {len(D['courses'])}개 · 판 {sum(len(c['rounds']) for c in D['courses'])}개 · "
      f"문장 {len(utterances())}개 (음성 없음 {len(miss)}개)")
