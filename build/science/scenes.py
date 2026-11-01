# 과학 놀이(science.html) 삽화 장면 정의 — 수학 앱과 같은 규칙.
# 캐릭터는 동화 모듈 상수 재사용, 장마다 카메라·시간대·조명·색조를 다르게.
# 개수가 중요한 물건은 그림에 넣지 않는다(모델이 개수를 못 지킴). NEG 에 숫자·글자 금지.
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "stories"))

from pigs3     import P1, P2, P3, PIGS, WOLF
from mermaid   import GIRL
from tortoise  import HARE, TORT
from bremen    import BAND

BOY = ("a cheerful cute chibi school-age child with short chestnut hair, big warm brown eyes, "
       "round rosy cheeks, a sunny yellow shirt and blue overalls")

STYLE = ("children's storybook illustration, cute chibi style, soft rounded shapes, adorable and charming, "
         "masterpiece, best quality, highly detailed, no text, no watermark, no signature")

NEG = ("text, numbers, letters, digits, watermark, signature, logo, scary, dark, blood, weapon, knife, wound, "
       "ugly, deformed, extra fingers, extra limbs, bad anatomy, blurry, realistic photo, sexy, nsfw, adult")

SCENES = [
    dict(n="menu",
         prompt=(f"wide cheerful scene, {BOY} holding a big magnifying glass leading {PIGS} and {GIRL} "
                 "on a nature expedition through a flower meadow, butterflies and a curious squirrel, "
                 "explorer hats and a little backpack, bright pastel palette, sunny morning light, "
                 "curious adventure mood, " + STYLE)),
    dict(n="fin",
         prompt=(f"celebration finale, {BOY} and {PIGS} and {GIRL} cheering with raised arms under falling "
                 "colorful confetti in a sunny garden, a friendly owl clapping its wings, balloons, "
                 "vivid rainbow palette, golden festive light, triumphant happy mood, " + STYLE)),

    # 1. 아기와 엄마 (1-LS3-1)
    dict(n="s01",
         prompt=("a proud mother hen with fluffy yellow chicks peeking from under her wing in a cozy barnyard nest, "
                 "a butterfly landing on a fence post, straw and daisies, "
                 "warm honey yellow palette, soft morning light, tender family mood, " + STYLE)),
    dict(n="s01b",
         prompt=("close-up of a beige mother dog gently nuzzling her sleepy puppy on a round cushion, "
                 "a knitted blanket, sunbeam through a window, "
                 "cream and soft brown palette, cozy afternoon light, loving gentle mood, " + STYLE)),

    # 2. 무얼 먹고 살까 (K-LS1-1)
    dict(n="s02",
         prompt=(f"{P1} feeding a happy rabbit a big orange carrot at a small farm fence while {P2} pours seeds "
                 "for chirping birds, a wooden feeding trough, vegetable garden behind, "
                 "fresh green and orange palette, bright daylight, caring cheerful mood, " + STYLE)),
    dict(n="s02b",
         prompt=(f"close-up of {GIRL} watering a tiny green sprout with a red watering can, sparkling water drops, "
                 "rich dark soil and small garden tools, the sun peeking from clouds above, "
                 "spring green and sky blue palette, fresh morning light, nurturing hopeful mood, " + STYLE)),

    # 3. 어디에 살까 (K-ESS3-1)
    dict(n="s03",
         prompt=("wide storybook panorama of animal homes: a whale spouting in a blue sea, a squirrel in a leafy "
                 "forest tree hollow, and a camel by a golden desert dune, all in one gentle rolling landscape, "
                 "aqua green and sand palette, clear bright daylight, wondrous discovery mood, " + STYLE)),
    dict(n="s03b",
         prompt=("a chubby cute penguin family sliding on sparkling blue ice floes under a pale arctic sky, "
                 "snowflakes drifting, a seal peeking from the water, "
                 "ice blue and white palette, cool crisp light, playful chilly mood, " + STYLE)),

    # 4. 몸의 비밀 (1-LS1-1)
    dict(n="s04",
         prompt=("a tall friendly giraffe stretching its long neck to munch leaves from a high acacia tree while "
                 "a baby elephant sprays a sparkling water fountain from its trunk below, savanna grass, "
                 "golden amber palette, warm afternoon light, amazed discovery mood, " + STYLE)),
    dict(n="s04b",
         prompt=(f"close-up of {BOY} kneeling with a magnifying glass looking at a cute hedgehog rolled into "
                 "a spiky ball next to a smiling turtle tucked in its patterned shell, forest floor with acorns, "
                 "moss green and brown palette, dappled forest light, curious gentle mood, " + STYLE)),

    # 5. 오늘의 날씨 (K-ESS2-1 · K-ESS3-2)
    dict(n="s05",
         prompt=(f"{PIGS} splashing happily in puddles under one big red umbrella in warm spring rain, "
                 "yellow rain boots, ripples and raindrops, a snail on a leaf, "
                 "fresh blue and red palette, soft rainy-day light, giggly cozy mood, " + STYLE)),
    dict(n="s05b",
         prompt=(f"{HARE} and {TORT} building a snowman together in falling snow, wrapped in scarves and mittens, "
                 "rosy cheeks, a warm lit cottage window behind, "
                 "powder blue and coral palette, soft winter light, rosy cheerful mood, " + STYLE)),

    # 6. 해님과 그늘 (K-PS3)
    dict(n="s06",
         prompt=("a sunny meadow split by one big leafy oak tree: a happy puppy resting in the cool blue shade "
                 "while sunflowers bask in the bright golden sunshine beside it, a picnic basket, "
                 "contrast of warm gold and cool blue palette, strong clear daylight, peaceful summer mood, " + STYLE)),
    dict(n="s06b",
         prompt=(f"{P2} hanging colorful laundry on a clothesline in bright sunshine while {P3} relaxes on "
                 "a deck chair under a striped parasol, gentle breeze, rolling hills, "
                 "crisp white and sky blue palette, sparkling midday light, breezy fresh mood, " + STYLE)),

    # 7. 낮과 밤 (1-ESS1)
    dict(n="s07",
         prompt=("magical split scene of one hill: daytime half with a smiling sun and a rainbow over flowers, "
                 "nighttime half with a crescent moon and twinkling stars over the same hill, a little house between, "
                 "gold to deep blue gradient palette, dreamy transition light, wondrous calm mood, " + STYLE)),
    dict(n="s07b",
         prompt=("a fluffy owl wide awake on a branch under a big yellow moon, sleeping birds in a nest nearby, "
                 "fireflies drifting over a quiet meadow, "
                 "navy and warm yellow palette, soft moonlight, hushed night mood, " + STYLE)),

    # 8. 그림자 놀이 (1-PS4-2·3)
    dict(n="s08",
         prompt=(f"{BOY} making a bunny hand-shadow on a warm lit wall with a glowing lamp, {GIRL} clapping "
                 "in delight, big soft shadow shapes, cozy dim room, "
                 "amber and deep violet palette, dramatic lamplight, magical playful mood, " + STYLE)),
    dict(n="s08b",
         prompt=(f"{PIGS} walking home at golden sunset with long stretched shadows on a country road, "
                 "one pig jumping so his shadow jumps too, fence posts casting stripes, "
                 "peach and lavender palette, low golden-hour light, funny warm mood, " + STYLE)),

    # 9. 밀까 당길까 (K-PS2-1)
    dict(n="s09",
         prompt=(f"{P1} pushing a wooden cart full of apples up a gentle hill while {P2} pulls the front handle "
                 "with a rope, teamwork, apples wobbling, a dirt path through a green orchard, "
                 "apple red and grass green palette, bright afternoon light, effortful teamwork mood, " + STYLE)),
    dict(n="s09b",
         prompt=(f"{GIRL} joyfully swinging high on a tree swing while {BOY} pushes from behind with both hands, "
                 "her hair flying, petals in the wind, a big oak tree, "
                 "pink and fresh green palette, breezy sunny light, exhilarated joyful mood, " + STYLE)),

    # 10. 소리 상자 (1-PS4-1)
    dict(n="s10",
         prompt=(f"{BAND} performing a cheerful concert on a little wooden stage: drum, guitar, trumpet and bell, "
                 "music vibration ripples drawn as soft curved lines in the air, bunting flags, "
                 "festive rainbow palette, warm stage light, lively musical mood, " + STYLE)),
    dict(n="s10b",
         prompt=("extreme close-up of chubby paws tapping a big red drum with round drumsticks, soft ripple "
                 "rings rising from the drumhead showing vibration, confetti dots, "
                 "cherry red and cream palette, punchy bright light, bouncy rhythmic mood, " + STYLE)),
]

assert len({s["n"] for s in SCENES}) == len(SCENES)
