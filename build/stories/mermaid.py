# 인어공주 : 이야기 본문 + 장면별 t2i 프롬프트 (신데렐라와 같은 구조)
# 장마다 카메라 · 시간대 · 조명 · 색조를 다르게 잡아 10장이 비슷해 보이지 않게 한다.

TITLE = "인어공주"
EMOJI = "🧜"
KEY   = "mermaid"
FRAMES = 2  # 장마다 서로 다른 두 그림을 사용해 낭독 중간에 장면 전환

GIRL = ("a cute chibi little mermaid girl with long flowing coral-pink hair, big sparkling aqua eyes, "
        "round rosy cheeks, a shimmering emerald-green fish tail with sparkly scales, a seashell top")
LEGS = ("the same cute chibi girl with long flowing coral-pink hair, big sparkling aqua eyes, round rosy cheeks, "
        "now with human legs, wearing a simple sky-blue dress")
PRINCE = "a cute chibi prince boy with wavy golden hair, kind hazel eyes, a white sailor uniform with navy trim"

STYLE = ("children's storybook illustration, cute chibi style, soft rounded shapes, adorable and charming, "
         "masterpiece, best quality, highly detailed, no text, no watermark, no signature")

NEG = ("text, watermark, signature, logo, letters, scary, dark, blood, weapon, knife, wound, ugly, deformed, "
       "extra fingers, extra limbs, bad anatomy, blurry, realistic photo, sexy, nsfw, adult")

PAGES = [
    dict(n="01", word="바다",
         lines=["깊고 푸른 바다 밑에 왕국이 있었어요.",
                "산호 궁전이 반짝반짝 빛났지요.",
                "물고기들이 떼 지어 헤엄쳐 다녔어요.",
                "바다 나라는 언제나 평화로웠답니다."],
         # 초광각 수중 원경 · 청록 그라데이션
         prompt=("very wide underwater establishing shot, a magnificent coral palace kingdom on the sea floor, "
                 "schools of colorful tropical fish swimming between pink coral towers, sun rays filtering down "
                 "through turquoise water, tiny bubbles rising, aqua and coral pink palette, dreamy underwater light, "
                 "peaceful majestic mood, " + STYLE)),

    dict(n="02", word="인어",
         lines=["궁전에는 막내 인어 공주가 살았어요.",
                "노래를 아주 잘 부르는 아이였지요.",
                "인어의 노래가 물결을 타고 퍼지면,",
                "물고기들도 함께 춤을 추었어요."],
         # 미디엄 · 노래하는 주인공 · 밝은 청록+분홍
         prompt=(f"{GIRL} singing joyfully on a coral rock, musical notes floating as glowing bubbles around her, "
                 "small fish and seahorses dancing in a circle, anemones swaying, bright aqua and pink palette, "
                 "soft shimmering underwater glow, cheerful musical mood, " + STYLE)),

    dict(n="03", word="돌고래",
         lines=["인어에게는 단짝 친구가 있었어요.",
                "장난꾸러기 돌고래였지요.",
                "둘은 바닷속을 신나게 헤엄쳤어요.",
                "\"오늘은 바다 위로 올라가 볼까?\""],
         # 다이내믹 대각선 · 속도감 · 물거품 궤적
         prompt=(f"dynamic diagonal action shot, {GIRL} riding joyfully alongside a smiling chibi dolphin, "
                 "both zooming through the water leaving spiral bubble trails, motion streaks, playful sea turtles behind, "
                 "vivid cyan and silver palette, sparkling speed lines, exhilarating playful mood, " + STYLE)),

    dict(n="04", word="돛단배",
         lines=["바다 위에는 하얀 돛단배가 떠 있었어요.",
                "배에서 즐거운 음악 소리가 들렸지요.",
                "그런데 갑자기 폭풍이 몰아쳤어요!",
                "돛단배가 기우뚱기우뚱 흔들렸어요."],
         # 해수면 · 폭풍 · 회청색 극적
         prompt=("dramatic shot at sea level, a white sailboat with tall sails tossed on huge dark rolling waves, "
                 "storm clouds and rain streaks, lightning glow far away, "
                 f"{GIRL} peeking from the water in the foreground looking worried, "
                 "stormy slate blue and white foam palette, dramatic dim light, tense mood, " + STYLE)),

    dict(n="05", word="왕자",
         lines=["배에서 왕자가 바다에 빠지고 말았어요.",
                "인어는 있는 힘껏 헤엄쳐 갔지요.",
                "왕자를 안고 해변까지 데려다주었어요.",
                "\"부디 눈을 떠 주세요.\""],
         # 새벽 해변 · 부드러운 분홍 여명
         prompt=(f"gentle beach scene at dawn, {GIRL} in shallow water carefully watching over {PRINCE} "
                 "lying safely on the wet sand, calm waves lapping, seagulls in a soft pink and peach sunrise sky, "
                 "tender rose-gold dawn light, quiet caring mood, " + STYLE)),

    dict(n="06", word="문어",
         lines=["인어는 왕자를 다시 만나고 싶었어요.",
                "그래서 마법 문어 할멈을 찾아갔지요.",
                "\"다리를 줄 테니 목소리를 다오.\"",
                "인어는 고개를 끄덕였어요."],
         # 깊은 동굴 · 보라 마법광 · 명암 대비
         prompt=("inside a dim purple sea cave, a plump comical chibi octopus witch with a friendly sly smile, "
                 "round glasses and a tiny crown, glowing potion bottles floating around her eight curly tentacles, "
                 f"{GIRL} listening with big determined eyes, swirling violet and magenta magic light, "
                 "mysterious but not scary mood, " + STYLE)),

    dict(n="07", word="발",
         lines=["신기한 물약을 마시자 반짝반짝!",
                "꼬리가 두 다리로 변했어요.",
                "인어는 처음으로 발을 디뎌 보았지요.",
                "\"우와, 걸을 수 있어!\""],
         # 클로즈업 발 · 반짝 변신 · 금빛 모래
         prompt=(f"low close-up on the sandy beach, {LEGS} standing on tiptoe for the very first time, "
                 "sparkles swirling around her brand-new feet, footprints in golden sand, "
                 "her happy surprised face above, warm golden morning light, glittering transformation sparkles, "
                 "wondrous delighted mood, " + STYLE)),

    dict(n="08", word="성",
         lines=["왕자는 해변에서 인어를 알아보았어요.",
                "\"그때 저를 구해 준 분이군요!\"",
                "왕자는 인어를 성으로 초대했지요.",
                "하얀 성에는 깃발이 펄럭였어요."],
         # 원경 언덕 위 성 · 한낮 · 파랑+흰색
         prompt=(f"wide shot, {PRINCE} happily leading {LEGS} by the hand up a flower-lined path toward "
                 "a beautiful white castle with blue turrets and fluttering flags on a seaside cliff, "
                 "sparkling ocean below, clear blue sky with puffy clouds, bright white and azure palette, "
                 "crisp midday sunlight, welcoming exciting mood, " + STYLE)),

    dict(n="09", word="하트",
         lines=["둘은 금세 마음이 통했어요.",
                "함께 웃고 함께 춤을 추었지요.",
                "마음속에 예쁜 하트가 콩콩 뛰었어요.",
                "문어 할멈도 빙긋 웃으며 약속을 지켰답니다."],
         # 무도회 테라스 · 저녁 노을 · 하트 파티클
         prompt=(f"{LEGS} and {PRINCE} dancing together on a castle terrace overlooking the sea at sunset, "
                 "glowing pink heart shapes floating in the air around them, string lights and flower garlands, "
                 "the friendly octopus witch waving kindly from the water below, warm coral and lavender sunset palette, "
                 "romantic joyful mood, " + STYLE)),

    dict(n="10", word="해",
         lines=["다음 날 아침 해가 환하게 떠올랐어요.",
                "바다 친구들이 모두 축하하러 왔지요.",
                "돌고래도 물 위로 폴짝 뛰어올랐어요.",
                "모두 오래오래 행복하게 살았답니다."],
         # 밝은 아침 해변 축제 · 파스텔 무지개
         prompt=("bright cheerful beach celebration at sunrise, a big smiling sun rising over the sparkling sea, "
                 f"{LEGS} and {PRINCE} waving from the shore, a happy dolphin leaping high with a splash, "
                 "fish and sea turtles peeking from the waves, confetti bubbles in the air, "
                 "bright pastel rainbow palette, radiant morning light, celebratory happy mood, " + STYLE)),
]

assert len(PAGES) == 10

# 장면 전환용 스토리보드. 앞 그림은 1~2번째 문장, 뒤 그림은 3~4번째 문장을
# 각각 묘사한다. 단순한 시드 변형이 아니라 행동·구도·시간 흐름이 달라야 한다.
FRAME_PROMPTS = [
    (
        "extreme wide underwater establishing view of a coral kingdom and a luminous palace far below the ocean surface, grand architecture centered in the distance, quiet blue open water and shafts of morning light, serene majestic scale",
        "close lively street-level view inside the underwater kingdom, a dense school of colorful fish weaving through coral arches and sea plants beside small peaceful sea-creature families, low camera among the fish, bustling but gentle everyday life",
    ),
    (
        f"inside a pearl-and-coral bedroom of the palace, {GIRL} looking out of a round shell window while holding a tiny music box, intimate medium portrait, soft aqua window light, calm private morning",
        f"{GIRL} singing on a coral stage as rings of glowing bubbles carry her song outward, many fish circling and dancing around her in a spiral, wide energetic performance composition, sparkling pink and turquoise light",
    ),
    (
        f"{GIRL} greeting a playful smiling chibi dolphin nose-to-nose beside the palace garden, both touching fins in friendship, close two-character composition, warm gentle underwater light",
        f"dramatic upward-looking action shot of {GIRL} and the dolphin racing vertically toward the bright ocean surface, long bubble trails below them, palace tiny in the deep background, adventurous blue-to-gold lighting",
    ),
    (
        f"calm sunny sea before the storm, a white sailboat floating level on glassy water, {PRINCE} and musicians happily playing on deck, distant low horizon, airy wide side view, bright blue and white palette",
        "violent storm at the same sea, the white sailboat tilted steeply between towering dark waves, torn sail whipping, lightning behind it and figures holding the rail, low water-level camera, dramatic navy and silver palette",
    ),
    (
        f"underwater rescue action, {PRINCE} sinking beneath broken moonlit waves while {GIRL} swims upward and reaches for his hand, diagonal composition with bubbles and floating rope, urgent deep-blue lighting",
        f"quiet dawn beach, {GIRL} kneeling in shallow pink-gold surf beside the rescued unconscious {PRINCE}, supporting his head and watching anxiously, intimate side view, storm clouds clearing far away",
    ),
    (
        f"outside a mysterious purple sea cave, {GIRL} pauses at the entrance with a determined but worried face, tiny glowing jellyfish marking the path and palace far behind, wide lonely composition",
        f"inside the cave across a bubbling shell cauldron, a plump friendly-but-sly octopus witch offers a glowing blue potion to {GIRL}, the mermaid listens and nods, close negotiation scene, violet and teal magical light",
    ),
    (
        f"underwater transformation moment, {GIRL} drinking a glowing potion as emerald tail scales dissolve into swirling ribbons of light, full-body suspended pose inside the cave, circular magical composition",
        f"on a bright sandy beach, {LEGS} carefully taking her very first wobbly step with arms stretched for balance, footprints behind her and the sea cave in the distance, low side view, fresh sunrise light",
    ),
    (
        f"at the shoreline, {PRINCE} suddenly recognizes {LEGS} and reaches both hands toward her with grateful surprise, close eye-level reunion, white surf and rescued boat behind them",
        f"wide rear view of {PRINCE} and {LEGS} walking up a flower-lined hill toward a large white castle, many colorful flags blowing above the towers, long path leading into the distance, bright afternoon light",
    ),
    (
        f"inside a castle ballroom, {LEGS} and {PRINCE} laughing while learning a simple dance among flower garlands, medium full-body composition with turning movement, warm gold chandeliers",
        "back in the purple sea cave, the octopus witch smiles kindly and releases a glowing heart-shaped promise bubble from her hands, the bubble floating toward the distant castle visible through the cave opening, magical wide composition",
    ),
    (
        f"sunrise beach gathering, {LEGS} and {PRINCE} stand on shore as fish, turtles and sea friends arrive in sparkling shallow water carrying shells and flowers, wide welcoming composition, peach morning sky",
        f"climactic celebration, a dolphin leaps high above the water in the foreground with a huge splash while {LEGS}, {PRINCE}, and all sea friends cheer from shore and waves, dynamic low-angle freeze-frame, brilliant rainbow morning light",
    ),
]

for page, pair in zip(PAGES, FRAME_PROMPTS):
    page["frame_prompts"] = [prompt + ", " + STYLE for prompt in pair]

assert all(len(page["frame_prompts"]) == 2 for page in PAGES)
