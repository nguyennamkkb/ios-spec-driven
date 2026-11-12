# Creative direction

How to get from "this screen needs an image" to a picture people remember. Taste is a process, not luck: a brand world, several concepts, a deliberate surprise, and tests that catch the generic.

## 1. Start from the sentence

Write what the user should **feel or understand** in this exact moment, in one sentence, before any visual: "Your evenings add up to something" (paywall), "Starting is one line away" (empty state), "Tonight counted" (success). The picture is that sentence without words.

## 2. The brand world

Pictures across an app feel designed when they belong to one world. Fix it once, from the design direction, and reuse it on every surface:

| Element | Decide | Example (calm evening journal) |
|---|---|---|
| Character | who appears, or the mascot, with its sheet | a young woman with a messy bun; a sleepy cat |
| Setting | where the scenes happen | a lamp-lit corner at dusk |
| Props (4–6) | objects that recur and carry meaning | arc lamp, small notebook, paper lanterns, mug with steam, crescent moon |
| Light | the light that defines the mood | warm amber pool of lamplight on deep charcoal or white |
| Motion language | how things move in the pictures | drifting loops, rising specks, curly strings |

A surface then becomes a **moment** in that world: the empty state is the notebook open under the lamp, success is one more lantern lit, the paywall is the whole garland glowing, the error is the cat asleep on the notebook.

## 3. The metaphor ladder

Write three concepts on different rungs, then choose:

| Rung | What it is | Paywall example | Usually |
|---|---|---|---|
| 1 Literal | the thing itself | a phone showing charts | clear, forgettable |
| 2 Object metaphor | one object standing for the idea | a journal glowing from inside | strong for spots and banners |
| 3 Scene | a character acting it out | a woman hanging a garland of lanterns, half of them lit | strong for heroes |
| 4 World moment | a scene from the brand world that only this app could show | the cat watching the last lantern of the year light up | most memorable; needs a defined world |

Choose with three questions: **clear** in three seconds at real size? **surprising** — would a competitor have drawn it? **true** to what the surface promises? Prefer the highest rung that stays clear.

## 4. Surprise devices

Pick one per picture and name it:
- **Scale play** — an object much bigger or smaller than expected (an oversized moon in a tile, a tiny person beside a huge notebook).
- **Light as story** — the meaning carried by what glows (lit lanterns = logged days).
- **Unexpected viewpoint** — from above, from the floor, through a window, over the shoulder.
- **Character reacting** — the mascot or the cat responds to the moment (peeks, sleeps, celebrates).
- **Visual rhyme** — a shape repeated across surfaces (the lantern circle becomes the badge frame and the progress dot).
- **Time** — the same scene at another hour or season (home header, streaks).
- **Edge play** — the art crossing the frame or cut by it, so the slot feels like a window onto a bigger world.

## 5. Clichés to refuse

| Moment | Cliché | Climb to |
|---|---|---|
| Premium | crown, diamond, gold coins, "PRO" ribbon, lock | what the tier unlocks, shown glowing or complete |
| Growth | rocket, rising arrow, plant in a pot alone | a character tending something over time |
| Idea / insight | light bulb, brain | the finding as a scene (a pattern of lanterns, a path) |
| Empty | magnifier, empty box, tumbleweed | an invitation in the world (open notebook, lamp just switched on) |
| Error | broken robot, red cross, sad face | a gentle mishap in the world |
| Success | trophy, thumbs-up, fireworks | the earned moment in the world (one more lantern lit) |
| Security / privacy | padlock, shield | a private place (a closed notebook on a nightstand) |
| Community | handshake, generic group photo | people sharing a specific moment |

## 6. Craft tests (on the generated image, at real size)

1. **Three-second test** — show it at its real point size; can someone say what it means in three seconds?
2. **Silhouette test** — fill it black at 25 % size; is the subject still readable? If not, simplify the outline or enlarge the subject.
3. **Squint test** — blur your eyes; does the lead colour pull to the subject and away from the text zone?
4. **Thumbnail test** — at 64 px (thumbnails, badges) does it still read, or is it noise?
5. **Neighbour test** — next to the previous and next surfaces, does it belong to the same world and differ in composition?
6. **Text test** — with the real title and button on it, is the text zone still ≥ 4.5:1 (`measure_coverage.py --text-zone`)?

## 7. Series thinking

Surfaces that repeat (tiles, badges, thumbnails, headers, avatars) are designed as a **series before the first prompt**: one frame, one camera, one lighting, one palette role map, and a list of the motifs that change. Generate the series anchor first and attach it as the reference for the rest.
