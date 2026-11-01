"""AI 콘텐츠와 완성 HTML의 구조·안전·오프라인 여부를 검사한다."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from content import SECTORS, data, utterances

ENGINES = {"pick", "match", "label", "rule", "test", "layers", "nextword", "dataset", "verify", "safe"}
errors = []

if data().get("version") != "1.1" or data().get("age") != 5:
    errors.append("v1.1 만 5세 설정이 아님")
# v1.1 가르치는 로봇 판 : 문장은 D.teach 고정 문장을 쓰고 카드는 teach.js 가 만든다
TEACH_MODES = {"sort", "blur", "mislabel", "why", "unknown"}
if not data().get("redo") or not data().get("teach"):
    errors.append("v1.1 재출제·가르치는 로봇 문장 없음")

if len(SECTORS) != 20:
    errors.append(f"영역 수 {len(SECTORS)} (기대 20)")
if len({s["key"] for s in SECTORS}) != len(SECTORS):
    errors.append("중복 영역 key")
if sum(s.get("level") == 1 for s in SECTORS) != 10 or sum(s.get("level") == 2 for s in SECTORS) != 10:
    errors.append("단계별 영역은 각각 10개여야 함")

for sector in SECTORS:
    if sector["engine"] not in ENGINES:
        errors.append(f"{sector['key']}: 알 수 없는 엔진 {sector['engine']}")
    if len(sector["rounds"]) != 8:
        errors.append(f"{sector['key']}: 라운드 {len(sector['rounds'])}개")
    if len(sector["intro"]) > 125:
        errors.append(f"{sector['key']}: 소개가 너무 김")
    if not sector.get("home"):
        errors.append(f"{sector['key']}: 집에서 해 보기 없음")
    for i, item in enumerate(sector["rounds"], 1):
        if item.get("eng") == "teach":
            if item.get("mode") not in TEACH_MODES:
                errors.append(f"{sector['key']} {i}: 알 수 없는 가르치기 방식 {item.get('mode')}")
            continue
        if not item.get("q"):
            errors.append(f"{sector['key']} {i}: 질문 없음")
        elif len(item["q"]) > 25:
            errors.append(f"{sector['key']} {i}: 5세 질문이 너무 김")
        if not item.get("fact"):
            errors.append(f"{sector['key']} {i}: 짧은 설명 없음")
        if "opts" in item and item.get("a") not in item["opts"]:
            errors.append(f"{sector['key']} {i}: 정답이 선택지에 없음")
        if "opts" in item and (len(item["opts"]) != 2 or max(map(len, item["opts"])) > 12):
            errors.append(f"{sector['key']} {i}: 선택지는 짧은 두 개여야 함")
        if "sets" in item and not 0 <= item.get("a", -1) < len(item["sets"]):
            errors.append(f"{sector['key']} {i}: 자료묶음 정답 범위 오류")

advanced = ("딥러닝", "신경망", "LLM", "데이터 편향", "변수")
for text in utterances():
    if any(word in text for word in advanced):
        errors.append(f"5세 발화에 고급 용어가 있음: {text}")

out = ROOT / "ai.html"
if not out.exists():
    errors.append("ai.html 없음")
else:
    code = out.read_text(encoding="utf-8")
    for token in ("{/*__DATA_BLOCK__*/}", "{/*__IMG_BLOCK__*/}", "{/*__VOICE_BLOCK__*/}"):
        if token in code:
            errors.append(f"치환되지 않은 토큰 {token}")
    if re.search(r'''(?:src|href)=["']https?://''', code, re.I):
        errors.append("완성 HTML에 외부 src/href가 있음")
    for engine in ENGINES:
        if f"ENGINES.{engine}=" not in code:
            errors.append(f"완성 HTML에 엔진 없음: {engine}")
    if code.count("data:image/svg+xml;base64,") != 41:
        errors.append("벡터 삽화 수가 41장이 아님")
    if "1단계 · AI 첫걸음" not in code or "2단계 · AI 활용" not in code:
        errors.append("AI 단계 탭이 없음")

print(f"20영역·{sum(len(s['rounds']) for s in SECTORS)}활동·{len(utterances())}발화 검사")
if errors:
    print("실패:")
    for error in errors:
        print(" -", error)
    raise SystemExit(1)
print("통과: 구조, 정답, 엔진, 삽화, 오프라인 참조")
