"""6~7세 한국 어린이를 위한 영어 입문 앱 검토용 콘텐츠.

정규 초등 영어 성취기준을 앞당겨 평가하지 않는다. 한글 안내를 발판으로
알파벳 탐색, 쉬운 소리 연결, 생활 낱말, 따라 쓰기, 초단문, 짧은 동화를 경험한다.
"""

ALPHABET = [
    ("A", "a", "apple", "사과", "🍎", "/æ/"),
    ("B", "b", "ball", "공", "⚽", "/b/"),
    ("C", "c", "cat", "고양이", "🐱", "/k/"),
    ("D", "d", "dog", "강아지", "🐶", "/d/"),
    ("E", "e", "egg", "달걀", "🥚", "/e/"),
    ("F", "f", "fish", "물고기", "🐟", "/f/"),
    ("G", "g", "goat", "염소", "🐐", "/g/"),
    ("H", "h", "hat", "모자", "🎩", "/h/"),
    ("I", "i", "igloo", "이글루", "🏠", "/ɪ/"),
    ("J", "j", "jam", "잼", "🍓", "/dʒ/"),
    ("K", "k", "kite", "연", "🪁", "/k/"),
    ("L", "l", "lion", "사자", "🦁", "/l/"),
    ("M", "m", "moon", "달", "🌙", "/m/"),
    ("N", "n", "nose", "코", "👃", "/n/"),
    ("O", "o", "orange", "오렌지", "🍊", "/ɒ/"),
    ("P", "p", "pig", "돼지", "🐷", "/p/"),
    ("Q", "q", "queen", "여왕", "👑", "/kw/"),
    ("R", "r", "rabbit", "토끼", "🐰", "/r/"),
    ("S", "s", "sun", "해", "☀️", "/s/"),
    ("T", "t", "tree", "나무", "🌳", "/t/"),
    ("U", "u", "umbrella", "우산", "☂️", "/ʌ/"),
    ("V", "v", "van", "승합차", "🚐", "/v/"),
    ("W", "w", "water", "물", "💧", "/w/"),
    ("X", "x", "box", "상자", "📦", "/ks/"),
    ("Y", "y", "yellow", "노랑", "🍋", "/j/"),
    ("Z", "z", "zebra", "얼룩말", "🦓", "/z/"),
]

WORDS = [
    dict(word="apple", ko="사과", emoji="🍎"),
    dict(word="ball", ko="공", emoji="⚽"),
    dict(word="cat", ko="고양이", emoji="🐱"),
    dict(word="dog", ko="강아지", emoji="🐶"),
    dict(word="egg", ko="달걀", emoji="🥚"),
    dict(word="fish", ko="물고기", emoji="🐟"),
    dict(word="hat", ko="모자", emoji="🎩"),
    dict(word="jam", ko="잼", emoji="🍓"),
    dict(word="kite", ko="연", emoji="🪁"),
    dict(word="lion", ko="사자", emoji="🦁"),
    dict(word="moon", ko="달", emoji="🌙"),
    dict(word="pig", ko="돼지", emoji="🐷"),
    dict(word="rabbit", ko="토끼", emoji="🐰"),
    dict(word="sun", ko="해", emoji="☀️"),
    dict(word="tree", ko="나무", emoji="🌳"),
    dict(word="water", ko="물", emoji="💧"),
]

SENTENCES = [
    dict(text="I am Sam.", ko="나는 샘이야.", scene="👦"),
    dict(text="I see a cat.", ko="고양이가 보여.", scene="👀 🐱"),
    dict(text="It is red.", ko="그것은 빨간색이야.", scene="🔴"),
    dict(text="This is my ball.", ko="이것은 내 공이야.", scene="🧒 ⚽"),
    dict(text="I like apples.", ko="나는 사과를 좋아해.", scene="😊 🍎"),
    dict(text="The dog can run.", ko="강아지는 달릴 수 있어.", scene="🐶 💨"),
    dict(text="The fish is blue.", ko="물고기는 파란색이야.", scene="🐟 🔵"),
    dict(text="A bird is in the tree.", ko="새가 나무에 있어.", scene="🐦 🌳"),
    dict(text="We play in the sun.", ko="우리는 햇빛 아래에서 놀아.", scene="🧒🧒 ☀️"),
    dict(text="Good night, Moon.", ko="잘 자, 달아.", scene="🌙 ⭐"),
]

STORIES = [
    dict(
        key="red_ball", title="Sam's Red Ball", ko="샘의 빨간 공", cover="👦 ⚽",
        pages=[
            dict(scene="👦 ⚽", lines=["Sam has a ball."], ko="샘에게 공이 있어."),
            dict(scene="🔴 ⚽", lines=["The ball is red.", "It is big."], ko="공은 빨갛고 커."),
            dict(scene="👦 🦶 ⚽", lines=["Sam kicks the ball."], ko="샘이 공을 차."),
            dict(scene="⚽ ➜ 🐶", lines=["The ball rolls to a dog."], ko="공이 강아지에게 굴러가."),
            dict(scene="🐶 ⚽ ➜ 👦", lines=["The dog brings it back."], ko="강아지가 공을 가져와."),
            dict(scene="👦 ❤️ 🐶", lines=["Sam says, “Thank you!”", "They play."], ko="샘은 고맙다고 말하고 함께 놀아."),
        ],
    ),
    dict(
        key="little_cat", title="Mia's Little Cat", ko="미아의 작은 고양이", cover="👧 🐱",
        pages=[
            dict(scene="👧 🐱", lines=["Mia has a cat."], ko="미아에게 고양이가 있어."),
            dict(scene="🐱 ✨", lines=["The cat is small."], ko="고양이는 작아."),
            dict(scene="🐱 🥛", lines=["It likes milk."], ko="고양이는 우유를 좋아해."),
            dict(scene="🐱 🛏️", lines=["It sits on Mia's bed."], ko="고양이가 미아의 침대에 앉아."),
            dict(scene="👧 🤚 🐱", lines=["Mia pats the cat."], ko="미아가 고양이를 쓰다듬어."),
            dict(scene="👧 ❤️ 🐱", lines=["They are happy."], ko="둘은 행복해."),
        ],
    ),
]

MENU = [
    dict(key="alphabet", title="ABC 놀이터", sub="대문자와 소문자", icon="A a"),
    dict(key="phonics", title="글자 소리", sub="첫소리와 그림 연결", icon="A → 🍎"),
    dict(key="words", title="그림 단어", sub="보고 쉬운 낱말 고르기", icon="🐱 cat"),
    dict(key="write", title="단어 쓰기", sub="짧은 단어 따라 쓰기", icon="✍ cat"),
    dict(key="sentences", title="문장 읽기", sub="한 줄씩 천천히", icon="I see…"),
    dict(key="stories", title="영어 동화", sub="아주 짧은 문장 이야기", icon="📖"),
]


def data():
    return {
        "alphabet": [dict(letter=a, lower=b, word=w, ko=k, emoji=e, sound=s)
                     for a, b, w, k, e, s in ALPHABET],
        "words": WORDS,
        "sentences": SENTENCES,
        "stories": STORIES,
        "menu": MENU,
    }


def utterances():
    """2차 음성 제작에서 사용할 영어 발화 후보."""
    out = []
    for a, b, word, _ko, _emoji, _sound in ALPHABET:
        out.extend([a, word])
    out.extend(item["word"] for item in WORDS)
    out.extend(item["text"] for item in SENTENCES)
    for story in STORIES:
        for page in story["pages"]:
            out.extend(page["lines"])
    return list(dict.fromkeys(out))


assert len(ALPHABET) == 26
assert len(WORDS) == 16
assert len(SENTENCES) == 10
assert all(len(story["pages"]) == 6 for story in STORIES)
