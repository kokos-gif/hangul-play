"""음악 놀이 콘텐츠 — 만 6~7세용 듣기·움직임·창작 활동 10영역.

National Core Arts Standards 유치원 음악의 대비 탐색, 모방, 선택, 창작 개념과
유아 음악훈련 연구의 리듬·음높이·음운 인식 활동을 앱에 맞게 구성한다.
표준 '달성' 평가가 아니라 짧은 개념 연습이며, 실제 노래·악기·신체 활동과 함께 쓰는 것을 권장한다.
"""

SECTORS = [
    dict(key="beat", engine="tapbeat", title="쿵짝 박자", img="s01",
         intro="일정하게 흐르는 박자를 느껴 보자! 소리에 맞춰 네 번 톡톡 두드려 봐!",
         rounds=[
             dict(bpm=72, q="천천히 흐르는 박자에 맞춰 두드려 보자!", fact="박자는 음악 속에서 일정하게 흐르는 심장 뛰기와 같아!"),
             dict(bpm=84, q="북소리를 잘 듣고 같은 때에 두드려 봐!"),
             dict(bpm=96, q="하나, 둘, 셋, 넷! 박자를 놓치지 마!"),
             dict(bpm=108, q="조금 빨라졌어! 발이나 손으로 박자를 느껴 봐!"),
             dict(bpm=78, q="느긋한 박자를 네 번 따라가 보자!"),
             dict(bpm=90, q="고른 간격으로 톡톡 두드려 봐!", fact="박자 사이의 간격을 고르게 맞추면 함께 연주하기 쉬워!"),
             dict(bpm=102, q="귀로 듣고 몸으로 박자를 따라가 보자!"),
             dict(bpm=114, q="신나는 박자야! 네 번 정확하게 두드려 봐!"),
         ]),

    dict(key="stopgo", engine="stopgo", title="소리 나면 톡", img="s02",
         intro="맑은 소리가 나면 톡! 낮은 멈춤 소리에는 손을 가만히 두자!",
         rounds=[
             dict(seq=[1,1,0,1,0,1,1,0], q="소리를 잘 듣고, 맑은 소리에만 톡 눌러 봐!", fact="소리를 기다렸다가 움직이면 귀와 몸이 함께 집중하게 돼!"),
             dict(seq=[1,0,1,0,1,1,0,1], q="멈춤 소리에서는 얼음처럼 가만히!"),
             dict(seq=[0,1,1,0,1,0,1,1], q="서두르지 말고 소리를 들은 다음 움직여 봐!"),
             dict(seq=[1,1,1,0,0,1,0,1], q="맑은 소리와 멈춤 소리를 구별해 보자!"),
             dict(seq=[1,0,0,1,1,0,1,1], q="귀를 쫑긋! 맑은 소리일 때만 톡!"),
             dict(seq=[0,1,0,1,1,1,0,1], q="기다리고, 듣고, 움직여 보자!", fact="음악에는 소리뿐 아니라 잠깐 쉬는 순간도 있어!"),
             dict(seq=[1,0,1,1,0,1,0,1], q="이번에도 멈춤 소리를 잘 기다려 봐!"),
             dict(seq=[1,1,0,1,1,0,0,1], q="마지막 소리까지 집중해서 도전!"),
         ]),

    dict(key="echo", engine="echo", title="리듬 메아리", img="s03",
         intro="짧은 리듬을 듣고 똑같은 그림 리듬을 찾아보자!",
         rounds=[
             dict(p=[1,1,0,1], opts=[[1,1,0,1],[1,0,1,1],[1,1,1,0]], q="쿵과 쉼을 잘 듣고 같은 리듬을 찾아 봐!", fact="리듬은 긴 소리, 짧은 소리, 쉼이 모여 만든 무늬야!"),
             dict(p=[1,0,1,0], opts=[[1,1,0,0],[1,0,1,0],[0,1,0,1]], q="소리와 쉼이 번갈아 나왔어. 어떤 리듬일까?"),
             dict(p=[1,1,1,0], opts=[[1,0,1,1],[1,1,1,0],[0,1,1,1]], q="세 번 쿵, 한 번 쉼! 귀로 확인해 봐!"),
             dict(p=[0,1,1,0], opts=[[0,1,1,0],[1,0,0,1],[1,1,0,0]], q="처음과 끝이 쉬는 리듬을 찾아 봐!"),
             dict(p=[1,0,0,1], opts=[[1,0,1,0],[0,1,1,0],[1,0,0,1]], q="가운데가 조용한 리듬은 어느 것일까?"),
             dict(p=[1,1,0,0], opts=[[0,0,1,1],[1,1,0,0],[1,0,1,0]], q="앞에서 두 번 쿵 소리가 났어!"),
             dict(p=[0,1,0,1], opts=[[1,0,1,0],[0,1,0,1],[0,0,1,1]], q="쉼 다음에 쿵! 두 번 반복됐어!"),
             dict(p=[1,0,1,1], opts=[[1,1,0,1],[1,0,1,1],[0,1,1,1]], q="마지막 두 소리가 붙어 있는 리듬을 찾아 봐!"),
         ]),

    dict(key="tempo", engine="tempo", title="빠르게 느리게", img="s04",
         intro="음악이 움직이는 빠르기를 빠르기말이라고 해! 빠른지 느린지 들어 보자!",
         rounds=[
             dict(bpm=68, ans="slow", q="이 박자는 빠를까, 느릴까?", fact="느린 음악에는 천천히 걷는 움직임이 잘 어울려!"),
             dict(bpm=138, ans="fast", q="이번 박자의 빠르기를 골라 봐!", fact="빠른 음악에는 가볍고 재빠른 움직임이 잘 어울려!"),
             dict(bpm=76, ans="slow", q="북소리 사이가 넓은지 들어 봐!"),
             dict(bpm=150, ans="fast", q="북소리 사이가 짧은지 들어 봐!"),
             dict(bpm=82, ans="slow", q="거북이처럼 느긋한 빠르기일까?"),
             dict(bpm=132, ans="fast", q="토끼처럼 재빠른 빠르기일까?"),
             dict(bpm=72, ans="slow", q="몸을 살랑 움직이며 빠르기를 느껴 봐!"),
             dict(bpm=144, ans="fast", q="마지막 빠르기 문제야. 잘 들어 봐!"),
         ]),

    dict(key="dynamics", engine="dynamics", title="크게 작게", img="s05",
         intro="같은 소리도 크게 또는 작게 낼 수 있어! 소리의 세기를 들어 보자!",
         rounds=[
             dict(level="soft", q="이 소리는 크게 들릴까, 작게 들릴까?", fact="작은 소리도 귀를 기울이면 또렷하게 들을 수 있어!"),
             dict(level="loud", q="북소리의 세기를 골라 봐!", fact="큰 소리를 낼 때도 귀가 아프지 않게 조심해야 해!"),
             dict(level="soft", q="살금살금 걷는 것 같은 소리일까?"),
             dict(level="loud", q="힘찬 코끼리 발걸음 같은 소리일까?"),
             dict(level="loud", q="이번 소리는 크게, 작게 중 어느 쪽일까?"),
             dict(level="soft", q="조용히 속삭이는 것 같은 소리를 찾아 봐!"),
             dict(level="loud", q="힘차게 울리는 소리인지 들어 봐!"),
             dict(level="soft", q="마지막 소리의 세기를 골라 보자!"),
         ]),

    dict(key="pitch", engine="pitch", title="높게 낮게", img="s06",
         intro="새처럼 높은 소리와 곰처럼 낮은 소리를 구별해 보자!",
         rounds=[
             dict(freq=660, ans="high", q="이 소리는 높을까, 낮을까?", fact="높낮이는 소리의 크기와 달라. 작은 소리도 높을 수 있어!"),
             dict(freq=220, ans="low", q="곰처럼 낮은 소리인지 들어 봐!"),
             dict(freq=740, ans="high", q="새가 노래하는 것처럼 높은 소리일까?"),
             dict(freq=196, ans="low", q="큰 북처럼 낮게 울리는 소리일까?"),
             dict(freq=587, ans="high", q="소리의 높이를 골라 봐!"),
             dict(freq=247, ans="low", q="높은 소리와 낮은 소리를 귀로 비교해 봐!", fact="소리가 빠르게 떨리면 높게, 느리게 떨리면 낮게 들려!"),
             dict(freq=698, ans="high", q="이번 소리는 계단 위쪽일까?"),
             dict(freq=208, ans="low", q="마지막 소리는 계단 아래쪽일까?"),
         ]),

    dict(key="contour", engine="contour", title="가락 계단", img="s07",
         intro="소리가 위로 가는지, 아래로 가는지, 그대로인지 들어 보자!",
         rounds=[
             dict(notes=[262,330,392], ans="up", q="세 소리가 어느 방향으로 움직였을까?", fact="소리의 높이가 이어서 움직이는 모양을 가락의 흐름이라고 해!"),
             dict(notes=[392,330,262], ans="down", q="가락이 계단을 올라갔을까, 내려갔을까?"),
             dict(notes=[330,330,330], ans="same", q="세 소리가 같은 자리에 머물렀을까?"),
             dict(notes=[294,370,440], ans="up", q="점점 높아지는 가락을 찾아 봐!"),
             dict(notes=[440,349,294], ans="down", q="점점 낮아지는 가락인지 들어 봐!"),
             dict(notes=[262,262,262], ans="same", q="높이가 바뀌지 않았는지 들어 봐!"),
             dict(notes=[330,392,494], ans="up", q="가락 계단이 위로 향할까?"),
             dict(notes=[494,392,330], ans="down", q="마지막 가락의 방향을 골라 봐!"),
         ]),

    dict(key="same", engine="same", title="같을까 다를까", img="s08",
         intro="두 짧은 가락을 차례로 듣고 같은지 다른지 찾아보자!",
         rounds=[
             dict(a=[262,330,392], b=[262,330,392], ans=True, q="첫 번째와 두 번째 가락이 같을까?", fact="가락을 기억하고 비교하면 음악의 반복을 찾을 수 있어!"),
             dict(a=[392,330,262], b=[392,262,330], ans=False, q="두 가락의 순서까지 잘 들어 봐!"),
             dict(a=[262,262,392], b=[262,262,392], ans=True, q="두 가락이 똑같이 반복됐을까?"),
             dict(a=[330,392,330], b=[330,330,392], ans=False, q="가운데 소리가 같은지 비교해 봐!"),
             dict(a=[294,370,440], b=[294,370,440], ans=True, q="첫 가락을 기억했다가 다시 들어 봐!"),
             dict(a=[440,370,294], b=[440,294,370], ans=False, q="마지막 두 소리의 자리가 바뀌었을까?"),
             dict(a=[262,392,262], b=[262,392,262], ans=True, q="산 모양 가락이 두 번 같았을까?"),
             dict(a=[392,262,392], b=[262,392,262], ans=False, q="마지막 두 가락을 잘 비교해 보자!"),
         ]),

    dict(key="syllable", engine="syllable", title="말 리듬 박수", img="s09",
         intro="낱말을 또박또박 말하며 한 글자에 한 번씩 박수를 쳐 보자!",
         rounds=[
             dict(word="나비", emoji="🦋", n=2, q="나-비! 몇 번 박수 치면 좋을까?", fact="낱말을 글자 덩어리로 나누어 박수 치면 말의 리듬이 들려!"),
             dict(word="토끼", emoji="🐰", n=2, q="토-끼! 말 리듬을 박수로 표현해 봐!"),
             dict(word="바나나", emoji="🍌", n=3, q="바-나-나! 몇 번 두드릴까?"),
             dict(word="피아노", emoji="🎹", n=3, q="피-아-노! 한 글자씩 박수 쳐 보자!"),
             dict(word="무지개", emoji="🌈", n=3, q="무-지-개! 말 속 박자는 몇 번일까?"),
             dict(word="코끼리", emoji="🐘", n=3, q="코-끼-리! 몇 번 박수 칠까?"),
             dict(word="해바라기", emoji="🌻", n=4, q="해-바-라-기! 천천히 나누어 보자!", fact="긴 낱말도 천천히 나누면 말의 리듬을 쉽게 찾을 수 있어!"),
             dict(word="아이스크림", emoji="🍦", n=5, q="아-이-스-크-림! 마지막 말 리듬에 도전!"),
         ]),

    dict(key="compose", engine="compose", title="꼬마 작곡가", img="s10",
         intro="네 칸에 소리와 쉼을 놓아 나만의 짧은 리듬을 만들자!",
         rounds=[
             dict(min=1, max=4, q="마음대로 소리를 놓고 나만의 첫 리듬을 만들어 봐!", fact="음악가는 소리와 쉼을 골라 새로운 음악을 만들 수 있어!"),
             dict(min=2, max=2, q="네 칸 가운데 두 칸에만 북소리를 놓아 봐!"),
             dict(min=1, max=3, q="적어도 한 칸은 쉬는 리듬을 만들어 봐!"),
             dict(min=3, max=3, q="북소리 세 번과 쉼 한 번으로 만들어 봐!"),
             dict(min=1, max=2, q="조용한 칸이 더 많은 리듬을 만들어 봐!"),
             dict(min=2, max=4, q="앞 리듬과 다른 새 리듬을 자유롭게 만들어 봐!"),
             dict(min=2, max=3, q="소리와 쉼이 어울리게 네 칸을 꾸며 봐!"),
             dict(min=1, max=4, q="마지막 작품이야! 가장 마음에 드는 리듬을 만들자!", fact="만든 리듬을 여러 번 연주하면 하나의 음악 작품이 돼!"),
         ]),
]

PRAISE = ["딩동댕! 음악 귀가 반짝였어!", "와, 박자를 잘 들었어!", "멋진 음악가야!",
          "정말 잘했어!", "귀와 몸이 딱 맞았어!", "훌륭한 연주였어!"]
RETRY = ["괜찮아, 다시 한번 잘 들어 보자!", "천천히 듣고 다시 해 볼까?", "아깝다! 한 번 더 도전!"]
PHRASE = {
    "welcome": "음악 놀이에 온 걸 환영해! 어떤 소리부터 만나 볼까?",
    "done": "한 가지 음악 놀이를 다 했어! 멋진 음악가야!",
    "allDone": "열 가지 음악 놀이를 모두 마쳤어! 꼬마 음악가 최고!",
    "listen": "먼저 소리를 들어 보자!",
    "again": "다시 듣기",
    "play": "연주 듣기",
    "tap": "여기를 톡!",
    "finish": "이 리듬으로 완성!",
}


def utterances():
    out = []
    def add(text):
        if text and text not in out:
            out.append(text)
    for sector in SECTORS:
        add(sector["intro"])
        for item in sector["rounds"]:
            add(item.get("q")); add(item.get("fact"))
            if item.get("word"): add(item["word"])
    for text in PRAISE + RETRY + list(PHRASE.values()): add(text)
    return out


def data():
    return dict(level=1, sectors=SECTORS, praise=PRAISE, retry=RETRY, phrase=PHRASE)


if __name__ == "__main__":
    u = utterances()
    print(f"음악 10섹터·80라운드, 발화 {len(u)}개, {sum(len(t) for t in u):,}자")
