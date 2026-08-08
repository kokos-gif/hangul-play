# 수 놀이(math.html) 삽화 장면 정의.
# 캐릭터 묘사는 동화 모듈의 상수를 그대로 가져와 그림체 연속성을 지킨다.
# 규칙(동화와 동일) : 장마다 카메라·시간대·조명·색조를 다르게 — 안 그러면 전부 비슷하게 나온다.
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "stories"))

from pigs3     import P1, P2, P3, PIGS, WOLF
from pinocchio import BOY
from mermaid   import GIRL
from tortoise  import HARE, TORT
from bremen    import BAND
from cinderella import RAGS

STYLE = ("children's storybook illustration, cute chibi style, soft rounded shapes, adorable and charming, "
         "masterpiece, best quality, highly detailed, no text, no watermark, no signature")

NEG = ("text, numbers, letters, digits, watermark, signature, logo, scary, dark, blood, weapon, knife, wound, "
       "ugly, deformed, extra fingers, extra limbs, bad anatomy, blurry, realistic photo, sexy, nsfw, adult")

# ── 주의 ──
# 그림 속에 '정확한 개수'가 필요한 물건은 절대 넣지 않는다(모델이 개수를 못 지킴).
# 세는 대상은 앱이 이모지로 그리고, 삽화는 분위기·상황만 담당한다.
# 같은 이유로 NEG 에 numbers/digits 를 넣어 그림 속 숫자 오염을 막는다.

SCENES = [
    # ── 공용 ──
    dict(n="menu",
         # 환한 한낮 · 광각 소풍 · 파스텔 무지개
         prompt=(f"wide cheerful group scene, {PIGS} and {BOY} and {GIRL} sitting on a picnic blanket "
                 f"on a sunny hill together with {HARE} and {TORT}, colorful toy blocks and wooden toys "
                 "scattered around, rainbow in the sky, bright pastel palette, sunny noon light, "
                 "joyful playful mood, " + STYLE)),
    dict(n="fin",
         # 축하 피날레 · 색종이 · 로우앵글
         prompt=(f"low angle celebration finale, {PIGS} and {BOY} and {GIRL} jumping with joy under "
                 "falling colorful confetti and balloons, sparkling stars around, golden festive light, "
                 "vivid rainbow palette, triumphant happy mood, " + STYLE)),

    # ── 1. 번쩍 세기 (직산) — 피노키오 · 밤하늘 별 ──
    dict(n="s01",
         prompt=(f"{BOY} sitting on a grassy hilltop at night pointing up excitedly at big sparkling "
                 "golden stars in a deep blue sky, a crescent moon, fireflies around, "
                 "navy blue and gold palette, soft moonlight, magical wonder mood, " + STYLE)),
    dict(n="s01b",
         prompt=(f"close-up of {BOY} peeking through a brass telescope on a wooden balcony at night, "
                 "one huge shooting star streaking across the sky, twinkling light reflected in his eyes, "
                 "midnight purple and silver palette, starlight glow, curious excited mood, " + STYLE)),

    # ── 2. 먹이 주기 (일대일 대응 세기) — 아기돼지 식탁 ──
    dict(n="s02",
         prompt=(f"high angle view of {PIGS} sitting at a round wooden table each holding up an empty bowl "
                 "with hungry sparkling eyes, spoons and forks ready, checkered tablecloth, "
                 "warm honey yellow palette, cozy kitchen lamplight, eager hungry mood, " + STYLE)),
    dict(n="s02b",
         prompt=(f"{WOLF} sitting politely at a tiny picnic table holding a huge empty bowl with pleading "
                 "puppy eyes, a napkin tied around his neck, forest clearing at sunset, "
                 "orange and brown palette, warm evening glow, silly funny mood, " + STYLE)),

    # ── 3. 숫자 짝꿍 (양↔숫자) — 인어공주 진주 ──
    dict(n="s03",
         prompt=(f"{GIRL} swimming underwater holding a big open treasure chest glowing with round white pearls, "
                 "curious little fish gathering around, coral reef garden, bubbles rising, "
                 "aqua turquoise and pearl white palette, shimmering underwater light, sparkling delight mood, " + STYLE)),
    dict(n="s03b",
         prompt=("close-up of a sandy beach with big beautiful seashells and starfish arranged on the shore, "
                 f"{GIRL} resting on a rock beside them smiling, gentle waves, "
                 "peach and soft blue pastel palette, hazy morning seaside light, calm gentle mood, " + STYLE)),

    # ── 4. 누가 더 많아? (비교) — 토끼와 거북이 ──
    dict(n="s04",
         prompt=(f"split scene, {HARE} proudly standing beside a big pile of orange carrots on the left and "
                 f"{TORT} smiling beside a pile of green lettuce on the right, a wooden fence between them, "
                 "sunny vegetable garden, fresh green and orange palette, bright daylight, "
                 "friendly rivalry mood, " + STYLE)),
    dict(n="s04b",
         prompt=(f"{HARE} and {TORT} leaning over a seesaw scale made of a log, comparing baskets of apples, "
                 "autumn meadow with falling leaves, "
                 "amber and russet palette, golden afternoon light, curious thinking mood, " + STYLE)),

    # ── 5. 사라진 숫자 (수 배열) — 브레멘 음악대 계단 ──
    dict(n="s05",
         prompt=(f"side view of {BAND} marching up a long curved stone staircase on a green hill, "
                 "one stone step conspicuously missing leaving a gap, instruments on their backs, "
                 "spring green and sky blue palette, crisp clear daylight, adventurous marching mood, " + STYLE)),
    dict(n="s05b",
         prompt=(f"night scene, {BAND} standing on each other's backs in a tall tower silhouette in front of "
                 "a cozy lit cottage window, big yellow moon behind, "
                 "deep blue and warm yellow palette, moonlit night, teamwork determined mood, " + STYLE)),

    # ── 6. 접시 나누기 (가르기·모으기) — 신데렐라와 쥐 ──
    dict(n="s06",
         prompt=(f"{RAGS} kneeling on a cozy attic floor holding a big wedge of yellow cheese, "
                 "two cute chibi grey mice with big round ears sitting eagerly in front of two small empty plates, "
                 "candlelight, warm amber and grey palette, soft candle glow, sweet sharing mood, " + STYLE)),
    dict(n="s06b",
         prompt=("close-up of two cute chibi grey mice happily nibbling cheese pieces on two little plates, "
                 "crumbs flying, tiny table with a flower in a thimble vase, "
                 "buttery yellow and soft pink palette, warm cozy light, munching happy mood, " + STYLE)),

    # ── 7. 이야기 덧셈 — 장면 삽화 ──
    dict(n="s07",
         prompt=(f"wide meadow scene, {P1} and {P2} playing with a ball while {P3} runs toward them "
                 "waving happily from a path, wildflowers and butterflies, "
                 "fresh green and pink palette, bright morning light, welcoming joyful mood, " + STYLE)),
    dict(n="s07b",
         prompt=("underwater scene, a school of cute round orange fish swimming toward another group of fish "
                 f"near a coral arch, {GIRL} watching and clapping in the background, bubbles, "
                 "coral orange and deep aqua palette, dappled underwater light, lively gathering mood, " + STYLE)),
    dict(n="s07c",
         prompt=("a sunny farmyard, fluffy yellow chicks running across the grass toward a group of other chicks "
                 "by a wooden feeder, a mother hen watching proudly, "
                 "sunflower yellow and grass green palette, warm afternoon sun, bustling cheerful mood, " + STYLE)),

    # ── 8. 이야기 뺄셈 — 장면 삽화 ──
    dict(n="s08",
         prompt=("a sly but adorable chibi orange fox tiptoeing away on tiptoes hugging a big cookie jar, "
                 "looking back with a mischievous grin, cookie crumbs trailing behind, forest path at dusk, "
                 "russet orange and violet dusk palette, long playful shadows, sneaky comic mood, " + STYLE)),
    dict(n="s08b",
         prompt=(f"{BOY} holding a bunch of colorful balloons in a park while one balloon pops with "
                 "a comic star burst, his mouth a surprised round O, confetti pieces in the air, "
                 "candy color palette, bright cheerful daylight, surprised funny mood, " + STYLE)),
    dict(n="s08c",
         prompt=(f"sunset scene, {P1} waving goodbye at a garden gate while {P2} and {P3} walk home along "
                 "a winding path toward the red brick house, long soft shadows, "
                 "peach and lavender sunset palette, gentle golden hour light, warm farewell mood, " + STYLE)),

    # ── 9. 10 만들기 (보수) — 인어공주 목걸이 ──
    dict(n="s09",
         prompt=(f"close-up of {GIRL} sitting on a rock at the sea surface at golden sunset, "
                 "threading round white pearls onto a necklace string with a look of concentration, "
                 "a small open shell box of pearls beside her, sparkles on the water, "
                 "rose gold and aqua palette, golden sunset glow, focused crafting mood, " + STYLE)),
    dict(n="s09b",
         prompt=(f"{GIRL} proudly holding up a finished glowing pearl necklace that sparkles like a ring of "
                 "little moons, dolphins leaping behind her in the moonlit sea, "
                 "silver blue and pearl white palette, magical moonlight, proud sparkling mood, " + STYLE)),

    # ── 10. 숫자 쓰기 — 피노키오 책상 ──
    dict(n="s10",
         prompt=(f"{BOY} sitting at a small wooden school desk happily writing with a huge red pencil, "
                 "crumpled paper balls and an eraser on the desk, a warm study lamp, "
                 "warm wood brown and cream palette, cozy lamplight, diligent proud mood, " + STYLE)),
    dict(n="s10b",
         prompt=(f"{BOY} drawing big shapes in the air with a sparkling magic pencil that leaves a glowing "
                 "golden trail, stars swirling around him in a twilight sky, "
                 "deep violet and glowing gold palette, magical twilight, wonder inspired mood, " + STYLE)),
]

assert len({s["n"] for s in SCENES}) == len(SCENES)
