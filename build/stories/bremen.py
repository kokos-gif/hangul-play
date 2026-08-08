# 브레멘 음악대 : 이야기 본문 + 장면별 t2i 프롬프트
TITLE = "브레멘 음악대"
EMOJI = "🎸"
KEY   = "bremen"

HORSE = "a cute chibi brown horse with a shaggy mane and kind droopy eyes"
DOG   = "a cute chibi beige puppy with floppy ears and a red bandana"
CAT   = "a cute chibi grey striped cat with big green eyes and a tiny bell"
HEN   = "a cute chibi white hen with a red comb and a polka-dot kerchief"
BAND  = f"four adorable chibi animal friends: {HORSE}, {DOG}, {CAT}, and {HEN}"

STYLE = ("children's storybook illustration, cute chibi style, soft rounded shapes, adorable and charming, "
         "masterpiece, best quality, highly detailed, no text, no watermark, no signature")

NEG = ("text, watermark, signature, logo, letters, scary, dark, blood, weapon, knife, wound, ugly, deformed, "
       "extra fingers, extra limbs, bad anatomy, blurry, realistic photo, sexy, nsfw, adult")

PAGES = [
    dict(n="01", word="말",
         lines=["옛날에 늙은 말 한 마리가 살았어요.",
                "이제 힘든 일은 할 수 없었지요.",
                "\"음악가가 되러 브레멘에 가야겠다!\"",
                "말은 씩씩하게 길을 나섰어요."],
         # 시골길 출발 · 아침 금빛
         prompt=(f"{HORSE} walking hopefully down a golden country road with a tiny knapsack, "
                 "wheat fields swaying, a signpost pointing far away, morning mist lifting, "
                 "warm wheat gold and soft blue palette, hopeful morning light, bittersweet but uplifting mood, " + STYLE)),

    dict(n="02", word="강아지",
         lines=["길에서 지친 강아지를 만났어요.",
                "\"나도 이제 사냥을 못 해서 쫓겨났어.\"",
                "\"그럼 나랑 같이 음악가가 되자!\"",
                "강아지는 꼬리를 살랑살랑 흔들었지요."],
         # 만남 · 들꽃 길가 · 초록
         prompt=(f"{HORSE} leaning down kindly to {DOG} sitting by the roadside with a small bundle, "
                 "the puppy's tail wagging in a blur, daisies and a wooden fence, "
                 "fresh green and cream palette, soft midday light, warm friendship mood, " + STYLE)),

    dict(n="03", word="고양이",
         lines=["담벼락 위에 고양이가 앉아 있었어요.",
                "\"나도 이제 쥐를 못 잡는다고 쫓겨났어.\"",
                "\"우리랑 같이 노래 부르러 가자!\"",
                "고양이가 폴짝 뛰어내렸지요."],
         # 담벼락 · 오후 주황 · 점프 순간
         prompt=(f"{CAT} leaping down gracefully from a stone wall to join {HORSE} and {DOG} below, "
                 "mid-air jump with a happy stretch, ivy on the wall, orange rooftops behind, "
                 "warm terracotta and sage palette, slanted afternoon light, welcoming playful mood, " + STYLE)),

    dict(n="04", word="닭",
         lines=["농장 지붕에서 닭이 울고 있었어요.",
                "\"꼬끼오! 나도 데려가 주면 안 될까?\"",
                "\"물론이지! 목소리가 아주 우렁찬걸!\"",
                "이제 넷은 신나는 친구가 되었지요."],
         # 농장 · 지붕 위 닭 · 노을 시작
         prompt=(f"{HEN} flapping down from a red barn roof toward the three friends waving below, "
                 "feathers floating, a weathervane and hay bales, early sunset peach sky, "
                 "barn red and peach palette, cozy farm light, jolly gathering mood, " + STYLE)),

    dict(n="05", word="달",
         lines=["밤이 되어 숲속을 걷는데,",
                "저 멀리 불 켜진 집이 보였어요.",
                "달빛이 나뭇길을 비춰 주었지요.",
                "\"저 집에서 하룻밤 쉬어 갈까?\""],
         # 밤 숲 · 달빛 · 남색+창문 불빛
         prompt=(f"night forest scene, {BAND} walking in a line along a moonlit path, a big friendly full moon "
                 "between tall tree silhouettes, one cottage window glowing warm orange far ahead, fireflies, "
                 "deep navy and warm amber palette, gentle moonlight, curious nighttime mood, " + STYLE)),

    dict(n="06", word="집",
         lines=["창문으로 살짝 안을 들여다보니,",
                "도둑들이 밥을 먹고 있었어요!",
                "\"우리가 저 집을 되찾아 주자.\"",
                "네 친구는 좋은 꾀를 냈지요."],
         # 창문 밖 훔쳐보기 · 실내 불빛 대비
         prompt=("outside a cottage window at night, "
                 f"{BAND} stacked on each other's backs peeking through the glass with wide curious eyes, "
                 "inside three silly cartoon robbers in striped shirts eating at a table, "
                 "warm interior light spilling out into cool blue night, sneaky comic mood, " + STYLE)),

    dict(n="07", word="기타",
         lines=["말이 기타를 잡고 자세를 잡았어요.",
                "강아지는 멍멍, 고양이는 야옹!",
                "닭도 꼬끼오 목청을 가다듬었지요.",
                "\"하나, 둘, 셋… 시작!\""],
         # 준비 순간 · 무대 느낌 · 보라+금
         prompt=(f"{HORSE} dramatically holding a guitar like a rock star, {DOG} with a harmonica, "
                 f"{CAT} at a washboard, {HEN} at a tiny microphone made of a flower, "
                 "posed under the window like a band about to play, moonlit stage feel, "
                 "violet and gold palette, theatrical anticipation mood, " + STYLE)),

    dict(n="08", word="북",
         lines=["쿵쿵! 둥둥! 야옹! 꼬끼오!",
                "넷이 한꺼번에 소리를 질렀어요.",
                "북소리 같은 노래가 쩌렁쩌렁!",
                "도둑들은 깜짝 놀라 도망쳤답니다."],
         # 폭발적 연주 · 도둑 도주 · 다이내믹
         prompt=(f"explosive comic moment, {BAND} bursting through the window singing at full volume, "
                 "big colorful sound waves and music notes blasting out, a drum rolling, "
                 "three striped robbers running away with hats flying off, "
                 "vivid rainbow sound-wave colors on night blue, slapstick energetic mood, " + STYLE)),

    dict(n="09", word="문",
         lines=["네 친구는 집 안으로 들어갔어요.",
                "문을 꼭 잠그고 배불리 먹었지요.",
                "\"이제 이 집은 우리 집이야!\"",
                "벽난로가 따뜻하게 타올랐어요."],
         # 실내 만찬 · 벽난로 · 따뜻한 주황
         prompt=(f"cozy interior, {BAND} feasting happily around a wooden table piled with bread and cheese, "
                 "the front door locked with a big latch, a crackling fireplace, instruments leaning by the wall, "
                 "warm orange and honey palette, snug firelight, satisfied cozy mood, " + STYLE)),

    dict(n="10", word="종",
         lines=["다음 날 아침, 종소리가 울렸어요.",
                "네 친구는 마당에서 음악회를 열었지요.",
                "숲속 동물들이 모두 구경을 왔어요.",
                "브레멘 음악대는 오래오래 행복했답니다."],
         # 아침 음악회 피날레 · 종 · 파스텔
         prompt=(f"bright morning concert finale, {BAND} performing joyfully on the cottage porch, "
                 "a golden bell ringing above the door, forest animals clapping in the flower garden, "
                 "music notes and petals floating, bunting flags, bright pastel rainbow palette, "
                 "sunny festival light, celebratory happy mood, " + STYLE)),
]

assert len(PAGES) == 10
