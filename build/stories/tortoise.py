# 토끼와 거북이 : 이야기 본문 + 장면별 t2i 프롬프트
TITLE = "토끼와 거북이"
EMOJI = "🐢"
KEY   = "tortoise"
FRAMES = 2  # 장마다 서로 다른 두 그림을 사용해 낭독 중간에 장면 전환

HARE = ("a cute chibi white rabbit with long floppy ears, a red racing scarf, "
        "big confident blue eyes and a cocky grin")
TORT = ("a cute chibi green tortoise with a round patterned shell, a tiny yellow backpack, "
        "gentle patient brown eyes and a calm smile")

STYLE = ("children's storybook illustration, cute chibi style, soft rounded shapes, adorable and charming, "
         "masterpiece, best quality, highly detailed, no text, no watermark, no signature")

NEG = ("text, watermark, signature, logo, letters, scary, dark, blood, weapon, knife, wound, ugly, deformed, "
       "extra fingers, extra limbs, bad anatomy, blurry, realistic photo, sexy, nsfw, adult")

PAGES = [
    dict(n="01", word="토끼",
         lines=["숲속에 잘난 척쟁이 토끼가 살았어요.",
                "\"나보다 빠른 동물은 없지!\"",
                "토끼는 폴짝폴짝 뛰어다니며 자랑했지요.",
                "동물 친구들은 고개를 절레절레 저었어요."],
         # 미디엄 · 자랑하는 토끼 · 밝은 초록 숲
         prompt=(f"{HARE} striking a proud pose on a tree stump, chest puffed out, one paw pointing at himself, "
                 "squirrels and hedgehogs rolling their eyes around him, sunny forest clearing with mushrooms, "
                 "fresh green and white palette, dappled morning light, comically boastful mood, " + STYLE)),

    dict(n="02", word="거북이",
         lines=["그때 거북이가 천천히 걸어왔어요.",
                "\"토끼야, 나랑 달리기 시합할래?\"",
                "토끼는 배를 잡고 웃었지요.",
                "\"좋아! 지는 쪽이 없기다!\""],
         # 로우앵글 거북이 당당 · 대비 구도
         prompt=(f"low angle on {TORT} standing calm and determined with a tiny raised flipper, "
                 f"{HARE} laughing and rolling on the grass behind, forest animals gathering curiously, "
                 "warm earth green and brown palette, soft afternoon light, brave underdog mood, " + STYLE)),

    dict(n="03", word="해",
         lines=["시합 날 아침, 해가 방긋 떠올랐어요.",
                "\"저 산꼭대기 깃발까지 달리는 거야!\"",
                "부엉이 아저씨가 출발선을 그었지요.",
                "\"준비… 시…작!\""],
         # 출발선 광각 · 아침 해 · 활기
         prompt=("wide starting-line shot at sunrise, a big smiling sun rising over rolling hills, "
                 f"{HARE} in an exaggerated runner's crouch and {TORT} standing calmly at a chalk line, "
                 "a wise owl holding a checkered flag, cheering forest animals on both sides, "
                 "golden sunrise and mint green palette, energetic race-day mood, " + STYLE)),

    dict(n="04", word="산",
         lines=["토끼는 바람처럼 달려 나갔어요.",
                "산길을 순식간에 올라갔지요.",
                "뒤를 돌아보니 거북이는 콩알만 했어요.",
                "\"이 정도면 낮잠 자도 되겠는걸?\""],
         # 초광각 산 전경 · 작은 거북이 큰 산
         prompt=("very wide shot of a tall friendly mountain with a winding path and a flag on top, "
                 f"{HARE} already high up leaving a dust trail, tiny {TORT} far below plodding steadily, "
                 "small tortoise huge mountain, layered blue-green hills, clear midday sky, epic scale mood, " + STYLE)),

    dict(n="05", word="나무",
         lines=["토끼는 커다란 나무 그늘을 찾았어요.",
                "\"시원하다~ 잠깐만 눈을 붙이자.\"",
                "나무에 기대어 쿨쿨 잠이 들었지요.",
                "코가 벌렁벌렁, 드르렁드르렁."],
         # 나무 그늘 클로즈업 · 낮잠 · 나른한 초록
         prompt=(f"close-up of {HARE} fast asleep against a big shady oak tree trunk, mouth open snoring "
                 "with a little bubble, his scarf as a blanket, zzz shapes floating up, dappled leaf shadows, "
                 "lazy deep green and gold palette, drowsy warm light, comic peaceful mood, " + STYLE)),

    dict(n="06", word="개미",
         lines=["거북이는 쉬지 않고 걸었어요.",
                "길가의 개미들이 응원해 주었지요.",
                "\"거북이 아저씨, 힘내세요!\"",
                "거북이는 씩씩하게 손을 흔들었어요."],
         # 개미 눈높이 접사 · 응원 · 흙길 갈색
         prompt=(f"extreme close-up at ant eye level, a cheering line of tiny cute ants waving leaf flags, "
                 f"{TORT} walking past above them waving back with a warm smile, pebbles and dandelions like giants, "
                 "warm soil brown and leaf green palette, low golden light, heartwarming supportive mood, " + STYLE)),

    dict(n="07", word="달팽이",
         lines=["느림보 달팽이도 구경을 나왔어요.",
                "\"거북이가 나보다 빠르네!\"",
                "달팽이는 더듬이를 흔들며 웃었지요.",
                "거북이는 벌써 산 중턱을 지났어요."],
         # 유머 비교 컷 · 달팽이 전경 · 파스텔
         prompt=(f"funny composition, a tiny chibi snail with a swirly pink shell watching amazed in the foreground, "
                 f"{TORT} steadily climbing the mountain path in the middle distance, a speed line behind the tortoise "
                 "drawn like a joke, wildflowers, soft pastel palette, light afternoon sun, gentle humorous mood, " + STYLE)),

    dict(n="08", word="왕관",
         lines=["토끼가 눈을 번쩍 떴을 때는 늦었어요!",
                "거북이가 막 깃발에 도착한 거예요.",
                "\"거북이 우승! 만세!\"",
                "부엉이가 거북이에게 왕관을 씌워 줬지요."],
         # 정상 시상 · 석양 역광 · 금빛
         prompt=(f"mountaintop award moment at golden sunset, the wise owl placing a small golden crown on {TORT} "
                 f"beside the checkered flag, confetti leaves, {HARE} arriving below panting with a sheepish face, "
                 "cheering animals silhouetted, radiant gold and orange backlight, triumphant joyful mood, " + STYLE)),

    dict(n="09", word="무지개",
         lines=["토끼는 얼굴이 빨개졌어요.",
                "\"거북아, 내가 잘난 척해서 미안해.\"",
                "\"괜찮아, 우리 같이 내려가자!\"",
                "산 너머에 고운 무지개가 떴답니다."],
         # 화해 · 무지개 원경 · 부드러운 파스텔
         prompt=(f"{HARE} and {TORT} walking down the mountain path side by side, the rabbit gently carrying "
                 "the tortoise's tiny backpack, a huge soft rainbow arching over the valley after rain, "
                 "sparkling droplets on leaves, tender pastel rainbow palette, calm evening glow, "
                 "warm reconciliation mood, " + STYLE)),

    dict(n="10", word="하트",
         lines=["둘은 둘도 없는 친구가 되었어요.",
                "느려도 꾸준한 게 이긴다는 것,",
                "빨라도 겸손해야 한다는 것을 배웠지요.",
                "숲속에 웃음꽃이 활짝 피었답니다."],
         # 피크닉 피날레 · 하트 · 환한 파스텔
         prompt=(f"bright cheerful picnic finale, {HARE} and {TORT} sharing carrot cake on a checkered blanket, "
                 "forest friends around them, floating pink heart shapes and flower petals in the air, "
                 "the crown resting playfully on the snail, bright pastel palette, sunny warm light, "
                 "friendship celebration mood, " + STYLE)),
]

assert len(PAGES) == 10

# 앞·뒤 문장의 사건, 카메라 거리, 인물 행동을 바꾼 두 프레임 스토리보드.
FRAME_PROMPTS = [
    (
        f"{HARE} stands alone on a tree stump in a sunny forest clearing, chest puffed out and one paw pointing proudly at himself as if claiming he is fastest, medium low-angle portrait",
        f"dynamic wide scene of {HARE} hopping in fast circles around squirrels and hedgehogs while boasting, dust puffs and motion arcs behind him, the animal friends visibly shake their heads and exchange tired looks",
    ),
    (
        f"{TORT} slowly approaches {HARE} on a quiet forest path and calmly raises one flipper to propose a race, balanced eye-level two-character composition, curious animals gathering behind",
        f"close comic reaction of {HARE} bent over holding his belly and laughing while {TORT} remains small, steady, and confident in the foreground, strong contrast in expressions",
    ),
    (
        "very wide sunrise landscape showing a winding mountain trail from the forest starting field to a tiny checkered flag at the summit, smiling sun above and racers gathered as small figures below",
        f"at the starting line, a wise owl sweeps a white chalk line across the ground then drops a checkered flag as {HARE} launches forward and {TORT} takes his first steady step, low action camera",
    ),
    (
        f"side-tracking action shot of {HARE} sprinting like the wind up a steep mountain path, red scarf streaming and stones flying, {TORT} a tiny figure far below on the winding trail",
        f"over-the-shoulder view from behind {HARE} high on a ridge looking back at the bean-sized {TORT}; the rabbit yawns and notices a large shady tree beside the path, slow relaxed late-noon mood",
    ),
    (
        f"{HARE} discovers a broad cool oak shade and stretches out beneath it, using his red scarf as a pillow while still glancing confidently down the empty path, medium side view",
        f"tight sleepy close-up of {HARE} deeply asleep against the oak trunk, mouth open with a comic snore bubble, ears drooping, moving sun patches showing time has passed",
    ),
    (
        f"wide low view of {TORT} steadily walking alone up a long rocky path without stopping, mountain slope filling the background and a line of tiny ants just becoming visible beside the trail",
        f"extreme ant-eye close-up of cheerful ants waving leaf flags and calling encouragement as {TORT} passes above them and waves back with a brave smile, warm golden trail light",
    ),
    (
        f"funny close foreground view of a pink-shelled snail staring in surprise as {TORT} walks past faster on the path, both visible at the same scale among giant grass blades",
        f"very wide mountain view showing {TORT} already halfway up the zigzag trail while the snail remains tiny far below, summit flag visible above, clear sense of distance and progress",
    ),
    (
        f"{HARE} jolts awake under the tree in alarm and sees far away that {TORT} is touching the summit flag, long-distance point-of-view composition with rabbit large foreground and finish tiny background",
        f"mountaintop award ceremony after the finish, wise owl gently places a golden crown on {TORT} while forest animals cheer and confetti falls; {HARE} arrives breathless at the edge, wide celebratory sunset scene",
    ),
    (
        f"quiet close two-shot after the race, {HARE} looks down with red embarrassed cheeks and apologizes while {TORT} listens kindly beside the finish flag, soft evening light",
        f"rear wide view of {HARE} and {TORT} walking down the mountain side by side, rabbit carrying the yellow backpack, a huge rainbow over the valley and wet leaves sparkling after rain",
    ),
    (
        f"peaceful friendship picnic, {HARE} and {TORT} sit face-to-face sharing carrot cake and talking thoughtfully about the race, crown set aside on the blanket, intimate warm morning scene",
        f"bright wide forest finale, {HARE} and {TORT} lead a friendly slow fun-run with all the animal friends laughing together among flowers, heart-shaped petals in the air, joyful community celebration",
    ),
]

for page, pair in zip(PAGES, FRAME_PROMPTS):
    page["frame_prompts"] = [prompt + ", " + STYLE for prompt in pair]

assert all(len(page["frame_prompts"]) == 2 for page in PAGES)
