# 피노키오 : 이야기 본문 + 장면별 t2i 프롬프트 (신데렐라와 같은 구조)
# 장마다 카메라 · 시간대 · 조명 · 색조를 다르게 잡아 10장이 비슷해 보이지 않게 한다.

TITLE = "피노키오"
EMOJI = "🪆"
KEY   = "pinocchio"

BOY = ("a cute chibi wooden puppet boy with a round wooden head, big shiny brown eyes, rosy painted cheeks, "
       "a small pointed yellow hat with a red feather, red bow tie, blue shorts, visible round wooden joints")
OPA = ("a kind chubby old woodcarver with a bushy white mustache, round glasses and a brown leather apron")

STYLE = ("children's storybook illustration, cute chibi style, soft rounded shapes, adorable and charming, "
         "masterpiece, best quality, highly detailed, no text, no watermark, no signature")

NEG = ("text, watermark, signature, logo, letters, scary, dark, blood, weapon, knife, wound, ugly, deformed, "
       "extra fingers, extra limbs, bad anatomy, blurry, realistic photo, sexy, nsfw, adult")

PAGES = [
    dict(n="01", word="나무",
         lines=["옛날에 나무를 깎는 할아버지가 살았어요.",
                "할아버지는 밤늦도록 나무를 다듬었지요.",
                "\"오늘은 귀여운 인형을 만들어 볼까?\"",
                "톱밥이 눈처럼 폴폴 날렸어요."],
         # 공방 실내 · 램프 불빛 · 손 클로즈업 · 호박색
         prompt=(f"close-up on the hands of {OPA} carving a small wooden puppet at a cluttered workbench, "
                 "wood shavings curling and floating in the air, an oil lamp glowing warmly, chisels and tiny tools scattered, "
                 "warm amber and deep brown palette, cozy late-night workshop light, gentle focused mood, " + STYLE)),

    dict(n="02", word="인형",
         lines=["드디어 나무 인형이 다 만들어졌어요.",
                "할아버지는 인형을 번쩍 들어 올렸지요.",
                "\"네 이름은 피노키오란다!\"",
                "인형은 방긋 웃는 얼굴이었어요."],
         # 로우앵글 · 들어올리는 순간 · 금빛
         prompt=(f"low angle looking up, {OPA} joyfully lifting up {BOY} with both arms, the old man laughing with delight, "
                 "warm golden lamplight from below, hanging finished puppets and clocks on the workshop walls, "
                 "rich gold and chestnut palette, proud tender mood, " + STYLE)),

    dict(n="03", word="별",
         lines=["그날 밤 창밖에 큰 별이 떴어요.",
                "할아버지는 두 손을 모으고 빌었지요.",
                "\"이 아이가 진짜 아이가 되게 해 주세요.\"",
                "별빛이 창문으로 스며들었어요."],
         # 실내에서 창밖 · 뒷모습 실루엣 · 깊은 남색
         prompt=("seen from inside a dark room looking out through a large window, silhouettes of "
                 f"{OPA} and the small wooden puppet from behind, one enormous bright star glowing in a deep navy night sky, "
                 "starlight streaming through the glass onto the floor, deep indigo and pale silver palette, "
                 "quiet hopeful mood, strong backlight, " + STYLE)),

    dict(n="04", word="요정",
         lines=["그때 파란 빛이 방 안을 채웠어요.",
                "아름다운 파란 요정이 나타났답니다.",
                "\"착한 아이가 되면 진짜 사람이 될 거야.\"",
                "요정이 인형의 이마를 톡 짚었어요."],
         # 앙각 · 청록 마법광 · 파티클
         prompt=("low angle, a gentle blue fairy with translucent glowing wings and a flowing turquoise gown floating above, "
                 f"touching the forehead of {BOY} with a glowing fingertip, swirling cyan magic particles filling the room, "
                 "brilliant teal and white palette, strong magical glow, wondrous hushed mood, " + STYLE)),

    dict(n="05", word="책",
         lines=["아침이 되자 인형은 걷고 말했어요.",
                "할아버지는 책 한 권을 사 주었지요.",
                "\"학교에 가서 열심히 배우렴.\"",
                "피노키오는 책을 안고 길을 나섰어요."],
         # 아침 골목 · 밝은 하늘색 · 경쾌
         prompt=(f"{BOY} walking cheerfully down a cobblestone village street hugging a big book, "
                 "colorful shuttered houses and flower boxes on both sides, laundry lines overhead, morning birds flying, "
                 "bright sky blue and warm cream palette, crisp fresh morning sunlight, cheerful bouncy mood, " + STYLE)),

    dict(n="06", word="여우",
         lines=["가는 길에 여우와 고양이를 만났어요.",
                "\"학교보다 재미있는 곳이 있단다!\"",
                "둘은 피노키오의 어깨를 툭툭 쳤지요.",
                "피노키오는 그만 따라가고 말았어요."],
         # 저녁 · 자홍/보라 · 극장 간판 조명
         prompt=("a sly grinning chibi fox in a patched purple coat and a scruffy chibi cat leaning in on either side of "
                 f"{BOY}, pointing toward a glittering puppet theatre sign with round marquee lights, "
                 "evening street with long shadows, magenta violet and warm amber palette, theatrical sign glow, "
                 "mischievous tempting mood, " + STYLE)),

    dict(n="07", word="코",
         lines=["할아버지가 어디 갔었냐고 물었어요.",
                "\"저는 학교에 잘 다녀왔어요.\"",
                "그러자 코가 쭈욱 길어졌어요!",
                "작은 새 한 마리가 코 위에 앉았지요."],
         # 정면 클로즈업 · 밝은 실내 · 코믹
         prompt=(f"funny close-up of {BOY} with a very long comically stretched wooden nose, wide surprised eyes and a guilty "
                 "expression, a tiny blue bird perched calmly on the tip of his nose, sunlit cozy room with a checkered floor, "
                 "bright cream and soft red palette, clear even daylight, comical playful mood, " + STYLE)),

    dict(n="08", word="바다",
         lines=["할아버지가 피노키오를 찾아 떠났어요.",
                "작은 배를 타고 바다로 나갔지요.",
                "그런데 큰 파도가 밀려왔어요.",
                "피노키오도 할아버지를 찾아 나섰어요."],
         # 초광각 · 폭풍 · 회청색 · 극적
         prompt=("very wide dramatic shot, a tiny wooden rowboat tossed on enormous rolling stormy waves, "
                 f"{OPA} clinging to the mast, dark churning clouds and a distant lighthouse beam, "
                 "stormy slate blue and foamy white palette, dramatic overcast light, tense sweeping mood, "
                 "small boat huge sea, " + STYLE)),

    dict(n="09", word="고래",
         lines=["커다란 고래가 입을 쩍 벌렸어요.",
                "피노키오는 고래 뱃속으로 들어갔지요.",
                "그곳에 할아버지가 앉아 있었어요!",
                "\"할아버지, 제가 왔어요!\""],
         # 고래 뱃속 · 어둠 속 등불 하나 · 강한 명암
         prompt=("inside the vast dark belly of a whale, a single small lantern casting a warm orange pool of light, "
                 f"{BOY} running with open arms toward {OPA} who sits on a broken boat plank, giant curved ribs arching "
                 "overhead in the darkness, deep teal shadows against warm orange lamplight, strong single-source light, "
                 "emotional reunion mood, " + STYLE)),

    dict(n="10", word="집",
         lines=["둘은 무사히 집으로 돌아왔어요.",
                "요정이 약속을 지켜 주었답니다.",
                "피노키오는 진짜 아이가 되었어요!",
                "둘은 오래오래 행복하게 살았어요."],
         # 환한 아침 · 파스텔 무지개 · 축하
         prompt=("bright cheerful scene in front of a cozy cottage with a red roof, a real human chibi boy with soft brown hair, "
                 "rosy cheeks and the same yellow feathered hat hugging "
                 f"{OPA} tightly, the blue fairy smiling in the air above, confetti petals and ribbons everywhere, "
                 "blooming garden, bright pastel rainbow palette, clear warm morning daylight, joyful celebratory mood, " + STYLE)),
]

assert len(PAGES) == 10
