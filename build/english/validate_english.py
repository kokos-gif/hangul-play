"""영어 v0.1 기본 골격 검사."""
import pathlib
import sys

HERE = pathlib.Path(__file__).parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import content

errors = []


def check(ok, message):
    if not ok:
        errors.append(message)


check(len(content.ALPHABET) == 26, "알파벳은 26자여야 합니다.")
check([row[0] for row in content.ALPHABET] == list("ABCDEFGHIJKLMNOPQRSTUVWXYZ"),
      "알파벳 순서를 확인하세요.")
check(len({row[2] for row in content.ALPHABET}) == 26, "알파벳 대표 낱말이 중복되었습니다.")
check(len(content.WORDS) == 16 and len({item["word"] for item in content.WORDS}) == 16,
      "그림 단어는 중복 없는 16개여야 합니다.")
check(len(content.SENTENCES) == 10, "초단문은 10개여야 합니다.")
for item in content.SENTENCES:
    check(2 <= len(item["text"].rstrip(".!?").split()) <= 6,
          f"문장은 2~6단어로 제한합니다: {item['text']}")
check(len(content.STORIES) == 2, "검토용 영어동화는 두 편이어야 합니다.")
for story in content.STORIES:
    check(len(story["pages"]) == 6, f"{story['title']}은 6장이어야 합니다.")
    for page in story["pages"]:
        check(1 <= len(page["lines"]) <= 2, f"{story['title']} 장면은 1~2문장이어야 합니다.")
        for line in page["lines"]:
            check(len(line.replace("“", "").replace("”", "").rstrip(".!?").split()) <= 7,
                  f"동화 문장은 7단어 이하여야 합니다: {line}")
check(len(content.utterances()) == len(set(content.utterances())), "영어 발화가 중복되었습니다.")

source = (HERE / "code.html").read_text(encoding="utf-8")
check("speechSynthesis" not in source and "SpeechSynthesisUtterance" not in source,
      "기기 내장 TTS를 사용하면 안 됩니다.")
check("fetch(" not in source and "XMLHttpRequest" not in source and "WebSocket" not in source,
      "실행 중 네트워크 호출을 사용하면 안 됩니다.")
html = ROOT / "english.html"
check(html.exists(), "english.html을 먼저 빌드하세요.")

if errors:
    print("영어 골격 검사 실패")
    for error in errors:
        print("  -", error)
    raise SystemExit(1)
print("영어 골격 검사 통과: 알파벳 26자 · 단어 16개 · 문장 10개 · 6장 동화 2편")
