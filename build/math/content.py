# 수 놀이 콘텐츠 정의 — 문제 세트 + 모든 음성 발화 목록.
# 원칙 : 앱이 말하는 문장은 전부 여기서 나온다(유한 집합) → ElevenLabs 프리렌더 가능.
#        문제를 고치면 tts_math.py 를 다시 돌려 새 문장만 받으면 된다.
# 레벨 구조 : 지금은 LEVEL 1 (만 6세). 레벨 2(6.5~7세)는 LEVEL2_PLAN.md 의 커리큘럼대로
#             이 파일에 FEED2/ADD2/... 를 추가하고 code.html 의 SECTORS 에 level:2 항목을 얹는다.

# ── 한국어 수사 ──
NATIVE = ["하나","둘","셋","넷","다섯","여섯","일곱","여덟","아홉","열",
          "열하나","열둘","열셋","열넷","열다섯","열여섯","열일곱","열여덟","열아홉","스물"]
SINO   = ["일","이","삼","사","오","육","칠","팔","구","십",
          "십일","십이","십삼","십사","십오","십육","십칠","십팔","십구","이십"]

def _bat(w):                       # 받침 유무
    t = ord(w[-1]) - 0xAC00
    return 0 <= t <= 11171 and t % 28 > 0
def eun(w):  return w + ("은" if _bat(w) else "는")
def wa(w):   return w + ("과" if _bat(w) else "와")
def eul(w):  return w + ("을" if _bat(w) else "를")

# ── 2. 먹이 주기 : 고정 라운드 (who 이모지, item 이모지, 개수, 문장) ──
FEED = [
    dict(who="🐷", item="🍎", n=3,  text="첫째 돼지에게 사과 세 개를 주자!"),
    dict(who="🐷", item="🍓", n=5,  text="둘째 돼지에게 딸기 다섯 개를 주자!"),
    dict(who="🐷", item="🍪", n=7,  text="셋째 돼지에게 쿠키 일곱 개를 주자!"),
    dict(who="🐰", item="🥕", n=6,  text="토끼에게 당근 여섯 개를 주자!"),
    dict(who="🐢", item="🍇", n=9,  text="거북이에게 포도 아홉 개를 주자!"),
    dict(who="🧜", item="🐚", n=10, text="인어공주에게 조개 열 개를 주자!"),
    dict(who="🪆", item="🍬", n=12, text="피노키오에게 사탕 열두 개를 주자!"),
    dict(who="🐺", item="🥟", n=15, text="늑대에게 만두 열다섯 개를 주자!"),
]

# ── 7. 이야기 덧셈 (합 10 이내) : a + b, 세는 단위(q= 질문 클립 선택), 배경 삽화 ──
ADD = [
    dict(a=2, b=1, item="🐷", q="마리", img="s07",  text="돼지 두 마리가 놀고 있는데, 한 마리가 더 왔어요."),
    dict(a=3, b=2, item="🍎", q="개",   img="s07",  text="사과가 세 개 있었는데, 두 개를 더 땄어요."),
    dict(a=4, b=2, item="🐟", q="마리", img="s07b", text="물고기 네 마리가 놀고 있는데, 두 마리가 더 헤엄쳐 왔어요."),
    dict(a=5, b=3, item="⭐", q="개",   img="s01",  text="별이 다섯 개 떠 있었는데, 세 개가 더 반짝 나타났어요."),
    dict(a=6, b=2, item="🐚", q="개",   img="s03",  text="조개가 여섯 개 있었는데, 두 개를 더 주웠어요."),
    dict(a=3, b=4, item="🥕", q="개",   img="s04",  text="당근이 세 개 있었는데, 네 개를 더 뽑았어요."),
    dict(a=5, b=5, item="🍪", q="개",   img="s02",  text="쿠키가 다섯 개 있었는데, 다섯 개를 더 구웠어요."),
    dict(a=7, b=2, item="🎈", q="개",   img="s08b", text="풍선이 일곱 개 있었는데, 두 개를 더 불었어요."),
    dict(a=4, b=4, item="🌸", q="송이", img="s07",  text="꽃이 네 송이 피어 있었는데, 네 송이가 더 피었어요."),
    dict(a=6, b=3, item="🐤", q="마리", img="s07c", text="병아리 여섯 마리가 있었는데, 세 마리가 더 왔어요."),
]

# ── 8. 이야기 뺄셈 (10 이내, 0 포함) ──
SUB = [
    dict(a=5,  b=2, item="🍪", q="개",   img="s08",  text="쿠키가 다섯 개 있었는데, 여우가 두 개를 가져갔어요."),
    dict(a=4,  b=1, item="🎈", q="개",   img="s08b", text="풍선이 네 개 있었는데, 한 개가 펑 터졌어요."),
    dict(a=3,  b=2, item="🐷", q="마리", img="s08c", text="돼지 세 마리가 놀다가, 두 마리가 집에 갔어요."),
    dict(a=6,  b=2, item="🍎", q="개",   img="s02",  text="사과가 여섯 개 있었는데, 두 개를 먹었어요."),
    dict(a=7,  b=3, item="⭐", q="개",   img="s01b", text="별이 일곱 개 떠 있었는데, 세 개가 구름에 숨었어요."),
    dict(a=8,  b=4, item="🐚", q="개",   img="s03b", text="조개가 여덟 개 있었는데, 파도가 네 개를 데려갔어요."),
    dict(a=5,  b=5, item="🍬", q="개",   img="s08",  text="사탕이 다섯 개 있었는데, 다섯 개를 다 먹었어요."),
    dict(a=9,  b=4, item="🐦", q="마리", img="s07c", text="새 아홉 마리가 있었는데, 네 마리가 날아갔어요."),
    dict(a=10, b=3, item="🍰", q="개",   img="s02b", text="케이크가 열 개 있었는데, 늑대가 세 개를 먹었어요."),
    dict(a=6,  b=1, item="🌸", q="송이", img="s08c", text="꽃이 여섯 송이 있었는데, 한 송이를 선물했어요."),
]

# ── 6. 접시 나누기 : 합계 3~7 의 모든 가르기 문장  "여섯은 둘과 넷!" ──
SPLIT = {}
for t in range(3, 8):
    for a in range(1, t):
        SPLIT[f"{t}-{a}"] = f"{eun(NATIVE[t-1])} {wa(NATIVE[a-1])} {NATIVE[t-a-1]}!"
SPLIT_ROUNDS = [3, 4, 5, 5, 6, 6, 7, 7]          # 라운드별 합계

# ── 9. 10 만들기 : 보수 문장  "일곱과 셋을 모으면 열!" ──
TEN = {a: f"{wa(NATIVE[a-1])} {eul(NATIVE[10-a-1])} 모으면 열!" for a in range(1, 10)}

# ── 10. 숫자 쓰기 + 5. 계단에서 재사용 : "숫자 삼, 셋!" (1~20) ──
DIGIT = [f"숫자 {SINO[i]}, {NATIVE[i]}!" for i in range(20)]

# ── 섹터 안내 (섹터 입장 시 1회) ──
INTRO = [
    "별이 반짝! 몇 개인지 한눈에 맞혀 봐!",
    "배고픈 친구들에게 먹이를 주자!",
    "진주 개수랑 숫자를 짝지어 봐!",
    "어느 쪽이 더 많을까? 잘 보고 골라 봐!",
    "계단에서 숫자가 사라졌어! 찾아 줄래?",
    "치즈를 두 접시에 나눠 담아 보자!",
    "이야기를 듣고 모두 몇 개인지 맞혀 봐!",
    "이야기를 듣고 몇 개 남았는지 맞혀 봐!",
    "진주를 모아 열 개짜리 목걸이를 만들자!",
    "숫자를 예쁘게 따라 써 보자!",
]

PRAISE = ["딩동댕! 정답이야!", "우와, 정말 잘했어!", "참 잘했어요!",
          "대단한걸!", "그렇지! 맞았어!", "완벽해!"]
RETRY  = ["음, 다시 한번 해 볼까?", "괜찮아, 천천히 다시 세어 보자.", "아깝다! 한 번 더!"]

PHRASE = {
    "welcome":  "수 놀이에 온 걸 환영해! 무슨 놀이를 할까?",
    "done":     "우와, 다 했어요! 참 잘했어요!",
    "allDone":  "열 가지 놀이를 모두 다 했어요! 정말 대단해요!",
    "flashQ":   "별이 몇 개였을까?",
    "allQ개":   "모두 몇 개일까?",
    "allQ마리": "모두 몇 마리일까?",
    "allQ송이": "모두 몇 송이일까?",
    "leftQ개":  "몇 개 남았을까?",
    "leftQ마리":"몇 마리 남았을까?",
    "leftQ송이":"몇 송이 남았을까?",
    "moreQ":    "더 많은 쪽을 골라 봐!",
    "lessQ":    "더 적은 쪽을 골라 봐!",
    "sameA":    "둘이 똑같아요!",
    "missQ":    "빠진 숫자를 찾아 봐!",
    "tenQ":     "몇 개 더 있으면 열이 될까?",
    "matchQ1":  "진주가 몇 개인지 숫자를 골라 봐!",
    "matchQ2":  "숫자만큼 진주가 있는 쪽을 골라 봐!",
    "splitDo":  "접시를 눌러서 치즈를 나눠 줘!",
    "zero":     "맞았어! 하나도 안 남았어!",
    "traceRe":  "괜찮아, 다시 한번 써 볼까?",
}

# ── 전체 발화 목록 (tts_math.py 가 사용) ──
def utterances():
    want = []
    def add(t):
        if t and t not in want: want.append(t)
    for t in NATIVE: add(t)
    for t in DIGIT: add(t)
    add("영")
    for r in FEED: add(r["text"])
    for r in ADD:  add(r["text"])
    for r in SUB:  add(r["text"])
    for t in SPLIT.values(): add(t)
    for t in TEN.values():   add(t)
    for t in INTRO:  add(t)
    for t in PRAISE: add(t)
    for t in RETRY:  add(t)
    for t in PHRASE.values(): add(t)
    return want

# ── 앱에 주입할 데이터 블록 (build_math.py 가 JSON 으로 심는다) ──
def data():
    return dict(level=1, native=NATIVE, sino=SINO, digit=DIGIT,
                feed=FEED, add=ADD, sub=SUB,
                split=SPLIT, splitRounds=SPLIT_ROUNDS, ten=TEN,
                intro=INTRO, praise=PRAISE, retry=RETRY, phrase=PHRASE)

if __name__ == "__main__":
    u = utterances()
    print(f"발화 {len(u)}개, {sum(len(t) for t in u):,}자")
