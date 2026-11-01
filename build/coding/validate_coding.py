"""코딩 콘텐츠와 완성 HTML의 구조·정답·오프라인 여부 검사."""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
from content import SECTORS, data, utterances

ENGINES = {"pick", "sequence", "path", "loop", "condition", "debug", "memory", "event", "project"}
errors = []
if data().get("version") != "1.0" or data().get("age") != 5: errors.append("v1.0 만 5세 설정이 아님")
if len(SECTORS) != 20: errors.append(f"영역 수 {len(SECTORS)}")
if len({s["key"] for s in SECTORS}) != len(SECTORS): errors.append("중복 key")
if sum(s.get("level") == 1 for s in SECTORS) != 10 or sum(s.get("level") == 2 for s in SECTORS) != 10: errors.append("단계별 영역 수")
for sector in SECTORS:
    if sector["engine"] not in ENGINES: errors.append(f"{sector['key']}: 엔진 오류")
    if len(sector["rounds"]) != 8: errors.append(f"{sector['key']}: {len(sector['rounds'])}라운드")
    for i, item in enumerate(sector["rounds"], 1):
        if not item.get("q"): errors.append(f"{sector['key']} {i}: 질문 없음")
        elif len(item["q"])>25: errors.append(f"{sector['key']} {i}: 5세 질문이 너무 김")
        if not item.get("fact"): errors.append(f"{sector['key']} {i}: 짧은 설명 없음")
        if "opts" in item and item.get("a") not in item["opts"]: errors.append(f"{sector['key']} {i}: 정답 없음")
        if "opts" in item and (len(item["opts"])!=2 or max(map(len,item["opts"]))>12): errors.append(f"{sector['key']} {i}: 선택지는 짧은 두 개여야 함")
        if sector["engine"] == "sequence" and len(item["cards"]) != len(item["icons"]): errors.append(f"{sector['key']} {i}: 카드/아이콘 수")
        if sector["engine"] == "path":
            w,h=item["size"]
            if item["start"]==item["goal"] or item["limit"]<1: errors.append(f"{sector['key']} {i}: 길찾기 설정")
            for p in [item["start"],item["goal"]]+item["blocks"]:
                if not (0<=p[0]<w and 0<=p[1]<h): errors.append(f"{sector['key']} {i}: 좌표 범위")
            blocked={tuple(p) for p in item["blocks"]}
            seen={tuple(item["start"])}
            frontier=[(tuple(item["start"]),0)]
            shortest=None
            while frontier:
                (x,y),dist=frontier.pop(0)
                if [x,y]==item["goal"]:
                    shortest=dist; break
                for nx,ny in ((x+1,y),(x-1,y),(x,y+1),(x,y-1)):
                    if 0<=nx<w and 0<=ny<h and (nx,ny) not in blocked and (nx,ny) not in seen:
                        seen.add((nx,ny)); frontier.append(((nx,ny),dist+1))
            if shortest is None or shortest>item["limit"]:
                errors.append(f"{sector['key']} {i}: 제한 안에 풀 수 없음")

out=ROOT/"coding.html"
if not out.exists(): errors.append("coding.html 없음")
else:
    code=out.read_text(encoding="utf-8")
    if re.search(r'''(?:src|href)=["']https?://''',code,re.I): errors.append("외부 src/href")
    if code.count("data:image/svg+xml;base64,")!=41: errors.append("삽화 수")
    if "1단계 · 코딩 첫걸음" not in code or "2단계 · 코딩 만들기" not in code: errors.append("코딩 단계 탭")
    for engine in ENGINES:
        if f"ENGINES.{engine}=" not in code: errors.append(f"엔진 없음 {engine}")
    if "{/*__DATA_BLOCK__*/}" in code: errors.append("데이터 토큰 미치환")

print(f"20영역·{sum(len(s['rounds']) for s in SECTORS)}활동·{len(utterances())}발화 검사")
if errors:
    for e in errors: print(" -",e)
    raise SystemExit(1)
print("통과: 구조, 정답, 좌표, 엔진, 삽화, 오프라인 참조")
