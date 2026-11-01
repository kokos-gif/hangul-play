"""음악 놀이 메뉴·완료·영역별 삽화 22장용 ComfyUI 프롬프트."""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent.parent / "stories"))
from bremen import BAND
from mermaid import GIRL
from pigs3 import P1, P2, P3, PIGS
from tortoise import HARE, TORT

BOY = ("a cheerful cute chibi school-age child with short chestnut hair, big warm brown eyes, "
       "round rosy cheeks, a sunny yellow shirt and blue overalls")

STYLE = ("children's storybook illustration, cute chibi style, soft rounded shapes, adorable and charming, "
         "masterpiece, best quality, highly detailed, no text, no watermark, no signature")
NEG = ("text, numbers, letters, digits, musical notation text, watermark, signature, logo, scary, dark, "
       "blood, weapon, ugly, deformed, extra fingers, extra limbs, bad anatomy, blurry, realistic photo, "
       "sexy, nsfw, adult")

SCENES = [
    dict(n="menu", prompt=(f"wide cheerful children's music festival, {BOY}, {GIRL}, and {PIGS} dancing together "
         "while friendly animal musicians play colorful drums, guitar, trumpet and hand bells on a garden stage, "
         "floating ribbons suggesting rhythm, violet gold and coral palette, sunny joyful light, " + STYLE)),
    dict(n="fin", prompt=(f"grand music celebration finale, {BOY}, {GIRL}, and {BAND} bowing happily on a small "
         "storybook concert stage, colorful confetti and balloons, instruments sparkling, audience of friendly "
         "animals cheering, rich purple and golden palette, warm festive spotlight, " + STYLE)),

    dict(n="s01", prompt=(f"{P1} tapping a large round drum steadily while {P2} and {P3} march in a neat circle, "
         "their feet moving together, bright playroom with ribbons swaying in rhythm, warm orange and blue palette, "
         "clear morning light, focused happy mood, " + STYLE)),
    dict(n="s01b", prompt=(f"close-up of {BOY} gently tapping two wooden rhythm sticks while {GIRL} claps along, "
         "soft glowing pulse rings in the air, cozy music room, teal and yellow palette, calm attentive mood, " + STYLE)),

    dict(n="s02", prompt=(f"playful stop-and-go music game, {HARE} frozen like a statue with paws raised while "
         f"{TORT} taps a little green hand drum, {BOY} holds up a friendly red stop paddle, classroom stage, "
         "red green and cream palette, lively clear light, funny concentrated mood, " + STYLE)),
    dict(n="s02b", prompt=(f"{PIGS} dancing under green lantern light then freezing suddenly beside a red lantern, "
         "one pig balancing on one foot, music room with soft curved sound ripples, playful theatrical light, " + STYLE)),

    dict(n="s03", prompt=(f"{GIRL} plays a short rhythm on a small drum and {BOY} answers on another drum like an echo, "
         "soft sound waves travel between them across a cozy wooden music room, coral and aqua palette, "
         "warm afternoon light, curious cooperative mood, " + STYLE)),
    dict(n="s03b", prompt=("two cute parrots on opposite tree branches copying each other's rhythmic beak taps on "
         "hollow coconuts, echo ripples between branches, tropical leaves, turquoise and mango palette, bright light, " + STYLE)),

    dict(n="s04", prompt=(f"split motion scene, {HARE} runs quickly with a tiny tambourine while {TORT} walks slowly "
         "holding a small bell, flowing ribbons show contrasting movement speeds, meadow path, fresh green and pink palette, " + STYLE)),
    dict(n="s04b", prompt=(f"{BOY} conducts animal musicians, one side moving in quick lively motion and the other "
         "side swaying slowly, colorful scarves and gentle motion arcs, purple and yellow stage lighting, " + STYLE)),

    dict(n="s05", prompt=(f"{P1} gently taps a tiny triangle while {P2} plays a big bass drum with a soft mallet, "
         "visual contrast between delicate small ripples and broad bold sound waves, bright rehearsal room, "
         "lavender and coral palette, friendly careful mood, " + STYLE)),
    dict(n="s05b", prompt=(f"{GIRL} whispers a lullaby to a sleepy kitten while {BOY} joyfully rings a large hand bell "
         "farther away, cozy stage divided by soft and energetic light, blue and gold palette, " + STYLE)),

    dict(n="s06", prompt=("a tiny bluebird singing from a high tree branch and a friendly brown bear humming below "
         "beside a large cello, curving sound ribbons rise high and low, forest clearing, sky blue and deep brown palette, "
         "soft daylight, wondrous listening mood, " + STYLE)),
    dict(n="s06b", prompt=(f"{BOY} reaches upward toward floating bright chime sounds while {GIRL} crouches near a "
         "low resonant floor drum, musical height shown by glowing bubbles at different levels, violet and cyan palette, " + STYLE)),

    dict(n="s07", prompt=(f"{PIGS} climb a rainbow staircase made of glowing sound steps, each pig standing higher "
         "than the last with little bells, dreamy music garden, rainbow and violet palette, magical upward light, " + STYLE)),
    dict(n="s07b", prompt=(f"{BOY} slides down a gentle curved ribbon like a musical hill while {GIRL} points to the "
         "descending trail of glowing notes, sunset sky, peach blue and purple palette, adventurous joyful mood, " + STYLE)),

    dict(n="s08", prompt=("two friendly owls listen carefully to matching little music boxes on a moonlit windowsill, "
         "one pair of identical glowing sound ribbons and another pair with different curves, navy and gold palette, "
         "quiet concentrated mood, " + STYLE)),
    dict(n="s08b", prompt=(f"{HARE} and {TORT} hold shell-shaped listening cups to their ears while comparing two "
         "bird songs in a garden, soft colored sound waves, mint and lavender palette, bright curious mood, " + STYLE)),

    dict(n="s09", prompt=(f"{GIRL}, {BOY}, and {PIGS} clap the syllable rhythm of fruit names around a picnic table, "
         "banana, butterfly toy, rainbow kite and sunflower nearby, hands mid-clap, sunny orchard, yellow green palette, " + STYLE)),
    dict(n="s09b", prompt=(f"close-up of {BOY} saying a word slowly while tapping a hand drum and {GIRL} counts the "
         "spoken beats with colorful round stones, cozy classroom floor, warm coral and cream palette, " + STYLE)),

    dict(n="s10", prompt=(f"{BOY} as a tiny composer arranging colorful round sound stones and quiet cloud shapes on "
         "a low music table while {GIRL} plays the finished pattern on a drum, imaginative studio, purple gold palette, "
         "warm creative light, proud inventive mood, " + STYLE)),
    dict(n="s10b", prompt=(f"{PIGS} invent their own short percussion music with drum, bell and wooden blocks, each "
         "taking turns while friendly animals listen, handmade concert corner, vivid rainbow palette, celebratory light, " + STYLE)),
]

assert len(SCENES) == 22
assert len({scene["n"] for scene in SCENES}) == len(SCENES)
