"""음악 놀이 콘텐츠 — 만 6~7세용 2단계 20과정·160활동.

National Core Arts Standards K–2의 Creating, Performing, Responding, Connecting을
자유 탐색, 짧은 모방, 선택, 창작과 발표의 흐름으로 연결한다. 표준 달성 평가가 아니라
실제 노래·악기·신체 활동을 돕는 짧은 디지털 음악 경험이다.
"""

NOTE_NAMES = ["도", "레", "미", "파", "솔", "라", "시", "높은 도"]
NOTE_FREQS = [262, 294, 330, 349, 392, 440, 494, 523]


def r8(items):
    assert len(items) == 8
    return items


SECTORS = [
    dict(key="beat", level=1, engine="tapbeat", title="박자에 맞춰요", img="s01",
         intro="북소리를 듣고 네 번 톡톡! 고른 박자를 느껴 보자!", rounds=r8([
             dict(bpm=b, q=q, fact=f if i == 0 else None)
             for i, (b, q, f) in enumerate([
                 (72, "천천히 네 번 두드려 보자!", "박자는 음악 속에서 고르게 흐르는 심장 뛰기와 같아!"),
                 (84, "북소리와 같은 때에 톡톡!", ""), (96, "하나 둘 셋 넷, 같이 두드려 봐!", ""),
                 (108, "조금 빠른 박자를 따라가 보자!", ""), (78, "느긋한 박자를 느껴 봐!", ""),
                 (90, "고른 간격으로 네 번 톡톡!", ""), (102, "귀와 손을 함께 움직여 봐!", ""),
                 (114, "신나는 박자에 맞춰 보자!", ""),
             ])
         ])),
    dict(key="sound_rest", level=1, engine="stopgo", title="소리와 쉼", img="s02",
         intro="맑은 소리에는 톡! 쉼에서는 손을 가만히 두자!", rounds=r8([
             dict(seq=s, q=q, fact="음악에는 소리뿐 아니라 잠깐 쉬는 순간도 있어!" if i == 0 else None)
             for i, (s, q) in enumerate([
                 ([1,1,0,1,0,1,1,0], "소리와 쉼을 잘 들어 보자!"),
                 ([1,0,1,0,1,1,0,1], "쉼에서는 얼음처럼 멈춰요!"),
                 ([0,1,1,0,1,0,1,1], "듣고 나서 톡 눌러 봐!"),
                 ([1,1,1,0,0,1,0,1], "맑은 소리에만 움직여 보자!"),
                 ([1,0,0,1,1,0,1,1], "귀를 쫑긋, 쉼을 기다려 봐!"),
                 ([0,1,0,1,1,1,0,1], "기다리고 듣고 움직여 봐!"),
                 ([1,0,1,1,0,1,0,1], "끝까지 소리와 쉼을 찾아 봐!"),
                 ([1,1,0,1,1,0,0,1], "마지막 소리까지 집중해 보자!"),
             ])
         ])),
    dict(key="rhythm_echo", level=1, engine="echo", title="리듬 메아리", img="s03",
         intro="짧은 쿵과 쉼을 듣고 같은 리듬을 찾아보자!", rounds=r8([
             dict(p=p, opts=opts, q=q, fact="리듬은 소리와 쉼이 모여 만든 무늬야!" if i == 0 else None)
             for i, (p, opts, q) in enumerate([
                 ([1,1,0,1], [[1,1,0,1],[1,0,1,1],[1,1,1,0]], "같은 리듬 무늬를 찾아 봐!"),
                 ([1,0,1,0], [[1,1,0,0],[1,0,1,0],[0,1,0,1]], "쿵 쉼 쿵 쉼, 어느 것일까?"),
                 ([1,1,1,0], [[1,0,1,1],[1,1,1,0],[0,1,1,1]], "세 번 쿵, 한 번 쉼을 찾아 봐!"),
                 ([0,1,1,0], [[0,1,1,0],[1,0,0,1],[1,1,0,0]], "처음과 끝이 쉬는 리듬은?"),
                 ([1,0,0,1], [[1,0,1,0],[0,1,1,0],[1,0,0,1]], "가운데가 조용한 리듬은?"),
                 ([1,1,0,0], [[0,0,1,1],[1,1,0,0],[1,0,1,0]], "앞에서 두 번 쿵 들렸어!"),
                 ([0,1,0,1], [[1,0,1,0],[0,1,0,1],[0,0,1,1]], "쉼 다음 쿵이 두 번이야!"),
                 ([1,0,1,1], [[1,1,0,1],[1,0,1,1],[0,1,1,1]], "마지막 두 쿵이 붙어 있어!"),
             ])
         ])),
    dict(key="rainbow_piano", level=1, engine="piano_free", title="무지개 피아노", img="s04",
         intro="무지개 건반 여덟 개를 마음껏 눌러 소리를 만나 보자!", rounds=r8([
             dict(min_taps=n, q=q, fact="건반마다 서로 다른 높이의 소리가 나!" if i == 0 else None)
             for i, (n, q) in enumerate([
                 (4, "좋아하는 건반을 네 번 눌러 봐!"), (5, "낮은 쪽과 높은 쪽을 모두 눌러 봐!"),
                 (6, "도 레 미 소리를 자유롭게 만나 봐!"), (5, "같은 건반도 여러 번 눌러 봐!"),
                 (6, "서로 다른 색 건반을 골라 봐!"), (7, "천천히 나만의 소리를 연주해 봐!"),
                 (8, "여덟 건반을 마음껏 탐색해 봐!"), (6, "마음에 드는 소리를 찾아 연주해 봐!"),
             ])
         ])),
    dict(key="piano_direction", level=1, engine="piano_path", title="음이 올라가요", img="s05",
         intro="건반 불빛을 보고 올라가는 음과 내려가는 음을 따라 눌러 보자!", rounds=r8([
             dict(notes=n, q=q, fact="오른쪽 건반으로 갈수록 소리가 높아져!" if i == 0 else None)
             for i, (n, q) in enumerate([
                 ([0,1,2], "도 레 미, 위로 올라가요!"), ([4,3,2], "솔 파 미, 아래로 내려가요!"),
                 ([2,3,4], "미 파 솔을 따라 눌러 봐!"), ([7,6,5], "높은 도 시 라를 따라가요!"),
                 ([1,2,3,4], "레부터 솔까지 올라가요!"), ([5,4,3,2], "라부터 미까지 내려가요!"),
                 ([0,2,4], "도 미 솔로 뛰어 올라가요!"), ([7,5,3], "높은 도 라 파로 내려가요!"),
             ])
         ])),
    dict(key="three_note", level=1, engine="melody_echo", title="세 음 멜로디", img="s06",
         intro="세 음을 잘 듣고 건반으로 똑같이 연주해 보자!", rounds=r8([
             dict(notes=n, q="세 음을 듣고 그대로 눌러 봐!", fact="짧은 음들이 이어지면 멜로디가 돼!" if i == 0 else None)
             for i, n in enumerate([[0,2,4],[0,1,2],[4,2,0],[2,3,4],[4,5,4],[1,3,1],[0,4,2],[5,3,0]])
         ])),
    dict(key="guitar_strings", level=1, engine="strings", title="기타줄 튕기기", img="s07",
         intro="굵은 줄과 가는 줄을 튕겨 높고 낮은 소리를 만나 보자!", rounds=r8([
             dict(strings=s, q=q, fact="굵은 줄은 낮게, 가는 줄은 높게 들려!" if i == 0 else None)
             for i, (s, q) in enumerate([
                 ([0,4], "가장 굵은 줄과 가는 줄을 튕겨 봐!"), ([0,1,2], "낮은 줄부터 차례로 튕겨 봐!"),
                 ([4,3,2], "높은 줄부터 내려와 봐!"), ([1,3], "두 줄의 소리를 이어 봐!"),
                 ([0,2,4], "낮고 가운데 높게, 세 줄을 연주해 봐!"), ([4,2,0], "높고 가운데 낮게, 따라 해 봐!"),
                 ([1,2,3,4], "가운데 줄부터 위로 올라가요!"), ([4,3,2,1,0], "모든 줄을 높은 쪽부터 튕겨 봐!"),
             ])
         ])),
    dict(key="instrument_friends", level=1, engine="timbre", title="악기 친구 찾기", img="s08",
         intro="악기 소리를 듣고 어울리는 악기 친구를 찾아보자!", rounds=r8([
             dict(instrument=a, opts=o, q=q, fact=f)
             for a, o, q, f in [
                 ("piano", ["piano","guitar","drum"], "어떤 악기 소리일까?", "피아노는 건반을 눌러 소리를 내!"),
                 ("guitar", ["guitar","bell","drum"], "줄을 튕기는 악기는 무엇일까?", "기타는 줄을 튕겨 소리를 내!"),
                 ("drum", ["drum","piano","bell"], "둥둥 울리는 악기를 찾아 봐!", "북은 손이나 채로 두드려 소리를 내!"),
                 ("bell", ["bell","guitar","drum"], "맑게 울리는 악기를 찾아 봐!", "종은 흔들거나 쳐서 맑은 소리를 내!"),
                 ("flute", ["flute","drum","piano"], "바람처럼 이어지는 소리는?", "플루트는 입김을 불어 소리를 내!"),
                 ("piano", ["bell","piano","flute"], "건반 악기 소리를 다시 찾아 봐!", None),
                 ("guitar", ["drum","flute","guitar"], "통통 튕기는 줄 소리는?", None),
                 ("bell", ["piano","bell","guitar"], "반짝 울리는 소리를 찾아 봐!", None),
             ]
         ])),
    dict(key="tempo_dynamics", level=1, engine="expression", title="빠르기와 세기", img="s09",
         intro="소리가 빠른지 느린지, 큰지 작은지 몸으로 느껴 보자!", rounds=r8([
             dict(kind=k, ans=a, bpm=b, volume=v, q=q, fact=f)
             for k, a, b, v, q, f in [
                 ("tempo","slow",70,.11,"거북이처럼 느릴까, 토끼처럼 빠를까?","빠르기는 음악이 움직이는 속도야!"),
                 ("tempo","fast",145,.11,"이번 음악은 빠를까, 느릴까?",None),
                 ("dynamics","soft",96,.035,"살금살금 작은 소리일까?","셈여림은 소리의 크고 작은 느낌이야!"),
                 ("dynamics","loud",96,.20,"힘차고 큰 소리일까?",None),
                 ("tempo","fast",132,.10,"발을 빨리 움직이면 어울릴까?",None),
                 ("tempo","slow",76,.10,"천천히 흔들면 어울릴까?",None),
                 ("dynamics","loud",104,.18,"큰 동작과 어울리는 소리일까?",None),
                 ("dynamics","soft",104,.04,"작은 동작과 어울리는 소리일까?",None),
             ]
         ])),
    dict(key="first_melody", level=1, engine="melody_compose", title="나의 첫 멜로디", img="s10",
         intro="좋아하는 음을 골라 짧은 멜로디를 만들고 들어 보자!", rounds=r8([
             dict(allowed=a, min=m, max=x, q=q, fact="고른 음의 순서가 달라지면 새로운 멜로디가 돼!" if i == 0 else None)
             for i, (a, m, x, q) in enumerate([
                 ([0,2,4],3,5,"도 미 솔로 첫 멜로디를 만들어 봐!"), ([0,1,2],3,5,"도 레 미를 골라 연주해 봐!"),
                 ([2,3,4],3,5,"미 파 솔로 새 가락을 만들어 봐!"), ([4,5,6],3,5,"솔 라 시를 마음대로 골라 봐!"),
                 ([0,3,4],3,5,"세 가지 음을 이어 보자!"), ([1,2,5],3,5,"좋아하는 순서로 음을 골라 봐!"),
                 ([0,4,7],3,5,"낮은 도와 솔, 높은 도를 만나 봐!"), ([0,2,4,7],4,5,"마지막 첫 멜로디를 완성해 봐!"),
             ])
         ])),

    dict(key="eight_note_piano", level=2, engine="piano_order", title="여덟 음 피아노", img="s04",
         intro="도에서 높은 도까지 듣고, 음성으로 부르는 건반을 찾아 눌러 보자!", rounds=r8([
             dict(target=i, q=f"{NOTE_NAMES[i]} 건반을 찾아 눌러 봐!", fact="도부터 높은 도까지 여덟 음이 차례로 이어져!" if i == 0 else None)
             for i in [0,7,3,4,1,6,2,5]
         ])),
    dict(key="melody_echo", level=2, engine="melody_echo", title="멜로디 메아리", img="s06",
         intro="세 음에서 다섯 음까지 듣고 건반으로 메아리처럼 따라 해 보자!", rounds=r8([
             dict(notes=n, q="멜로디를 듣고 같은 순서로 눌러 봐!", fact="귀로 기억한 음을 다시 연주하면 멜로디 메아리가 돼!" if i == 0 else None)
             for i, n in enumerate([[0,2,4],[4,2,0],[0,1,2,4],[4,3,2,0],[0,2,4,5],[5,4,2,0],[0,1,3,4,2],[4,5,7,5,4]])
         ])),
    dict(key="melody_path", level=2, engine="contour_path", title="가락 길 찾기", img="s07",
         intro="가락이 올라가고 내려가고 돌아오는 길을 귀로 찾아보자!", rounds=r8([
             dict(notes=n, ans=a, q=q, fact="가락의 높이가 움직이는 모양을 가락의 흐름이라고 해!" if i == 0 else None)
             for i, (n, a, q) in enumerate([
                 ([0,2,4],"up","가락이 위로 올라갈까?"), ([5,3,1],"down","가락이 아래로 내려갈까?"),
                 ([2,4,2],"return","올라갔다 돌아올까?"), ([3,3,3],"same","같은 자리에 머물까?"),
                 ([0,1,3,5],"up","계단처럼 올라가는 길은?"), ([7,5,3,1],"down","높은 곳에서 내려오는 길은?"),
                 ([1,4,6,4],"return","올라간 뒤 되돌아올까?"), ([4,2,4,2],"return","오르내리는 가락 길을 찾아 봐!"),
             ])
         ])),
    dict(key="question_answer", level=2, engine="answer_phrase", title="묻고 대답해요", img="s05",
         intro="질문 가락을 듣고 세 음으로 나만의 대답 가락을 만들어 보자!", rounds=r8([
             dict(question=n, allowed=a, length=3, q="질문 가락 뒤에 세 음으로 대답해 봐!", fact="음악도 질문하고 대답하듯 가락을 이어 갈 수 있어!" if i == 0 else None)
             for i, (n, a) in enumerate([
                 ([0,2,4],[0,2,4]), ([4,3,2],[0,2,4]), ([0,1,3],[1,3,5]), ([5,4,2],[0,2,5]),
                 ([0,4,5],[0,4,5]), ([2,5,4],[0,2,4]), ([1,3,6],[1,3,6]), ([4,7,5],[0,4,7]),
             ])
         ])),
    dict(key="instrument_detective", level=2, engine="instrument_detective", title="악기 탐정", img="s08",
         intro="소리와 연주 모습을 연결해 어떤 악기인지 추리해 보자!", rounds=r8([
             dict(instrument=a, mode=m, opts=o, q=q, fact=f)
             for a, m, o, q, f in [
                 ("piano","family",["keyboard","strings","percussion"],"피아노는 어느 악기 가족일까?","피아노는 건반을 눌러 연주하는 건반 악기야!"),
                 ("guitar","family",["strings","keyboard","wind"],"기타는 어느 악기 가족일까?","기타는 줄을 튕기는 현악기야!"),
                 ("drum","family",["percussion","strings","wind"],"북은 어느 악기 가족일까?","북은 두드려 소리 내는 타악기야!"),
                 ("flute","family",["wind","percussion","keyboard"],"플루트는 어느 악기 가족일까?","플루트는 입김으로 소리 내는 관악기야!"),
                 ("bell","method",["strike","blow","press"],"종은 어떻게 소리를 낼까?","종은 흔들거나 쳐서 소리를 내!"),
                 ("piano","method",["press","pluck","blow"],"피아노는 어떻게 연주할까?",None),
                 ("guitar","method",["pluck","strike","press"],"기타는 어떻게 연주할까?",None),
                 ("flute","method",["blow","pluck","strike"],"플루트는 어떻게 연주할까?",None),
             ]
         ])),
    dict(key="little_ensemble", level=2, engine="ensemble", title="작은 합주단", img="s09",
         intro="멜로디와 리듬과 낮은 소리에 어울리는 악기를 골라 합주단을 꾸며 보자!", rounds=r8([
             dict(role=role, ans=ans, opts=opts, q=q, fact=f)
             for role, ans, opts, q, f in [
                 ("melody","piano",["piano","drum","bass"],"멜로디를 연주할 친구는?","합주에서는 악기마다 서로 다른 역할을 맡을 수 있어!"),
                 ("rhythm","drum",["drum","flute","bass"],"박자를 지켜 줄 친구는?",None),
                 ("bass","bass",["bass","bell","flute"],"낮은 소리를 맡을 친구는?",None),
                 ("melody","flute",["flute","drum","bass"],"높은 멜로디와 어울리는 친구는?",None),
                 ("rhythm","drum",["piano","drum","flute"],"쿵짝 리듬을 맡길 악기는?",None),
                 ("bass","bass",["bell","bass","piano"],"합주의 아래를 받쳐 줄 소리는?",None),
                 ("melody","bell",["bell","drum","bass"],"맑은 멜로디를 맡길 친구는?",None),
                 ("rhythm","drum",["bass","flute","drum"],"마지막 합주의 박자 친구는?",None),
             ]
         ])),
    dict(key="meter", level=2, engine="meter", title="둘 셋 넷 박자", img="s01",
         intro="첫 박이 힘센 박자 묶음을 듣고 둘, 셋, 넷을 찾아보자!", rounds=r8([
             dict(beats=b, q=q, fact="힘센 첫 박이 되돌아오는 수로 박자 묶음을 느낄 수 있어!" if i == 0 else None)
             for i, (b, q) in enumerate([(2,"쿵 짝, 몇 박 묶음일까?"),(3,"쿵 짝 짝, 몇 박일까?"),(4,"쿵 짝 짝 짝, 몇 박일까?"),
                                          (2,"힘센 박이 두 걸음마다 돌아와!"),(4,"힘센 박이 네 걸음마다 돌아와!"),(3,"세 걸음 왈츠 박자를 찾아 봐!"),
                                          (2,"두 박 묶음을 다시 들어 봐!"),(4,"넷 박 묶음에 마지막 도전!" )])
         ])),
    dict(key="ostinato", level=2, engine="ostinato", title="반복 반주", img="s03",
         intro="되풀이되는 낮은 반주 위에 건반으로 자유롭게 멜로디를 얹어 보자!", rounds=r8([
             dict(base=b, allowed=a, min_taps=n, q="반복되는 낮은 소리 위에 멜로디를 연주해 봐!", fact="되풀이되는 반주 위에 다른 멜로디를 얹으면 함께 어울려!" if i == 0 else None)
             for i, (b, a, n) in enumerate([([0,4],[0,2,4],4),([0,3],[0,3,5],4),([0,4,0,4],[0,2,4,7],5),
                                            ([2,5],[1,3,5],4),([0,5],[0,4,5],5),([1,4,1,4],[1,3,6],5),
                                            ([0,3,4],[0,2,4],5),([0,4,7,4],[0,2,4,7],6)])
         ])),
    dict(key="expression_lab", level=2, engine="expression_lab", title="음악 표정 바꾸기", img="s02",
         intro="같은 멜로디의 빠르기와 크기를 바꾸며 다른 표정을 만들어 보자!", rounds=r8([
             dict(notes=n, target=t, q=q, fact="같은 멜로디도 빠르기와 셈여림을 바꾸면 표정이 달라져!" if i == 0 else None)
             for i, (n, t, q) in enumerate([
                 ([0,2,4],"fast","빠르게 바꾸어 연주해 봐!"), ([4,2,0],"slow","느리게 바꾸어 들어 봐!"),
                 ([0,1,2],"loud","힘차고 크게 표현해 봐!"), ([4,3,2],"soft","살며시 작게 표현해 봐!"),
                 ([0,4,7],"fast","신나는 빠르기로 바꾸어 봐!"), ([7,4,0],"slow","느긋한 빠르기로 바꾸어 봐!"),
                 ([2,3,5],"soft","조용한 표정으로 들려줘!"), ([0,2,4,7],"loud","마지막은 힘찬 표정으로 연주해 봐!"),
             ])
         ])),
    dict(key="concert", level=2, engine="concert", title="꼬마 음악회", img="s10",
         intro="멜로디를 만들고 들어 본 뒤 한 번 고쳐서 음악회에 올려 보자!", rounds=r8([
             dict(allowed=a, min=m, max=x, q="멜로디를 만들고 듣고 고쳐서 완성해 봐!", fact="음악가는 만든 음악을 듣고 고치며 더 마음에 드는 작품으로 다듬어!" if i == 0 else None)
             for i, (a, m, x) in enumerate([([0,2,4],4,6),([0,1,2,4],4,6),([2,3,4,5],4,6),([0,4,5,7],4,6),
                                            ([0,2,5],4,6),([1,3,6],4,6),([0,3,4,7],5,6),([0,2,4,5,7],5,6)])
         ])),
]

PRAISE = ["딩동댕! 음악 귀가 반짝였어!", "와, 멋진 연주였어!", "귀와 손이 딱 맞았어!",
          "정말 잘했어!", "새로운 음악을 만들었구나!", "훌륭한 꼬마 음악가야!"]
RETRY = ["괜찮아, 다시 한번 들어 보자!", "천천히 듣고 다시 해 볼까?", "아깝다! 한 번 더 도전!"]
PHRASE = {
    "welcome": "음악 놀이에 온 걸 환영해! 먼저 하고 싶은 단계를 골라 보자!",
    "done": "한 가지 음악 놀이를 다 했어! 멋진 음악가야!",
    "allDone": "이 단계의 열 가지 음악 놀이를 모두 마쳤어! 최고야!",
    "listen": "먼저 소리를 들어 보자!",
    "again": "다시 듣기",
    "play": "연주 듣기",
    "tap": "여기를 톡!",
    "finish": "이 음악으로 완성!",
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
    for text in PRAISE + RETRY + list(PHRASE.values()):
        add(text)
    return out


def data():
    return dict(levels=[1, 2], sectors=SECTORS, noteNames=NOTE_NAMES, noteFreqs=NOTE_FREQS,
                praise=PRAISE, retry=RETRY, phrase=PHRASE)


if __name__ == "__main__":
    u = utterances()
    print(f"음악 20과정·160활동, 발화 {len(u)}개, {sum(len(t) for t in u):,}자")
