# 신데렐라 : 이야기 본문 + 장면별 t2i 프롬프트
# 백설공주가 단조로웠던 원인(10장 모두 같은 스타일 접미사 / 카메라 지시 없음 / 전부 화창한 낮)을
# 피하려고, 장마다 카메라 · 시간대 · 조명 · 색조 · 감정을 전부 다르게 잡았다.

TITLE = "신데렐라"
EMOJI = "👠"
KEY   = "cinderella"

# 인물은 장마다 똑같이 반복해서 일관성을 유지한다 (누더기 / 드레스 두 벌)
RAGS = ("a cute chibi girl about six years old, wavy strawberry-blonde hair in a low bun with a few loose strands, "
        "big sparkling sky-blue eyes, round rosy cheeks, wearing a patched pale-brown work dress with a white apron")
GOWN = ("the same cute chibi girl, wavy strawberry-blonde hair in a neat updo with a small blue ribbon, "
        "big sparkling sky-blue eyes, round rosy cheeks, wearing a shimmering silver-blue ball gown")

STYLE = ("children's storybook illustration, cute chibi style, soft rounded shapes, adorable and charming, "
         "masterpiece, best quality, highly detailed, no text, no watermark, no signature")

NEG = ("text, watermark, signature, logo, letters, scary, dark, blood, weapon, knife, wound, ugly, deformed, "
       "extra fingers, extra limbs, bad anatomy, blurry, realistic photo, sexy, nsfw, adult")

PAGES = [
    dict(
        n="01", word="불",
        lines=["옛날 어느 마을에 마음씨 고운 소녀가 살았어요.",
               "새어머니와 두 언니는 소녀에게만 일을 시켰어요.",
               "소녀는 날마다 아궁이에 불을 지폈지요.",
               "재를 뒤집어써서 신데렐라라고 불렀어요."],
        # 부감 · 아침 · 호박색
        prompt=(f"high angle view looking down from above, {RAGS} sweeping the floor of a big old kitchen with a straw broom, "
                "dust motes sparkling in a warm amber sunbeam from a tall window, cozy cluttered kitchen with copper pots and a "
                "stone fireplace, warm ochre and honey brown palette, soft morning light, gentle homey mood, " + STYLE)),
    dict(
        n="02", word="쥐",
        lines=["그래도 신데렐라에게는 친구가 있었어요.",
               "다락방에 사는 작은 생쥐들이었지요.",
               '"찍찍! 우리가 도와줄게요!"',
               "생쥐들은 실을 물어다 주며 재잘거렸어요."],
        # 생쥐 눈높이 접사 · 먼지 낀 금빛
        prompt=("extreme close-up at mouse eye level, three adorable tiny mice with big round ears and little colorful scarves "
                f"standing on a wooden attic floor looking up cheerfully, {RAGS} smiling warmly in the soft-focus background behind them, "
                "a dusty golden light beam from a small round attic window, warm grey and gold palette, cozy intimate mood, " + STYLE)),
    dict(
        n="03", word="달",
        lines=["어느 날 성에서 무도회 초대장이 왔어요.",
               "언니들은 예쁜 옷을 입고 떠나 버렸어요.",
               "혼자 남은 신데렐라는 마당에 앉았지요.",
               "환하게 뜬 달을 보며 눈물을 흘렸어요."],
        # 광각 밤 · 뒷모습 · 차가운 남보라
        prompt=(f"wide night shot seen from behind, {RAGS} sitting small and alone on a stone step in a quiet courtyard, "
                "looking up at an enormous starry sky full of glowing stars and a thin crescent moon, tiny figure against a huge sky, "
                "deep indigo violet and soft cyan palette, cool moonlight, quiet wistful mood, " + STYLE)),
    dict(
        n="04", word="요정",
        lines=["그때 눈앞이 환하게 빛나기 시작했어요.",
               "상냥한 요정 할머니가 나타났답니다.",
               '"울지 마렴. 내가 도와주마."',
               "요정이 지팡이를 살랑 흔들었어요."],
        # 로우앵글 · 강한 역광 · 청록+금
        prompt=("low angle looking up, a kind plump fairy godmother with round glasses and a twinkling teal cloak floating in the air "
                f"waving a glowing wand, brilliant golden sparkles bursting outward in all directions, {RAGS} kneeling below with wide "
                "amazed eyes lit from above, radiant teal and gold palette, strong magical backlight, wondrous surprising mood, " + STYLE)),
    dict(
        n="05", word="호박",
        lines=["마당에 굴러다니던 호박이 있었어요.",
               "요정이 호박에 빛을 톡 뿌리자,",
               "호박은 커다란 황금 마차로 변했어요!",
               "생쥐들은 늠름한 말이 되었지요."],
        # 대각선 구도 · 변신 모션 · 노을
        prompt=("dynamic diagonal composition, a big round orange pumpkin in mid-transformation swirling upward into a golden carriage, "
                "spiraling sparkle trails and motion streaks, four cheerful mice stretching into elegant little horses, "
                f"{RAGS} laughing with delight, dusk sky in orange coral and lavender, energetic playful mood, " + STYLE)),
    dict(
        n="06", word="말",
        lines=["신데렐라의 옷도 은빛 드레스로 변했어요.",
               '"열두 시가 되면 마법이 풀린단다."',
               "네 마리 말이 힘차게 달리기 시작했어요.",
               "마차는 달빛을 따라 성으로 갔지요."],
        # 초광각 원경 · 달빛 · 작은 마차 큰 성
        prompt=("very wide establishing shot, a tiny golden carriage racing along a winding road on a hill toward an enormous fairytale "
                "castle with many warmly lit windows and blue pointed towers, full moon and drifting clouds, small carriage huge castle, "
                "deep blue moonlight with warm amber window glow, epic sweeping mood, " + STYLE)),
    dict(
        n="07", word="손",
        lines=["무도회장에 들어서자 모두가 돌아보았어요.",
               "왕자가 다가와 손을 내밀었지요.",
               '"저와 함께 춤을 추시겠어요?"',
               "둘은 손을 잡고 빙글빙글 춤을 추었어요."],
        # 무도회장 · 샹들리에 황금빛 · 회전 모션
        prompt=(f"{GOWN} dancing and spinning with a cute chibi prince boy with short chestnut hair in a white royal uniform with gold trim, "
                "her gown flaring outward in motion, grand ballroom with sparkling chandeliers and a polished marble floor reflecting light, "
                "other guests softly blurred around them, rich gold champagne and rose palette, warm glowing chandelier light, "
                "joyful romantic mood, " + STYLE)),
    dict(
        n="08", word="시계",
        lines=["그런데 커다란 시계가 뎅뎅 울렸어요.",
               "벌써 열두 시가 된 거예요!",
               '"어머, 이제 가야 해요!"',
               "신데렐라는 서둘러 계단을 뛰어 내려갔어요."],
        # 극적 앙각 · 자정 · 차가운 파랑
        prompt=("dramatic dynamic angle, an enormous clock tower face showing midnight looming overhead, "
                f"{GOWN} running down a wide marble staircase with a startled expression, her gown and hair swept back by motion, "
                "ringing bell ripples in the air, midnight blue and pale silver palette with a cold blue glow, urgent thrilling mood, " + STYLE)),
    dict(
        n="09", word="구두",
        lines=["급하게 뛰다가 구두 한 짝이 벗겨졌어요.",
               "계단에는 유리 구두만 반짝 남았지요.",
               "왕자는 그 구두를 소중히 주웠어요.",
               '"이 구두의 주인을 꼭 찾을 거야!"'],
        # 접사 · 얕은 심도 · 은빛 달빛
        prompt=("extreme close-up, a single sparkling glass slipper resting alone on a marble staircase step, delicate light refracting "
                "through the glass into tiny rainbows, the chibi prince's gentle hand reaching down toward it from the top of the frame, "
                "staircase softly blurred in the background, cool moonlit silver and pale blue palette, quiet tender mood, " + STYLE)),
    dict(
        n="10", word="반지",
        lines=["왕자는 온 마을을 돌며 구두를 신겨 보았어요.",
               "드디어 신데렐라의 발에 꼭 맞았지요!",
               "왕자는 신데렐라에게 반지를 끼워 주었어요.",
               "둘은 오래오래 행복하게 살았답니다."],
        # 밝은 정면 · 한낮 · 파스텔 무지개
        prompt=(f"bright cheerful full shot, {GOWN} and the cute chibi prince holding hands and smiling happily, the three little mice "
                "cheering at their feet, colorful confetti flower petals and ribbons filling the air, a sunny castle garden with blooming "
                "flowers behind them, bright pastel rainbow palette, clear warm daylight, celebratory happy mood, " + STYLE)),
]

assert len(PAGES) == 10
