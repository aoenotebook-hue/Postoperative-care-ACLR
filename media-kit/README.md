# Media kit: ACL app images and 10-second animations

Everything needed to make the new media with a Google AI Pro plan (pictures in Flow, clips in
Google Vids or the Gemini app), and to put it in the app. This folder is not published (`.vercelignore`).

## Rules

1. **No extra cost.** Use only credits included in the plan. Never press a top-up,
   "buy credits" or upgrade button. Do not use a Gemini API key (billed separately).
   When credits run out, stop and carry on another day.
2. **Read the cost or allowance shown before each generation.** Pictures in Flow must show
   0 credits. Do not make clips in Flow unless the doctor says so (30 credits each).
3. **One character everywhere:** the woman already in `images/`. Always attach the
   still listed for the shot. Never describe a new person.
4. **The doctor checks every clip** before it goes live, above all the anatomy ones.
   AI video often gets anatomy and exercise form subtly wrong.
5. **Do not delete an old file until its replacement is approved.**
6. Do not remove or blur any AI watermark.

## Current plan (31 Dec 2026)

1. **Pictures: Flow**, 0 credits. Attach the reference woman every time.
2. **Clips: Google Vids first, then the Gemini app.** Make one test clip, compare, and stop until
   the doctor chooses. Do not make other clips before that.

**Start pictures must be exactly 16:9 (marked L) or 9:16.** Google's help page says Vids adds black
bars to any other shape, and the stills in `images/` are 4:5. Make a start picture in Flow for each
clip, showing the *first* moment of the movement. Leave the app's own stills as they are.

### Test clip: `pre_4` (straight-leg raise)

Chosen because Flow got it wrong (the moving leg swapped partway), so it is a fair test, and because
the app needs it. The approved `videos/p1_5.mp4` shows the look to match.

**Start picture (Flow, 16:9, 0 credits; attach the reference woman and `images/pre_4.jpg`):**

> Same woman, same room and mat as the reference picture, side view, whole body in frame. She lies on
> her back. The leg nearest the camera is flat on the mat, knee fully straight, toes pointing up. The
> far leg is bent with its foot flat on the mat. Arms relaxed by her sides. Photorealistic, no text.

**Clip (Vids > Animate an image, landscape, 10 seconds):**

> Locked camera, one continuous shot. Only the leg nearest the camera moves. She tightens the thigh,
> keeps that knee completely straight and slowly lifts the leg until its heel is level with the top of
> the other knee. She holds it still for three seconds, then slowly lowers it flat to the mat. The far
> leg stays bent with its foot flat on the mat the whole time. Slow, controlled movement at a
> patient's pace. No text, no speech, no music.

**Pass only if all are true:**

- the same leg moves from start to finish, and the other foot never leaves the mat
- the knee stays straight, and the heel stops about level with the other knee
- same face, clothes and room throughout; no extra or bent limbs
- close to 10 seconds (the import script refuses under 9.5), no black bars, no visible watermark over the leg
- as sharp as `p1_5.mp4`

**One retake is allowed per tool.** If Vids fails twice, or does not offer 10 seconds, make the same
clip in the Gemini app with the same picture and prompt. Save as `media-kit/test/pre_4-vids.mp4` and
`media-kit/test/pre_4-gemini.mp4`; do not put them in `videos/` yet. Write down for each: model name,
length, size in pixels, whether any allowance or limit was shown, and minutes taken. Delete
`media-kit/test/` once a tool is chosen.

**Result, Google Vids (1 Jan 2027). The doctor chose Vids for the remaining clips:**

- Model Omni, 1280x720, 24 fps, 10.03 seconds, no black bars, no visible watermark. Each clip took
  one to three minutes and used "10s" of the Vids allowance. No credits. The total left is not shown.
- Take 1, started with the leg flat: failed. It lifted the other, bent leg.
- Take 2, started from `start/pre_4.jpg` with the leg already up: the correct leg was lowered and the
  other foot stayed on the mat. It rose a little too high first; that part is not used.
- The final clip is edited from take 2: the lowering played backwards, a hold, then the lowering.
- **Lesson:** start from the picture that shows the exercise position, and ask for one movement only.
- Flow's Generate button does not respond to remote control. Set up the prompt, shape and reference
  remotely, then the doctor presses the arrow. Check for 0 credits each time.

### Vids batch 1 (1 Jan 2027), waiting for the doctor's check

In `videos/`: `pre_4`, `p2_8`, `p2_1`, `p2_5`, `p2_7`, `p1_7`, `crutches_weightbearing`.
Start pictures are in `start/`. `p1_7`, `crutches_weightbearing` and `p2_1` used a retake that
started from a frame of the first take. Most clips are edited (reversed, repeated or slowed) from
the part of the take that was right.

- Standing shots: set **Portrait** before generating. Landscape cuts off the head and feet.
- Click "Generation settings" to see the allowance: 80 seconds left after this batch. It is shared
  with other Vids work on the same account.
- Crutch walking: check that the crutches move with the *braced* leg, not the good leg.

**New pictures, approved by the doctor (1 Jan 2027).** Start pictures are in `start/`:

- `p2_4`: the band is now fixed in front of her and pulls the knee forward.
- `brace`: one finger under a lower strap, hands off the hinge.
- `blood_clots`: heel on a towel, nothing under the knee.
- `meniscus_repair`: sitting, braced knee slightly bent, crutches beside her.
- `acl_care`: joined from `heel_prop`, `pre_5` and `p4_1`. Join its clip from the same three clips
  once `p4_1` has one, so it needs no Vids allowance.

**Gemini app works too (1 Jan 2027).** `brace` was made there with Create videos: 10 s, 1280x720,
no visible watermark. One clip took current usage from 7% to 13% and weekly usage from 14% to 15%.
Keep "Extra usage" off. Check gemini.google.com/usage before and after.

**All graft clips are made,** and `acl_care` is joined from `heel_prop`, `pre_5` and `p4_1` (three panels side by side, like its picture).

- `graft_healing` was made without AI allowance: `graft_healing.py` repaints the vessels out of the
  approved picture, then grows them back from both tunnels.
- `acl_graft` was made backwards: Gemini pulled the graft out of the finished picture, then
  5.7 to 8.6 s was reversed and slowed 2.6 times.
- `p2_4` worked in Gemini on the first try, once the prompt asked for a clear bent-to-straight change.
- `meniscus_repair`: take 2, using only 2.6 to 3.5 s, slowed four times and reversed. Later frames
  bend the knee close to 90 degrees and lift the heel, so do not use them.
- These three takes moved Gemini's current usage from 13% to 42%, about 10% each.
- `blood_clots` reuses `p1_3` (ankle pumps, heel on a towel), so it needs no new clip.

**Graft pictures:** both were made with Gemini's "Create images" by editing `acl_anatomy.jpg`, so the
knee matches. Approved by the doctor. Two pictures took about 3% of current usage.

## Settings (Flow clips, only if the doctor goes back to Flow)

Flow > Frames to Video > start frame = the still named after the shot (`images/<id>.jpg`)
> Omni Flash 1.2 > 720p > 10 seconds > 1 output. Standing shots: portrait 9:16.
Lying or sitting shots (marked L): landscape 16:9. If Flow crops the still badly, use it as
an *ingredient* (reference image) instead of a start frame.

**Make the pilot first:** `p2_3`, `pre_3`, `acl_anatomy`. Get the doctor's approval of the
look before spending credits on the rest.

**Pilot status (25 Dec 2026):**

- `p2_3`: movement, character and room match the prompt.
- `pre_3`: fixed in f85cd94; the heel now stays down.
- `acl_anatomy`: **approved by the doctor, 25 Dec 2026.** Use `images/acl_anatomy.jpg` as the
  reference image for `acl_graft` and `graft_healing`, so all anatomy shares this look.

**Reviewed clips (25 Dec 2026).** Movement checked in the cloud session, all good:
`acl_anatomy`, `p2_3`, `heel_prop`, `p1_1`, `p1_3`, `p1_4`, `p1_8`, `p2_2`, `p2_6`, `positioning_sleep`, `pre_2`, `pre_3`, `pre_5`, `showering`, `swelling_ice`.

**Approved and added to the app (25 Dec 2026):** `p1_5`, `p1_2`, `pre_1`, `pre_6`, `p1_6`.

**Batch A to redo (9):**

- `pre_4`, `p2_8`: the moving leg swaps partway.
- `p2_1`: the whole leg drops from the hip.
- `p2_4`: the leg kicks forward.
- `p2_5`: she never steps up.
- `p2_7`: short balance, then she switches feet.
- `meniscus_repair`: the knee never bends.
- `p1_7`: the braced leg slides backwards (about second 4.5).
- `crutches_weightbearing`: she steps backwards with the braced leg (about second 9).

**Batch A still to make (5):** `acl_graft`, `graft_healing`, `acl_care`, `brace`, `blood_clots`.
Their start and end stills are ready in the Flow project.

**Hidden at the doctor's request (25 Dec 2026):** the old `p3_5` and `p6_4` clips showed the exercise
wrongly and were deleted. The app shows their stills until correct clips are added.

## Budget (Flow clips only; the current plan does not use these credits)

| Batch | Clips | Credits |
|---|---|---|
| A: anatomy, before surgery, weeks 0-6, care | 34 | 1,020 |
| B: weeks 6-12, months 3-5 | 15 | 450 |
| C: return to sport, long term | 13 | 390 |
| **Total, with no retakes** | **62** | **1,860** |

AI Pro is listed as 1,000 credits a month plus 50 a day. Allow for retakes: roughly
batch A in the first month, B and C in the second.

## Text to add to every prompt

**Exercise and care clips**

> Photorealistic, same woman as the reference image: Thai, about 30, black ponytail, teal
> T-shirt, charcoal shorts, grey trainers. Same bright physiotherapy room, soft daylight.
> Locked camera, no cuts, no zoom. Slow, controlled, anatomically correct movement at a
> real patient's pace. The whole operated leg stays in frame. Starts and ends in the same
> position so that it loops. One continuous 10-second shot. No text, no logos, no
> on-screen graphics, no speech.

**Anatomy clips**

> Photorealistic 3D medical visualisation of a right adult human knee, accurate anatomy,
> realistic bone, cartilage and ligament texture, clean pale blue-grey background, soft studio
> light, slow smooth camera, no cuts. No text, no labels, no blood, no gore. 10 seconds.

## Step 1: new stills (Nano Banana, attach `images/p2_3.jpg` as the character)

These contradict the app's own text or do not match the set. Make them first, since they
become start frames. Portrait 4:5 (720x900), except the first four (900x672, landscape).

| File | Problem now | New picture |
|---|---|---|
| `acl_anatomy` | Flat cartoon | Photorealistic front view of a flexed right knee, kneecap removed: femur, tibia, fibula on the outer side, both menisci, intact PCL behind, ACL torn through its middle |
| `acl_care` | Cartoon, different person (a man) | Three panels, same woman: heel propped on a towel; walking unaided; jogging |
| `acl_graft` (new) | - | Same knee, a tendon graft in place of the ACL, running from a tunnel in the femur to a tunnel in the tibia |
| `graft_healing` (new) | - | Close view of the graft with fine new blood vessels growing over its surface |
| `pre_1`, `p1_2` | Towel under the knee; text says press the knee flat | Lying on back, leg flat on the couch, **nothing under the knee**, thigh tightened |
| `p1_3` | Towel under knee and calf | Leg straight, small towel under the **heel only**, foot pointing up |
| `blood_clots` | Cushion under the knee | Sitting, leg straight, heel supported, nothing under the knee, pumping the ankle |
| `brace` | Hands on the hinge; text says do not change it | Checking the skin beside a strap, hands **away from the hinge** |
| `meniscus_repair` | Squatting, beside advice not to | Sitting with the braced knee only slightly bent, crutches beside the chair |
| `p6_2` | Looks like sitting down on a bench | Clear single-leg squat, other foot off the floor, no bench |

## Step 2: animations

Prompt = the movement below + the matching text block above.

### Batch A

| File | | Movement |
|---|---|---|
| `acl_anatomy` | L | Slow orbit around an intact knee; the shin twists under the thigh bone and the ACL tears through its middle; hold on the torn ligament |
| `acl_graft` | L | The torn ACL fades; a tendon graft slides through the bone tunnels and becomes taut where the ACL was; the knee bends gently and the graft holds |
| `graft_healing` | L | Time-lapse: the pale graft gains fine blood vessels and gradually takes on the look of a natural ligament |
| `acl_care` | L | Same woman, three gentle dissolves: heel prop, walking unaided, easy jog (the only clip with scene changes) |
| `pre_1` | L | Leg flat, nothing under the knee. Thigh tightens, kneecap slides up, back of knee presses down; hold 5 seconds; relax |
| `pre_2` | L | Heel on a rolled towel, nothing under the knee; the knee slowly settles straight |
| `pre_3` | L | Lying on back, heel slides toward the buttock, pauses, slides out to fully straight. **The heel stays touching the mat the whole time, in and out; the foot never lifts** |
| `pre_4` | L | Other knee bent. Operated knee locked straight, leg lifts a hand's width to the height of the other knee, holds, lowers slowly |
| `pre_5` | | Walks across the frame with short, even, symmetrical steps, no limp (does not loop) |
| `pre_6` | | Walks toward camera with two crutches: crutches and operated leg together, then the good leg |
| `p1_1` | L | Heel on towel, nothing under the knee; knee relaxes down to straight; thigh stays loose |
| `p1_2` | L | As `pre_1`, with a small knee dressing |
| `p1_3` | L | Foot points away, then pulls up toward the shin, four slow repetitions; knee stays still and straight |
| `p1_4` | L | Heel slides to a gentle bend, no more than 90 degrees, then fully straight. **The heel never leaves the couch** |
| `p1_5` | L | Hinged brace on. Knee locked straight with no sag, leg lifts to the height of the other knee, holds, lowers |
| `p1_6` | L | Knee straight and relaxed. Her own fingertips glide the kneecap up, down, then side to side, small movements |
| `p1_7` | | Two crutches and brace; even steps, heel lands with the knee fully straight |
| `p1_8` | L | Lying, ice pack wrapped in a cloth on the knee, leg raised above heart level; calm breathing, foot moves gently |
| `p2_1` | L | Face down, lower legs off the end of the couch; gravity slowly straightens the knee |
| `p2_2` | | High seat, smooth pedalling, no resistance; knee almost straight at the bottom |
| `p2_3` | | Hand on counter; shallow squat to 60 degrees at most, equal weight, knees over toes; up; repeat |
| `p2_4` | | Band behind the knee pulling forward; knee slightly bent, then presses back to straight; repeat |
| `p2_5` | | Steps up slowly onto a low step, stands tall, lowers with control; knee never falls inward |
| `p2_6` | | Hand on counter; **both heels clearly leave the floor**, hold at the top, lower slowly; repeat |
| `p2_7` | | Two-leg stance, then lifts one foot and balances on the operated leg, fingertips near the counter |
| `p2_8` | L | Face down, light ankle weight; heel curls toward the buttock to 90 degrees, lowers slowly |
| `heel_prop` | L | Places a rolled towel under the heel, takes hands away, knee settles straight, nothing under it |
| `crutches_weightbearing` | | Side view, crutches and brace, even unhurried steps |
| `brace` | L | Slides a finger under a strap to check the skin, looks, smooths the strap down; never touches the hinge |
| `swelling_ice` | L | Lays a cloth on the knee, places an ice pack on it, leans back with the leg raised |
| `showering` | L | Sitting on a shower chair, dressed, pulls a waterproof cover up over the knee and seals the top |
| `positioning_sleep` | L | In bed, moves a pillow from under the knee to under the heel, lies back, knee straight |
| `blood_clots` | L | Ankle pumps, then stands up and takes a few steps with crutches (does not loop) |
| `meniscus_repair` | L | Sitting, knee gently bends to well under 90 degrees and stops, then straightens |

### Batch B

**All 15 clips are made** (Google Vids, 1 Jan 2027, 4 retakes). `p3_3`, `p3_4`, `p3_6` and `p4_7` use
only the correct part of the take, slowed and played there and back. `p4_1` joins two takes.

Start pictures (`start/`) and prompts (`prompts/`) are ready for all 15. Each start picture is the
app picture with 380 px of wall or sky added on top, so crop finished clips with
`crop=720:900:0:380` to match the app picture. In `p3_4` use only the part between 90 and about
45 degrees: the start picture looks straighter than the 40-degree limit.

| File | | Movement |
|---|---|---|
| `p3_1` | L | Presses with the operated leg alone, stops just short of locked straight, returns slowly |
| `p3_2` | | Split stance, lowers straight down, front knee over foot, rises |
| `p3_3` | | Stands on the operated leg on a step, other heel lowers slowly to tap the floor, returns; hips level |
| `p3_4` | L | Knee extension machine from 90 to 40 degrees only; **stops well before straight**; returns |
| `p3_5` | L | **Both heels on top of a bench**; hips lift to a straight line, hold, lower |
| `p3_6` | | Hand on rail, rises on one leg to full height, lowers slowly |
| `p3_7` | | Balances on the operated leg while catching and returning a soft ball |
| `p3_8` | | Smooth elliptical stride at an easy pace |
| `p4_1` | | Flat path outdoors: walks, then eases into a slow jog (does not loop) |
| `p4_2` | | Steady straight-line running, quiet feet |
| `p4_3` | | Small two-foot jump, soft landing with hips and knees bent, knees over feet, hold |
| `p4_4` | | Single-leg hop forward, lands softly, holds 3 seconds with no wobble |
| `p4_5` | | Controlled squat with a weight at the chest, thighs to parallel at most |
| `p4_6` | | Runs, then slows with several short steps to a balanced stop |
| `p4_7` | L | Ankles held; body in **one straight line from knee to head, hips not bending**; lowers slowly, catches with the hands |

### Batch C

**All clips are made** (Google Vids, 1 Jan 2027, 2 retakes; about 170 of 500 seconds left).

Start pictures and prompts are ready for 12 of these, made the same way as batch B. `p6_4` reuses
the `p4_7` clip and, since 1 Jan 2027, its picture: the old one showed bent hips, which is the mistake
to avoid in this exercise. The `p3_4` picture is now a frame from its clip (at 2 s), because the old one
showed the knee nearly straight, past the 40 degree limit.
Google Vids showed 500 seconds left on 1 Jan 2027 at 15:39 (Bangkok), so use Vids for both batches.

| File | | Movement |
|---|---|---|
| `p5_1` | | Three repeated low jumps with quiet, controlled landings |
| `p5_2` | | Sprint acceleration on a track, straight line |
| `p5_3` | | Wide planned turn around a cone, low hips, knee over foot |
| `p5_4` | | Reacts to a pointing partner and shuffles left or right |
| `p5_5` | | Basketball dribbling drill, alone, moderate pace |
| `p5_6` | | Passes a football with team-mates, well spaced, no contact |
| `p5_7` | | Full training play beside a team-mate, controlled |
| `p6_1` | | Trap-bar deadlift, flat back, slow |
| `p6_2` | | Single-leg squat, hips level, knee over foot, other foot off the floor |
| `p6_3` | | Steps off a low box, soft two-foot landing, knees not falling inward |
| `p6_4` | L | As `p4_7` |
| `p6_5` | | Group warm-up: walking lunges, then high knees |
| `p6_6` | | Interval running on a track |

Stills are enough for `pre_7`, `before_surgery`, `wound_care`, `driving_activity`,
`smoking_nicotine` and `followup_visits`.

## Step 3: put the files in the app

Name each download after its shot (`p2_3.mp4`, `brace.jpg`) in one folder, then:

    bash media-kit/import.sh ~/Downloads/acl-new

It checks names and length, removes sound, compresses, and overwrites the old file of
the same name in `videos/` or `images/`. Commit on a branch, never on `main`; the doctor
watches every clip in the preview before merging.

The "About Your ACL Injury" card plays `acl_anatomy`, `acl_graft`, `graft_healing` and `acl_care`.
