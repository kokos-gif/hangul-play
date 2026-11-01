"""과학 v3.0 분야별 앱 공통 — 문항 도우미 · v2 과정 가져오기 · 발화 목록 · 앱 데이터.

분야 모듈(<key>/content.py)은 SECTORS 만 만들고 나머지는 여기 make_app() 이 채운다.
엔진 이름은 v2 엔진(science/engines.js) 또는 v3 공용 엔진(science3/common.js) 중 하나다.
"""
import importlib.util
import pathlib

HERE = pathlib.Path(__file__).parent
VERSION = "3.0"


def _load_v2():
    spec = importlib.util.spec_from_file_location("sci_v2_content", HERE.parent / "science" / "content.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


V2 = _load_v2()
V2_BY_KEY = {s["key"]: s for s in V2.SECTORS}


def from_v2(key, level, standard, home, emo):
    """v2 실험 과정을 그대로 옮긴다(엔진·문항·음성 문장 동일). 단계·성취기준·집에서 해 보기만 새로 붙인다."""
    s = dict(V2_BY_KEY[key])
    s.update(level=level, standard=standard, home=home, emo=emo)
    s.pop("img", None)
    return s


def course(key, level, engine, title, standard, intro, home, emo, rounds, seq=False):
    assert len(rounds) == 8, f"{key}: 판은 8개여야 합니다 ({len(rounds)})"
    return dict(key=key, level=level, engine=engine, title=title, standard=standard, intro=intro,
                home=home, emo=emo, rounds=rounds, seq=seq)


# ── 공용 엔진 문항 모양 (common.js 와 짝) ──
def BINS(q, bins, items, fact):
    """분류 : bins=[(그림, 이름)…], items=[(그림, 바구니 번호)…]"""
    return dict(q=q, bins=[list(b) for b in bins], items=[list(i) for i in items], fact=fact)


def SEQ(q, cards, fact):
    """순서 : cards 는 맞는 순서. 화면에는 섞여 나온다"""
    return dict(q=q, cards=list(cards), fact=fact)


def PICK(q, scene, opts, a, fact):
    """보고 고르기 : opts=[(그림, 이름)…], a=정답 번호"""
    return dict(q=q, scene=scene, opts=[list(o) for o in opts], a=a, fact=fact)


def PAIR(q, pairs, fact):
    """짝짓기 : pairs=[(왼쪽, 오른쪽)…] — 오른쪽 카드를 끌어 왼쪽 짝에 놓는다"""
    return dict(q=q, pairs=[list(p) for p in pairs], fact=fact)


def TEST2(q, ask, opts, fact, more=True):
    """두 설계·재료 시험 : opts=[(그림, 이름, 점수)…] 를 하나씩 시험해 막대로 보고, ask 에 맞는 쪽을 고른다.
    more=True 면 점수가 큰 쪽, False 면 작은 쪽이 정답"""
    return dict(q=q, ask=ask, opts=[list(o) for o in opts], fact=fact, more=more)


def CHANGE(q, before, action, after, back, fact):
    """데우기·식히기 변화 : 버튼을 눌러 바뀐 뒤 '되돌릴 수 있을까?' 에 답한다. back=True/False"""
    return dict(q=q, before=before, action=list(action), after=after, back=back, fact=fact)


def MEASURE(q, obj, n, unit, fact):
    """재기 : 단위 블록을 끌어 물체 옆에 이어 놓고 개수를 센다"""
    return dict(q=q, obj=obj, n=n, unit=unit, fact=fact)


def TALLY(q, cats, events, fact):
    """기록표 : 하나씩 나오는 관찰을 알맞은 칸에 표시하고, 가장 많은 칸을 고른다"""
    return dict(q=q, cats=[list(c) for c in cats], events=list(events), fact=fact)


def SPOT(q, grid, targets, fact):
    """찾기 : grid 의 그림 중 targets 에 든 것을 모두 누른다"""
    return dict(q=q, grid=list(grid), targets=list(targets), fact=fact)


def PUSH(q, mode, goal, fact):
    """밀기 : mode='strength' 면 세기 1~3 중 골라 공을 목표 칸(goal)까지, 'direction' 이면 화살표 방향(goal)을 고른다"""
    return dict(q=q, mode=mode, goal=goal, fact=fact)


def DARK(q, hidden, opts, a, fact):
    """빛이 있어야 보여요 : 어두운 상자에 손전등을 켜야 안의 물체가 보인다"""
    return dict(q=q, hidden=hidden, opts=[list(o) for o in opts], a=a, fact=fact)


PRAISE = ["관찰 성공! 꼬마 과학자야!", "와, 잘 찾았어!", "좋은 관찰이야!", "증거를 잘 모았어!", "멋지게 시험했어!"]
RETRY = ["괜찮아, 다시 잘 살펴보자!", "한 번 더 천천히 해 볼까?", "다시 해 보면 새 단서를 찾을 수 있어!"]


def make_app(key, title, emoji, sectors):
    """분야 모듈에서 부른다 : 발화 목록·앱 데이터 함수를 돌려준다"""
    assert sum(s["level"] == 1 for s in sectors) == 5 and sum(s["level"] == 2 for s in sectors) == 5
    phrase = dict(V2.PHRASE)
    phrase.update(
        welcome=f"{title} 놀이에 온 걸 환영해! 먼저 단계를 골라 보자!",
        done="한 가지 놀이를 모두 마쳤어! 멋진 꼬마 과학자야!",
        allDone="이 단계의 다섯 가지 놀이를 모두 마쳤어! 최고야!",
        redo="아까 놀이를 한 번 더 해 보자!",
        # 공용 엔진(common.js) 고정 문장
        backQ="다시 처음처럼 되돌릴 수 있을까?",
        backYes="되돌릴 수 있어",
        backNo="되돌릴 수 없어",
        countQ="몇 개만큼 길까? 세어 봐!",
        mostQ="어느 칸이 가장 많을까?",
        pushMore="조금 더 세게 밀어 볼까?",
        pushLess="조금 더 약하게 밀어 볼까?",
        darkQ="이제 보여! 무엇이 들어 있었을까?",
        predOk="예상이 맞았어!",
        predNo="예상과 달랐네! 결과로 새로 알게 됐어!",
    )

    def utterances():
        out = []

        def add(text):
            if text and text not in out:
                out.append(text)
        for s in sectors:
            add(s["intro"])
            for item in s["rounds"]:
                add(item.get("q")); add(item.get("fact")); add(item.get("ask"))
        for text in PRAISE + RETRY + V2.PRAISE + V2.RETRY + list(phrase.values()):
            add(text)
        return out

    def data():
        return dict(version=VERSION, key=key, title=title, levels=[1, 2], sectors=sectors, redo=True,
                    doneKey=f"sci3_{key}_", praise=PRAISE + V2.PRAISE, retry=RETRY, phrase=phrase,
                    colors={k: {"label": v[0], "hex": v[1]} for k, v in V2.COLORS.items()})
    return utterances, data
