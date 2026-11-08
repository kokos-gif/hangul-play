# 수 놀이 콘텐츠 정의 — 문제 세트 + 모든 음성 발화 목록.
# 원칙 : 앱이 말하는 문장은 전부 여기서 나온다(유한 집합) → 로컬 TTS 프리렌더 가능.
#        문제를 고치면 tts_math.py 를 다시 돌려 새 문장만 받으면 된다.
# 레벨 구조 : 지금은 LEVEL 1 (만 6세). 레벨 2(6.5~7세)는 LEVEL2_PLAN.md 의 커리큘럼대로
#             이 파일에 FEED2/ADD2/... 를 추가하고 code.html 의 SECTORS 에 level:2 항목을 얹는다.

# 앱 버전 : 1.x = 1단계, 2.x = 2단계 추가, 3.0 = 모양·규칙 탐험 추가 (2026-11-01),
#           3.1 = 4단계 수 감각 3과정 추가 (2026-11-08)
VERSION = "3.1"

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

# ── 2. 먹이 주기 : 캐릭터가 겹치지 않는 8라운드 (진입할 때 순서를 섞는다) ──
FEED = [
    dict(who="🐿️", item="🍎", n=3,  text="다람쥐에게 사과 세 개를 주자!"),
    dict(who="🐼", item="🍓", n=5,  text="판다에게 딸기 다섯 개를 주자!"),
    dict(who="🐵", item="🍪", n=7,  text="원숭이에게 쿠키 일곱 개를 주자!"),
    dict(who="🐰", item="🥕", n=6,  text="토끼에게 당근 여섯 개를 주자!"),
    dict(who="🐢", item="🍇", n=9,  text="거북이에게 포도 아홉 개를 주자!"),
    dict(who="🧜", item="🐚", n=10, text="인어공주에게 조개 열 개를 주자!"),
    dict(who="🧒", item="🍬", n=12, text="아이에게 사탕 열두 개를 주자!"),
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
SPLIT_THEMES = [
    dict(item="🍎", who=["🐰", "🐻"]), dict(item="🍓", who=["🐵", "🐼"]),
    dict(item="🍊", who=["🐧", "🐤"]), dict(item="🍇", who=["🦊", "🐢"]),
    dict(item="🍒", who=["🐱", "🐶"]), dict(item="🍉", who=["🦁", "🐘"]),
    dict(item="🍐", who=["🦒", "🦓"]), dict(item="🍑", who=["🐨", "🐒"]),
]

# ── 9. 10 만들기 : 보수 문장  "일곱과 셋을 모으면 열!" ──
TEN = {a: f"{wa(NATIVE[a-1])} {eul(NATIVE[10-a-1])} 모으면 열!" for a in range(1, 10)}

# ── 10. 숫자 쓰기 + 5. 계단에서 재사용 : "숫자 삼, 셋!" (1~20) ──
DIGIT = [f"숫자 {SINO[i]}, {NATIVE[i]}!" for i in range(20)]
ANSWER = ["정답은 영!"] + [f"정답은 {NATIVE[i]}!" for i in range(20)]

# ════════════════════════════════════════════════════════════
# 레벨 2 (6.5~7세 · 초1) — CCSS 1학년 표준 매핑
#   십과낱개 K.NBT.1 · 묶음세기/숫자표 1.NBT · 뛰어세기 1.OA.5 · 홀짝 2.OA.3(선행)
#   받아올림/내림 1.OA.6 · 세 수 1.OA.2 · 시계 1.MD.3 · 길이 1.MD.1/2
# ════════════════════════════════════════════════════════════

def _iga(w):  return w + ("이" if _bat(w) else "가")

# 11. 십과 낱개 : 열 묶음 하나 + 낱개 k → 10+k
TEEN = {k: dict(q=f"열 개 묶음 하나와 낱개 {NATIVE[k-1]}! 모두 몇 개일까?",
                fact=f"열과 {eul(NATIVE[k-1])} 모으면 {SINO[9+k]}!") for k in range(1, 10)}

# 12. 묶음 세기 : 십씩 n묶음 (10~50)
TENS_WORD = {10:"십", 20:"이십", 30:"삼십", 40:"사십", 50:"오십"}

# 13. 뛰어 세기 : [시작, 간격] — 수열 다섯 칸 중 하나 비움
SKIP = [dict(step=2, seq=[2,4,6,8,10]),     dict(step=5, seq=[5,10,15,20]),
        dict(step=10, seq=[10,20,30,40,50]), dict(step=2, seq=[10,12,14,16,18]),
        dict(step=2, seq=[1,3,5,7,9]),       dict(step=10, seq=[10,20,30,40,50]),
        dict(step=5, seq=[5,10,15,20]),      dict(step=2, seq=[12,14,16,18,20])]

# 14. 홀짝 : 둘씩 짝짓기
ODD_ROUNDS = [4, 5, 6, 7, 8, 9, 10, 3]
ODD_FACT = {n: (f"{eun(NATIVE[n-1])} 둘씩 짝이 딱 맞아! 짝수야!" if n % 2 == 0
                else f"{eun(NATIVE[n-1])} 하나가 남아! 홀수야!") for n in range(3, 11)}
ODD_Q = "둘씩 짝을 지어 봐! 남는 친구가 있을까?"
ODD_A = "짝이 맞아요"
ODD_B = "하나 남아요"

# 15. 받아올림 덧셈 (합 11~16) : 십 만들기 전략
CARRY = []
for a, b in [(9,4),(8,5),(9,6),(7,4),(8,6),(9,3),(6,5),(7,6)]:
    s, r = a + b, a + b - 10
    CARRY.append(dict(a=a, b=b, q=f"{SINO[a-1]} 더하기 {SINO[b-1]}!",
                      fact=f"십을 만들고 {_iga(SINO[r-1])} 남아서 {SINO[s-1]}!"))

# 16. 받아내림 뺄셈 (11~16 에서)
BORROW = []
for a, b in [(13,5),(12,6),(11,4),(14,5),(15,7),(13,8),(16,7),(12,5)]:   # 정답 8,6,7,9,8,5,9,7 — 한 답에 몰리지 않게
    BORROW.append(dict(a=a, b=b, q=f"{SINO[a-1]} 빼기 {SINO[b-1]}!",
                       fact=f"{SINO[a-1]} 빼기 {eun(SINO[b-1])} {SINO[a-b-1]}!"))

# 17. 세 수 더하기 (1.OA.2)
TRIPLE = [
    dict(n=[2,3,1], item="🍎", q="개",   text="사과가 두 개 있는데, 세 개 더 오고, 하나가 더 왔어요!"),
    dict(n=[3,2,2], item="🍪", q="개",   text="쿠키가 세 개 있는데, 두 개 더 굽고, 두 개를 또 구웠어요!"),
    dict(n=[1,4,2], item="⭐", q="개",   text="별이 하나 떠 있는데, 네 개가 더 뜨고, 두 개가 또 떴어요!"),
    dict(n=[2,2,2], item="🌸", q="송이", text="꽃이 두 송이 피고, 두 송이 더 피고, 또 두 송이 피었어요!"),
    dict(n=[4,3,2], item="🐚", q="개",   text="조개를 네 개 줍고, 세 개 더 줍고, 두 개를 또 주웠어요!"),
    dict(n=[3,3,3], item="🎈", q="개",   text="풍선을 세 개 불고, 세 개 더 불고, 또 세 개를 불었어요!"),
    dict(n=[5,2,3], item="🐤", q="마리", text="병아리 다섯 마리에, 두 마리가 오고, 세 마리가 더 왔어요!"),
    dict(n=[2,4,2], item="🥕", q="개",   text="당근을 두 개 뽑고, 네 개 더 뽑고, 두 개를 또 뽑았어요!"),
]

# 18. 시계 보기 (정시)
HOUR_WORD = ["한","두","세","네","다섯","여섯","일곱","여덟","아홉","열","열한","열두"]
CLOCK = {h: f"{HOUR_WORD[h-1]} 시야!" for h in range(1, 13)}
CLOCK_HOURS = [3, 7, 1, 9, 12, 5, 10, 6]
CLOCK_Q = "짧은바늘을 잘 봐! 지금 몇 시일까?"

# 19. 길이 재기
LEN_QA = "더 긴 쪽을 골라 봐!"
LEN_QB = "막대가 몇 칸일까? 세어 봐!"
LEN_FACT = "나란히 놓고 재 보면 어느 게 긴지 알 수 있어!"
LEN_ROUNDS = [dict(t="cmp", a=5, b=8), dict(t="unit", n=4), dict(t="cmp", a=9, b=6),
              dict(t="unit", n=6), dict(t="cmp", a=4, b=7), dict(t="unit", n=8),
              dict(t="cmp", a=10, b=7), dict(t="unit", n=5)]

# 20. 숫자표 탐험 (1~20, 아래 칸 = +10)
GRID_FACT = "옆으로 가면 일씩, 아래로 가면 십씩 커져!"

INTRO2 = [
    "열 개 묶음과 낱개! 십과 낱개로 세어 보자!",
    "십씩 묶어 세면 빨라! 십, 이십, 삼십!",
    "폴짝폴짝 뛰어 세기! 규칙을 찾아 봐!",
    "둘씩 짝을 지어 보자! 짝수일까, 홀수일까?",
    "십을 만들면 덧셈이 쉬워져!",
    "큰 수 빼기! 십을 헤치면 돼!",
    "세 번 더하기! 이야기를 잘 들어 봐!",
    "째깍째깍! 시계 바늘을 읽어 보자!",
    "어느 게 더 길까? 재어 보자!",
    "숫자표에는 규칙이 숨어 있어!",
]

# ══ 레벨 3 : 모양·규칙 탐험 (만 5~6세 · CCSS K.G·K.MD · Clements·Sarama 학습궤적, PLAN.md 참조) ══
# 문제(모양·색·방향·무늬)는 engines.js 가 그때그때 만든다. 여기에는 짧은 고정 문장만 둔다.
INTRO3 = [
    "모양 탐정 놀이! 진짜 모양을 모두 찾아 봐!",
    "뾰족한 곳과 곧은 선을 세어 보자!",
    "막대를 옮겨서 모양을 만들어 보자!",
    "조각을 모아서 그림을 완성해 보자!",
    "상자 모양, 둥근기둥 모양, 공 모양! 굴리고 쌓아 보자!",
    "곰을 말한 곳에 놓아 줘!",
    "무늬의 규칙을 찾아서 이어 가 보자!",
    "되풀이되는 덩어리를 찾아보자!",
    "같은 것끼리 나누고 세어 보자!",
    "어느 쪽이 더 무거울까? 물은 어디에 더 많이 들어갈까?",
]

# 과정 끝에 보호자에게 보여 주는 '화면 밖 놀이' (IES 권고 4). 글로만 보여 주고 읽어 주지 않는다.
HOME3 = [
    "집 안에서 세모 모양 물건을 세 가지 찾아 보세요. 비스듬한 세모도 세모예요.",
    "책이나 상자의 모서리를 손가락으로 짚으며 함께 세어 보세요.",
    "면봉이나 빨대로 세모와 네모를 만들어 보세요.",
    "색종이를 대각선으로 잘라 세모 두 개로 네모를 만들어 보세요.",
    "장난감을 굴려 보고 쌓아 보며 '왜 굴러갈까?' 하고 물어보세요.",
    "인형을 숨기고 '위·아래·옆·뒤' 말로만 힌트를 주세요.",
    "숟가락과 포크를 번갈아 놓으며 다음에 올 것을 맞혀 보세요.",
    "박수-발 구르기-박수-발 구르기처럼 몸으로 무늬를 만들어 보세요.",
    "빨래를 갤 때 양말을 색깔별로 나누고 개수를 세어 보세요.",
    "양손에 물건을 들어 무게를 비교하고, 컵으로 물을 옮겨 부어 보세요.",
]

# 정답 뒤에는 '비슷해 보여서'가 아니라 정의하는 특징을 말한다 (Fisher et al., 2013 안내된 놀이).
L3 = {
    # 21 모양 탐정
    "findQ": {"tri": "세모를 모두 찾아 봐!", "sq": "네모를 모두 찾아 봐!", "circ": "동그라미를 모두 찾아 봐!"},
    "fact": {"tri": "곧은 선 셋, 뾰족한 곳 셋이면 세모야!",
             "sq": "곧은 선 넷, 뾰족한 곳 넷이면 네모야!",
             "circ": "뾰족한 곳 없이 동그랗게 이어지면 동그라미야!"},
    "turned": "돌아가 있어도, 길쭉해도 같은 모양이야!",
    "gap": "선이 끊어졌어! 모양은 닫혀 있어야 해.",
    "curve": "구부러진 선이 있어! 곧은 선이어야 해.",
    "point": "뾰족한 곳이 있어! 동그라미가 아니야.",
    # 22 뾰족한 곳·곧은 선
    "cornerQ": "뾰족한 곳을 하나씩 눌러 봐!",
    "cornerN": "뾰족한 곳은 몇 개일까?",
    "sideGo": "곧은 선도 세어 보자!",
    "sideFact": {3: "뾰족한 곳 셋, 곧은 선 셋! 세모야!",
                 4: "뾰족한 곳 넷, 곧은 선 넷! 네모야!",
                 5: "뾰족한 곳 다섯, 곧은 선 다섯! 세모도 네모도 아니야!",
                 6: "뾰족한 곳 여섯, 곧은 선 여섯! 세모도 네모도 아니야!"},
    # 23 막대로 만들기
    "stickQ": "막대를 옮겨서 빈 곳을 채워 봐!",
    "stickDots": "점과 점을 막대로 이어서 모양을 만들어 봐!",
    "stickLen": "길이가 안 맞아! 다른 막대를 골라 봐.",
    # 24 모양 퍼즐
    "puzQ": "조각을 옮겨서 그림을 채워 봐! 세모는 눌러서 돌릴 수 있어.",
    "puzTri": "이번엔 세모만 있어! 세모 두 개로 네모를 채워 봐!",
    "puzTurn": "돌려서 맞춰 봐!",
    "puzFact": "모양을 모으면 그림이 돼!",
    "puzTriFact": "세모 두 개를 붙이면 네모가 돼!",
    # 25 상자·기둥·공
    "rollGo": "하나씩 눌러서 굴려 보자!",
    "rollQ": "굴러가지 않는 건 무엇일까?",
    "rollFact": "공 모양은 잘 굴러가! 둥근기둥 모양은 눕히면 굴러가!",
    "stackGo": "하나씩 눌러서 쌓아 보자!",
    "stackQ": "쌓을 수 없는 건 무엇일까?",
    "stackFact": "평평한 면이 있으면 쌓을 수 있어!",
    "solidQ": "같은 모양끼리 바구니에 넣어 봐!",
    "solidFact": "상자 모양은 평평한 면만, 공 모양은 둥근 면만 있어!",
    "solid": {"box": "상자 모양!", "cyl": "둥근기둥 모양!", "ball": "공 모양!"},
    # 26 어디에 있을까 (K.G.1 위치어)
    "posDrag": {"top": "곰을 책상 위에 놓아 봐!", "under": "곰을 책상 아래에 놓아 봐!",
                "side": "곰을 책상 옆에 놓아 봐!", "in": "곰을 바구니 안에 넣어 봐!"},
    "posPic": {"top": "곰이 상자 위에 있는 그림을 골라 봐!", "front": "곰이 상자 앞에 있는 그림을 골라 봐!",
               "back": "곰이 상자 뒤에 있는 그림을 골라 봐!", "side": "곰이 상자 옆에 있는 그림을 골라 봐!",
               "in": "곰이 상자 안에 있는 그림을 골라 봐!"},
    "posOk": {"top": "맞아! 위에 있어!", "under": "맞아! 아래에 있어!", "side": "맞아! 옆에 있어!",
              "in": "맞아! 안에 있어!", "front": "맞아! 앞에 있어!", "back": "맞아! 뒤에 있어!"},
    # 27·28 무늬 (Rittle-Johnson 연구의 고치기·똑같이·이어 가기·단위 찾기·옮기기)
    "patFix": "무늬에서 틀린 곳을 찾아 눌러 봐!",
    "patDup": "위 무늬랑 똑같이 만들어 봐!",
    "patExt": "다음에 올 것을 이어서 놓아 봐!",
    "patFact": "똑같은 덩어리가 되풀이되면 무늬야!",
    "unitQ": "되풀이되는 덩어리는 어느 것일까?",
    "unitFact": "이 덩어리가 계속 되풀이돼!",
    "trans": "다른 모양으로 똑같은 규칙을 만들어 봐!",
    "sound": "북과 종으로 같은 규칙을 연주해 봐!",
    "transFact": "모양이 달라도 규칙은 같아!",
    # 29 나누고 세기 (K.MD.3, 1.MD.4)
    "sortBy": {"color": "색깔대로 바구니에 나눠 담아 봐!", "shape": "모양대로 바구니에 나눠 담아 봐!",
               "size": "크기대로 바구니에 나눠 담아 봐!"},
    "sortAgain": {"color": "이번에는 색깔대로 다시 나눠 볼까?", "shape": "이번에는 모양대로 다시 나눠 볼까?"},
    "mostQ": "어느 바구니가 가장 많을까?",
    "sortFact": "나누어 세면 한눈에 비교할 수 있어!",
    "rethink": "기준이 바뀌면 나누는 방법도 바뀌어!",
    # 30 무겁다·많이 들어간다 (K.MD.1·2 직접 비교)
    "scalePut": "두 물건을 저울에 올려 봐!",
    "heavyQ": "어느 쪽이 더 무거울까? 같으면 가운데를 눌러 봐!",
    "down": "내려간 쪽이 더 무거워!",
    "big": "크다고 꼭 무거운 건 아니야!",
    "same": "저울이 평평해! 무게가 같아!",
    "pour": "물이 가득 든 통을 옆 통에 부어 봐!",
    "spill": "물이 넘쳤어!",
    "room": "물이 다 들어가고 자리가 남았어!",
    "moreQ": "어느 통에 물이 더 많이 들어갈까?",
    "tallFact": "키가 크다고 물이 더 많이 들어가는 건 아니야!",
    # 진행 조정 (IES 권고 3) : 두 번 틀린 판의 쉬운 변형을 과정 끝에 한 번 더
    "redo": "아까 놀이를 한 번 더 해 보자!",
}

# ── 레벨 4 : 수 감각 (PLAN.md 레벨 4) ──
INTRO4 = [
    "주사위를 굴려서 숫자길을 따라가 보자!",
    "줄 위에서 수가 어디쯤 있는지 찾아보자!",
    "이야기를 듣고 물건으로 만들어 보면서 풀어 보자!",
]
HOME4 = [
    "종이에 1부터 10까지 칸을 한 줄로 그리고, 주사위를 굴려 말을 옮기며 칸의 수를 함께 말해 보세요.",
    "줄넘기 줄 양 끝을 0과 10이라고 하고, '5는 어디쯤일까?' 하며 인형을 놓아 보세요.",
    "간식을 나눌 때 '몇 개 더 있으면 다섯 개가 될까?' 하고 묻고, 직접 놓아 보며 세게 하세요.",
]
HOMES = HOME3 + HOME4          # 앱의 home 번호는 이 목록 기준 (3단계 0~9, 4단계 10~12)

# 31 숫자길 보드게임 (Siegler & Ramani 2008) : 판 크기, 출발 칸, 주사위 눈, 도착 칸 미리 맞히기, 토끼와 번갈아
BOARD = [
    dict(n=10, start=0,  die=[1, 2]),
    dict(n=10, start=0,  die=[1, 2, 3]),
    dict(n=10, start=3,  die=[1, 2, 3], pred=True),
    dict(n=10, start=5,  die=[1, 2],    pred=True),
    dict(n=20, start=8,  die=[1, 2, 3]),
    dict(n=20, start=11, die=[2, 3],    pred=True),
    dict(n=20, start=4,  die=[1, 2, 3], race=True),
    dict(n=20, start=9,  die=[1, 2, 3], race=True, pred=True),
]
BOARD_EASY = dict(n=10, start=0, die=[1, 2])

# 32 수직선 어디쯤? (Siegler & Booth 2004) : t 후보 중 하나를 고른다. mid=한가운데 눈금을 처음부터 보여 줌, flag=거꾸로
LINE = [
    dict(max=10, t=[5]),
    dict(max=10, t=[1, 9]),
    dict(max=10, t=[3, 7], mid=True),
    dict(max=10, t=[8, 2, 6, 4]),
    dict(max=20, t=[10]),
    dict(max=20, t=[15, 5], mid=True),
    dict(max=20, t=[13, 17, 6, 4]),
    dict(max=20, t=[15, 5, 18], flag=True),
]
LINE_EASY = dict(max=10, t=[2, 3, 4, 6, 7, 8], ticks=True)

# 33 이야기 문제 여러 모양 (CGI, 1.OA.1) : 이야기대로 물건을 만들어 본 뒤 답한다. eq 의 ▢ 가 답 자리.
#   add=바뀐 양 모름(더하기)  sep=바뀐 양 모름(빼기)  cmp=비교(차이 모름)  part=부분 모름  start=처음 모름
STORY4 = [
    dict(t="add", item="🍎", start=3, total=5, ans=2, eq="3 + ▢ = 5",
         text="나무에 사과가 세 개 있었어요. 사과가 더 열려서 모두 다섯 개가 됐어요.",
         do="사과 상자를 눌러서 다섯 개를 만들어 봐!", q="사과가 몇 개 더 열렸을까?",
         fact="셋에서 둘을 더하면 다섯! 두 개가 더 열렸어!"),
    dict(t="sep", item="🍪", start=7, left=4, ans=3, eq="7 − ▢ = 4",
         text="쿠키가 일곱 개 있었어요. 곰이 몇 개를 먹었더니 네 개가 남았어요.",
         do="쿠키를 눌러서 먹어 봐! 네 개가 남을 때까지!", q="곰은 쿠키를 몇 개 먹었을까?",
         fact="일곱에서 셋을 빼면 넷! 세 개를 먹었어!"),
    dict(t="cmp", item="🍬", big=5, small=3, who=["🐻", "🐰"], ans=2, eq="5 − 3 = ▢",
         text="곰은 사탕이 다섯 개, 토끼는 사탕이 세 개 있어요.",
         do="짝이 없는 곰의 사탕을 눌러 봐!", q="곰이 토끼보다 사탕이 몇 개 더 많을까?",
         fact="짝을 지으면 두 개가 남아! 곰이 두 개 더 많아!"),
    dict(t="part", item="🌹", item2="🌻", whole=6, red=2, ans=4, eq="2 + ▢ = 6",
         text="꽃이 여섯 송이 있어요. 빨간 꽃이 두 송이, 나머지는 노란 꽃이에요.",
         do="물음표를 눌러서 노란 꽃을 피워 봐!", q="노란 꽃은 몇 송이일까?",
         fact="둘과 넷을 모으면 여섯! 노란 꽃은 네 송이야!"),
    dict(t="add", item="🐟", start=4, total=7, ans=3, eq="4 + ▢ = 7",
         text="어항에 물고기가 네 마리 있었어요. 물고기를 더 넣었더니 모두 일곱 마리가 됐어요.",
         do="물고기 상자를 눌러서 일곱 마리를 만들어 봐!", q="물고기를 몇 마리 더 넣었을까?",
         fact="넷에서 셋을 더하면 일곱! 세 마리를 더 넣었어!"),
    dict(t="cmp", item="🍓", big=7, small=4, who=["🔴", "🔵"], ans=3, eq="7 − 4 = ▢",
         text="빨간 접시에 딸기가 일곱 개, 파란 접시에 딸기가 네 개 있어요.",
         do="짝이 없는 딸기를 눌러 봐!", q="빨간 접시에 딸기가 몇 개 더 많을까?",
         fact="짝을 지으면 세 개가 남아! 세 개 더 많아!"),
    dict(t="sep", item="🎈", start=8, left=5, ans=3, eq="8 − ▢ = 5",
         text="풍선이 여덟 개 있었어요. 몇 개가 펑 터져서 다섯 개가 남았어요.",
         do="풍선을 눌러서 터뜨려 봐! 다섯 개가 남을 때까지!", q="풍선이 몇 개 터졌을까?",
         fact="여덟에서 셋을 빼면 다섯! 세 개가 터졌어!"),
    dict(t="start", item="🔵", total=6, added=2, ans=4, eq="▢ + 2 = 6",
         text="주머니에 구슬이 몇 개 있었어요. 두 개를 더 넣었더니 모두 여섯 개가 됐어요.",
         do="새로 넣은 반짝이는 구슬 두 개를 눌러서 꺼내 봐!", q="처음 주머니에는 구슬이 몇 개 있었을까?",
         fact="여섯에서 넣은 둘을 빼면 넷! 처음엔 네 개였어!"),
]
# 두 번 틀린 판은 같은 유형의 작은 수 문제로 다시 낸다
STORY4_EASY = {
    "add": dict(t="add", item="⭐", start=2, total=4, ans=2, eq="2 + ▢ = 4",
                text="별이 두 개 있었어요. 별이 더 떠서 모두 네 개가 됐어요.",
                do="별 상자를 눌러서 네 개를 만들어 봐!", q="별이 몇 개 더 떴을까?",
                fact="둘에서 둘을 더하면 넷! 두 개가 더 떴어!"),
    "sep": dict(t="sep", item="🍬", start=5, left=3, ans=2, eq="5 − ▢ = 3",
                text="사탕이 다섯 개 있었어요. 몇 개를 먹었더니 세 개가 남았어요.",
                do="사탕을 눌러서 먹어 봐! 세 개가 남을 때까지!", q="사탕을 몇 개 먹었을까?",
                fact="다섯에서 둘을 빼면 셋! 두 개를 먹었어!"),
    "cmp": dict(t="cmp", item="🍎", big=4, small=2, who=["🐻", "🐰"], ans=2, eq="4 − 2 = ▢",
                text="곰은 사과가 네 개, 토끼는 사과가 두 개 있어요.",
                do="짝이 없는 곰의 사과를 눌러 봐!", q="곰이 토끼보다 사과가 몇 개 더 많을까?",
                fact="짝을 지으면 두 개가 남아! 곰이 두 개 더 많아!"),
    "part": dict(t="part", item="🌹", item2="🌻", whole=4, red=1, ans=3, eq="1 + ▢ = 4",
                 text="꽃이 네 송이 있어요. 빨간 꽃이 한 송이, 나머지는 노란 꽃이에요.",
                 do="물음표를 눌러서 노란 꽃을 피워 봐!", q="노란 꽃은 몇 송이일까?",
                 fact="하나와 셋을 모으면 넷! 노란 꽃은 세 송이야!"),
    "start": dict(t="start", item="🔵", total=3, added=1, ans=2, eq="▢ + 1 = 3",
                  text="주머니에 구슬이 몇 개 있었어요. 한 개를 더 넣었더니 모두 세 개가 됐어요.",
                  do="새로 넣은 반짝이는 구슬을 눌러서 꺼내 봐!", q="처음 주머니에는 구슬이 몇 개 있었을까?",
                  fact="셋에서 넣은 하나를 빼면 둘! 처음엔 두 개였어!"),
}

L4 = {
    # 31 숫자길
    "roll": "주사위를 눌러 굴려 봐!",
    "go": {1: "한 칸 가자!", 2: "두 칸 가자!", 3: "세 칸 가자!"},
    "step": "다음 칸을 하나씩 눌러 봐!",
    "oneByOne": "한 칸씩 차례로 가야 해!",
    "startHere": "여기서 출발해!",
    "predQ": "어느 칸에 도착할까? 먼저 맞혀 봐!",
    "predOk": "맞혀 봤어! 정말 거기 도착하는지 가 보자!",
    "goal": "끝까지 왔어! 오른쪽으로 갈수록 수가 커져!",
    "race": "토끼랑 번갈아 가 보자!",
    "rabbit": "이번엔 토끼 차례!",
    "raceQ": "누가 더 큰 수에 있을까?",
    "raceFact": "더 멀리 간 쪽이 더 큰 수야!",
    # 32 수직선
    "lineQ": "이 수는 줄 어디쯤 있을까? 눌러 봐!",
    "left": "조금 더 왼쪽이야!",
    "right": "조금 더 오른쪽이야!",
    "mid": {10: "다섯은 영과 열의 한가운데야!", 20: "열은 영과 스물의 한가운데야!"},
    "midHint": "한가운데를 보고 생각해 봐!",
    "flagQ": "깃발은 어느 수에 꽂혀 있을까?",
    "lineFact": "오른쪽으로 갈수록 수가 커지고, 한 칸 한 칸이 똑같이 떨어져 있어!",
    # 33 이야기 문제
    "pairWrong": "짝이 있는 건 빼고, 짝이 없는 것만 눌러 봐!",
    "startWrong": "반짝이는 구슬만 꺼내 봐!",
    "allDone": "세 가지 놀이를 모두 다 했어요! 정말 대단해요!",
}

def _flat(v):
    if isinstance(v, dict):
        for x in v.values(): yield from _flat(x)
    else:
        yield v

# ── 섹터 안내 (섹터 입장 시 1회) ──
INTRO = [
    "별이 반짝! 몇 개인지 한눈에 맞혀 봐!",
    "배고픈 친구들에게 먹이를 주자!",
    "진주 개수랑 숫자를 짝지어 봐!",
    "어느 쪽이 더 많을까? 잘 보고 골라 봐!",
    "계단에서 숫자가 사라졌어! 찾아 줄래?",
    "과일을 두 접시에 나눠 담아 보자!",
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
    "splitDo":  "둥근 접시를 눌러서 과일을 나눠 줘!",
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
    for t in ANSWER: add(t)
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
    # ── 레벨 2 ──
    for v in TEEN.values(): add(v["q"]); add(v["fact"])
    for t in TENS_WORD.values(): add(t)
    for t in ODD_FACT.values(): add(t)
    add(ODD_Q); add(ODD_A); add(ODD_B)
    for v in CARRY: add(v["q"]); add(v["fact"])
    for v in BORROW: add(v["q"]); add(v["fact"])
    for v in TRIPLE: add(v["text"])
    for t in CLOCK.values(): add(t)
    add(CLOCK_Q); add(LEN_QA); add(LEN_QB); add(LEN_FACT); add(GRID_FACT)
    for t in INTRO2: add(t)
    # ── 레벨 3 ──
    for t in INTRO3: add(t)
    for t in _flat(L3): add(t)
    # ── 레벨 4 ──
    for t in INTRO4: add(t)
    for t in _flat(L4): add(t)
    for r in STORY4 + list(STORY4_EASY.values()):
        for k in ("text", "do", "q", "fact"): add(r[k])
    return want

# ── 앱에 주입할 데이터 블록 (build_math.py 가 JSON 으로 심는다) ──
def data():
    return dict(version=VERSION, level=4, native=NATIVE, sino=SINO, digit=DIGIT, answer=ANSWER,
                feed=FEED, add=ADD, sub=SUB,
                split=SPLIT, splitRounds=SPLIT_ROUNDS, splitThemes=SPLIT_THEMES, ten=TEN,
                intro=INTRO + INTRO2 + INTRO3 + INTRO4, home3=HOMES, l3=L3, l4=L4,
                board=BOARD, boardEasy=BOARD_EASY, line=LINE, lineEasy=LINE_EASY,
                story4=STORY4, story4Easy=STORY4_EASY, praise=PRAISE, retry=RETRY, phrase=PHRASE,
                teen=TEEN, tensWord=TENS_WORD, skip=SKIP,
                oddRounds=ODD_ROUNDS, oddFact=ODD_FACT, oddQ=ODD_Q, oddA=ODD_A, oddB=ODD_B,
                carry=CARRY, borrow=BORROW, triple=TRIPLE,
                clock=CLOCK, clockHours=CLOCK_HOURS, clockQ=CLOCK_Q,
                lenQA=LEN_QA, lenQB=LEN_QB, lenFact=LEN_FACT, lenRounds=LEN_ROUNDS,
                gridFact=GRID_FACT)

if __name__ == "__main__":
    u = utterances()
    print(f"발화 {len(u)}개, {sum(len(t) for t in u):,}자")
