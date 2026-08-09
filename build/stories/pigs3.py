# 아기돼지 삼형제 : 이야기 본문 + 장면별 t2i 프롬프트
TITLE = "아기돼지 삼형제"
EMOJI = "🐷"
KEY   = "pigs3"
FRAMES = 2  # 장마다 서로 다른 두 그림을 사용해 낭독 중간에 장면 전환

P1 = "a cute chibi piglet in a yellow straw hat and green overalls"
P2 = "a cute chibi piglet in a blue cap and red suspenders"
P3 = "a cute chibi piglet in round glasses and a smart brown vest"
PIGS = f"three adorable chibi piglets with round pink cheeks: {P1}, {P2}, and {P3}"
WOLF = ("a big fluffy grey chibi wolf with huge puffed cheeks and comically frustrated eyes, "
        "more silly than scary")

STYLE = ("children's storybook illustration, cute chibi style, soft rounded shapes, adorable and charming, "
         "masterpiece, best quality, highly detailed, no text, no watermark, no signature")

NEG = ("text, watermark, signature, logo, letters, scary, dark, blood, weapon, knife, wound, ugly, deformed, "
       "extra fingers, extra limbs, bad anatomy, blurry, realistic photo, sexy, nsfw, adult")

PAGES = [
    dict(n="01", word="돼지",
         lines=["옛날에 아기돼지 삼형제가 살았어요.",
                "\"이제 각자 집을 지어 보자!\"",
                "삼형제는 신나게 길을 떠났지요.",
                "보따리를 메고 콧노래를 불렀어요."],
         # 아침 들판 · 출발 · 밝은 초록
         prompt=(f"wide cheerful shot, {PIGS} marching happily down a winding country road with little bundles "
                 "on sticks over their shoulders, rolling green meadows and wildflowers, butterflies, "
                 "fresh green and sky blue palette, bright morning sunlight, adventurous cheerful mood, " + STYLE)),

    dict(n="02", word="새",
         lines=["첫째는 지푸라기로 집을 지었어요.",
                "\"금방 다 지었다! 이제 놀아야지!\"",
                "지붕 위에 작은 새가 앉았지요.",
                "\"짹짹! 그 집은 너무 약해 보여요!\""],
         # 접사 새 시점 · 짚집 · 노란 오후
         prompt=(f"close-up from a small blue bird's perch on a wobbly straw roof, looking down at {P1} "
                 "napping in a hammock beside his messy straw hut, straw pieces sticking out everywhere, "
                 "warm hay yellow and amber palette, lazy afternoon light, silly carefree mood, " + STYLE)),

    dict(n="03", word="나무",
         lines=["둘째는 나무로 집을 지었어요.",
                "뚝딱뚝딱 못을 박았지요.",
                "\"이 정도면 튼튼하겠지?\"",
                "나무집에서 톱밥 냄새가 났어요."],
         # 미디엄 · 공사 장면 · 갈색+주황
         prompt=(f"{P2} proudly hammering a plank onto a small crooked wooden cabin, nails and a saw scattered, "
                 "wood shavings flying, a ladder leaning on the wall, forest edge behind, "
                 "warm timber brown and orange palette, late afternoon glow, busy determined mood, " + STYLE)),

    dict(n="04", word="집",
         lines=["셋째는 벽돌로 집을 지었어요.",
                "하나하나 정성껏 쌓아 올렸지요.",
                "\"시간이 걸려도 튼튼한 게 최고야.\"",
                "빨간 벽돌집이 듬직하게 완성됐어요."],
         # 로우앵글 · 벽돌집 위용 · 붉은 벽돌+파란 하늘
         prompt=(f"low angle looking up at a sturdy red brick house with a neat chimney and round windows, {P3} "
                 "placing the last brick on top with a trowel, straight scaffolding, proud little flag on the roof, "
                 "brick red and clear blue palette, crisp bright daylight, solid proud mood, " + STYLE)),

    dict(n="05", word="늑대",
         lines=["그때 배고픈 늑대가 나타났어요.",
                "\"음, 맛있는 돼지 냄새가 나는걸?\"",
                "늑대는 숨을 크게 들이마셨지요.",
                "\"후우 불면 다 날아가 버릴 집이군!\""],
         # 실루엣 등장 · 보라 황혼 · 코믹한 위협
         prompt=(f"{WOLF} tiptoeing dramatically over a grassy hill at dusk, sniffing the air with a comically "
                 "exaggerated big nose, the three little houses visible in the valley below, fireflies, "
                 "purple and deep orange twilight palette, long comic shadows, playful suspense mood, " + STYLE)),

    dict(n="06", word="문",
         lines=["늑대가 벽돌집 문을 쾅쾅 두드렸어요.",
                "\"문 열어라, 아기돼지들아!\"",
                "\"안 돼요, 절대 안 열어 줄 거예요!\"",
                "삼형제는 문을 꼭 붙잡았지요."],
         # 실내 · 문 클로즈업 · 긴장 코믹
         prompt=(f"inside the cozy brick house, {PIGS} pressing their backs against a round wooden door together, "
                 "the wolf's silly eye peeking through the keyhole, furniture stacked as a barricade, "
                 "warm lamplight against cool blue window light, comic tense mood, " + STYLE)),

    dict(n="07", word="불",
         lines=["늑대는 훅훅 바람을 불었지만,",
                "벽돌집은 꿈쩍도 하지 않았어요.",
                "셋째는 벽난로에 불을 지폈지요.",
                "타닥타닥 장작이 타올랐어요."],
         # 벽난로 클로즈업 · 주황 불빛 · 아늑
         prompt=("close-up of a crackling fireplace with dancing orange flames and glowing logs, "
                 f"{P3} adding a log while his brothers warm their hooves, a big pot hanging over the fire, "
                 "flickering warm orange and deep brown palette, cozy firelight, snug safe mood, " + STYLE)),

    dict(n="08", word="물",
         lines=["늑대는 굴뚝으로 살금살금 내려왔어요.",
                "그런데 아래에는 물이 펄펄!",
                "\"앗, 뜨거워라!\"",
                "늑대는 펑 튀어 올라 달아났지요."],
         # 다이내믹 · 굴뚝 낙하 순간 · 김+물보라
         prompt=("dynamic comic moment, "
                 f"{WOLF} shooting up out of a big bubbling pot of water with a huge splash, steam clouds, "
                 "his tail sticking up, the three piglets ducking with wide eyes, water drops flying everywhere, "
                 "steamy white and orange palette, bouncy slapstick mood, " + STYLE)),

    dict(n="09", word="밥",
         lines=["늑대는 멀리멀리 도망갔어요.",
                "삼형제는 식탁에 둘러앉았지요.",
                "김이 모락모락 나는 밥을 먹었어요.",
                "\"역시 튼튼한 집이 최고야!\""],
         # 식탁 부감 · 저녁 램프 · 따뜻한 노랑
         prompt=(f"high angle view of {PIGS} sitting around a round wooden table sharing steaming bowls of rice "
                 "and vegetables, checkered tablecloth, a warm lamp above, night window behind, "
                 "honey yellow and soft brown palette, gentle lamplight, warm family mood, " + STYLE)),

    dict(n="10", word="꽃",
         lines=["삼형제는 벽돌집 앞에 꽃을 심었어요.",
                "알록달록 꽃밭이 생겼지요.",
                "형제는 사이좋게 함께 살았답니다.",
                "벽돌집에는 웃음소리가 가득했어요."],
         # 환한 정원 피날레 · 파스텔
         prompt=(f"bright cheerful finale, {PIGS} planting colorful flowers in front of the red brick house, "
                 "watering can sprinkling a little rainbow, butterflies and a friendly blue bird, "
                 "blooming pastel flower garden, bright pastel rainbow palette, sunny warm light, "
                 "happy peaceful mood, " + STYLE)),
]

assert len(PAGES) == 10
