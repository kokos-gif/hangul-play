"""만들어 줘! 놀이터 v0.1 시제품 — 카드·과정 데이터 (설계 = PLAN.md, 1·5·6과정)."""

VERSION = "0.1"

# 주문 카드 다섯 칸. (키, 이름, 그림)
SLOTS = [
    ("who", "누가?", "👤"),
    ("act", "어떻게?", "🏃"),
    ("where", "어디서?", "🗺️"),
    ("size", "얼마나 크게?", "📏"),
    ("count", "몇 번?", "🔢"),
]

CARDS = {
    "who": [("cat", "고양이", "🐱"), ("dog", "강아지", "🐶"), ("rabbit", "토끼", "🐰"), ("car", "자동차", "🚗")],
    "act": [("jump", "뛰어", "⤴️"), ("run", "달려", "⬅️"), ("spin", "빙글빙글", "🔄"), ("dance", "춤춰", "💃")],
    "where": [("forest", "숲", "🌳"), ("sea", "바다", "🌊"), ("night", "밤하늘", "🌙")],
    # 크기 그림은 엔진이 점 크기로 그린다. "크게"는 곧이곧대로 엔진이 화면 가득으로 만든다.
    "size": [("small", "작게", "s"), ("bit", "조금 크게", "m"), ("big", "크게", "l"), ("huge", "아주아주 크게", "xl")],
    "count": [(1, "한 번", "1"), (2, "두 번", "2"), (3, "세 번", "3")],
}

# 곧이곧대로 규칙 — 엔진은 언제나 이렇게 만들고, 과정이 고른 규칙만 뚝딱이가 말로 알려 준다.
LITERAL = {
    "big": "크게라고 해서 아주아주 크게 만들었어! 네가 원한 거 맞아?",
    "forever": "몇 번인지 안 말해서 멈추지 않고 계속해! 네가 원한 거 맞아?",
    "nowhere": "어디인지 몰라서 아무것도 없는 하얀 곳에 만들었어! 네가 원한 거 맞아?",
}

LINES = {
    "welcome": "만들어 줘 놀이터에 온 걸 환영해! 나는 만드는 로봇 뚝딱이야. 너는 감독이야.",
    "building": "뚝딱뚝딱, 만들고 있어!",
    "check": "다 만들었어! 네가 원한 거 맞아?",
    "right": "와, 맞았어! 멋진 감독이야!",
    "look_again": "음, 오른쪽 그림이랑 다시 비교해 볼까?",
    "find_diff": "어디가 다른지 같이 볼까? 반짝이는 카드를 바꿔 봐.",
    "same_already": "다시 봐. 똑같이 만들어진 것 같아!",
    "free_yes": "네가 시킨 대로 만들었어! 정말 멋져!",
    "free_no": "그럼 카드를 바꿔서 다시 시켜 줘.",
    "need_card": "카드를 먼저 골라 줘.",
    "press_make": "다 골랐으면 만들어 줘 버튼을 눌러 봐.",
    "course_done": "과정 끝! 별을 받았어.",
    "pre_start": "먼저 해 보기! 마지막 문제를 바로 해 봐.",
    "pre_pass": "벌써 할 줄 아는구나! 이 과정은 건너뛰어도 돼.",
    "pre_fail": "잘했어! 처음부터 하면 더 쉬워. 같이 해 보자.",
    "tap_wrong": "틀린 카드를 콕 눌러 줘.",
    "slot_ok": "그 카드는 맞아. 다른 곳을 찾아봐.",
    "which_card": "어떤 카드로 바꿀까?",
    "still_diff": "아직 달라. 다시 골라 볼까?",
    "one_more": "하나 고쳤어! 또 다른 곳이 있나 봐.",
    "clear": "카드를 뺐어.",
}

COURSES = [
    {
        "id": "c1", "no": 1, "title": "하나 시키기", "emoji": "👆",
        "intro": "카드 한 장만 놓아도 뚝딱이가 만들어 줘. 누구를 만들까?",
        "outro": "카드 한 장으로도 만들 수 있지? 다음엔 더 자세히 시켜 보자.",
        "offscreen": "부모가 로봇이 되어 아이가 말한 동물 흉내를 그대로 해 주세요.",
        "rounds": [
            {"type": "free", "slots": ["who"], "say": "좋아하는 걸 하나 골라서 만들어 달라고 해 봐."},
            {"type": "match", "slots": ["who"], "target": {"who": "dog"},
             "say": "오른쪽 그림이랑 똑같이 만들어 달라고 해 봐."},
            {"type": "match", "slots": ["who"], "target": {"who": "car"},
             "say": "이번에도 오른쪽 그림이랑 똑같이 시켜 봐."},
            {"type": "free", "slots": ["who"], "say": "이번엔 네 마음대로! 또 만들어 달라고 해."},
        ],
    },
    {
        "id": "c5", "no": 5, "title": "뚝딱이가 잘못 알아들었어", "emoji": "🤔",
        "intro": "뚝딱이는 시킨 그대로만 만들어. 자세히 시켜야 해.",
        "outro": "시킨 그대로 만드니까, 자세히 말할수록 잘 만들어!",
        "offscreen": "'큰 거 줘' 놀이: 아이가 '큰 거'라고만 하면 엉뚱하게 큰 것을 건네고, 얼마나 큰지 말하게 해 주세요.",
        "rounds": [
            {"type": "match", "slots": ["who", "size"], "options": {"size": ["big"]},
             "target": {"who": "dog", "size": "bit"}, "literal": ["big"],
             "say": "오른쪽 강아지처럼 만들어 달라고 해 봐.",
             "unlock": {"options": {"size": ["small", "bit", "huge"]},
                        "say": "얼마나 크게인지 알려 줘. 크기 카드가 더 생겼어."}},
            {"type": "match", "slots": ["who", "act"], "target": {"who": "rabbit", "act": "jump", "count": 3},
             "literal": ["forever"], "say": "오른쪽 토끼처럼 만들어 달라고 해 봐. 몇 번 뛰는지 세어 봐.",
             "unlock": {"addSlots": ["count"], "say": "몇 번 할지 숫자 카드로 알려 줘."}},
            {"type": "match", "slots": ["who", "act"], "target": {"who": "cat", "act": "spin", "where": "night"},
             "literal": ["nowhere"], "say": "오른쪽 고양이처럼 만들어 달라고 해 봐.",
             "unlock": {"addSlots": ["where"], "say": "어디서 할지 알려 줘. 어디서 카드가 생겼어."}},
            {"type": "match", "slots": ["who", "act", "where", "size", "count"],
             "options": {"size": ["small", "bit", "big"]},
             "target": {"who": "dog", "act": "jump", "where": "forest", "size": "small", "count": 2},
             "literal": ["big", "forever", "nowhere"],
             "say": "이제 다섯 칸을 다 써서 오른쪽 그림처럼 자세히 시켜 봐."},
        ],
    },
    {
        "id": "c6", "no": 6, "title": "한 군데 고쳐 줘", "emoji": "🔧",
        "intro": "뚝딱이가 만들다가 틀렸어. 오른쪽 그림과 다른 카드를 찾아서 하나씩 고쳐 줘.",
        "outro": "한 번에 하나씩 고치면 잘 고칠 수 있어!",
        "offscreen": "틀린 그림 찾기를 함께 하고, 찾은 곳을 하나씩 손가락으로 짚어 말하게 해 주세요.",
        "rounds": [
            {"type": "fix", "slots": ["who", "act", "where"],
             "given": {"who": "cat", "act": "spin", "where": "sea"},
             "target": {"who": "cat", "act": "spin", "where": "night"},
             "say": "어디가 다를까? 틀린 카드를 콕 눌러 줘."},
            {"type": "fix", "slots": ["who", "act", "where", "count"],
             "given": {"who": "car", "act": "run", "where": "forest", "count": 3},
             "target": {"who": "car", "act": "run", "where": "forest", "count": 2},
             "say": "자동차가 몇 번 달리는지 세어 보고 틀린 카드를 찾아 줘."},
            {"type": "fix", "slots": ["who", "act", "where"],
             "given": {"who": "dog", "act": "dance", "where": "night"},
             "target": {"who": "rabbit", "act": "dance", "where": "forest"},
             "say": "이번엔 다른 곳이 두 군데야. 하나씩 고쳐 줘."},
        ],
    },
]


def data():
    return {
        "version": VERSION,
        "slots": [{"key": k, "label": label, "icon": icon} for k, label, icon in SLOTS],
        "cards": {slot: [{"id": c, "name": n, "icon": i} for c, n, i in items] for slot, items in CARDS.items()},
        "literal": LITERAL,
        "lines": LINES,
        "courses": COURSES,
    }


def utterances():
    """음성으로 미리 만들 문장 전부 (카드 이름·칸 이름 포함)."""
    out = list(LINES.values()) + list(LITERAL.values())
    out += [label for _, label, _ in SLOTS]
    for items in CARDS.values():
        out += [name for _, name, _ in items]
    for course in COURSES:
        out += [course["title"], course["intro"], course["outro"]]
        for r in course["rounds"]:
            out.append(r["say"])
            if "unlock" in r: out.append(r["unlock"]["say"])
    seen, uniq = set(), []
    for text in out:
        if text not in seen:
            seen.add(text); uniq.append(text)
    return uniq
