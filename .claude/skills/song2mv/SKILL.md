---
name: song2mv
description: Make a beat-synced music video or lyric video for a song, drawn in code — lyric and beat timing, scene design, 16:9 and 9:16 renders, objective checks, fixes. Also for synced lyrics only (LRC, SRT, word-timed JSON) or a song's beat grid. Use when the user asks for a music video, lyric video, visualizer, karaoke video, Shorts/Reels clip, LRC/SRT or beat timing for a song file.
---

# Music video from a song (song2mv)

You turn one audio file into a music video whose every frame is code (React/SVG in Remotion), synced to the song's
beat and lyrics. `song2mv` has the tools; this file is the order to use them in and what to watch for.

The loop is: **timing → reading the lyrics → scene design → render → check → fix**. You cannot hear the song, so
every judgement that needs ears goes to the user as a short clip or click track that makes it a ten-second check.

**Before you deliver, check that the video went through these steps.** Each one missing showed in a trial video:

1. Ear-check clips for the lines `sync` flags, sent to the user (step 1).
2. A lyric map with something happening on the key word of each line (step 3).
3. Two or three concept stills, one chosen (step 3).
4. A beat sheet with a rough storyboard, and the hero's design sheet with its head turns drawn as views of their own,
   shown to the user before the build (step 3).
5. Characters with an age and its proportions, and a continuity table (step 3).
6. Every piece in a gallery at 1:1, and every touch between characters in a fit tile, fixed before the scenes
   (step 4).
7. `check` passing on the whole song (step 5).
8. A review by fresh eyes at the quality level below, appeal included, with no high- or medium-severity finding left
   (steps 5 and 6).

**The quality level sets how many agents draw and how many review: high, unless the user asks for another** (step
0). Every level runs the steps above. Of 117 findings that reviewers recorded in two videos after every check had
passed, 54 % were framing (faces cut by the frame), 46 % continuity (props, clothes, time of day), 44 % bodies (hands,
arms, poses), 22 % motion (snaps), 18 % text and 9:16 and 15 % story (a line's picture missing); one finding can count
in several. A second round, after the fixes and a redesign of one character, found about 60 more.

| | medium | high | max |
| --- | --- | --- | --- |
| For | a draft only the user watches | a video to post | a release, a client |
| Concepts (step 3) | two stills | three stills | three stills |
| Pieces (step 4) | you draw them | one painter per group, then a fresh reviewer on the galleries and fit tiles | as high |
| Sections (step 4) | you, a section at a time | three or four builders, each a stretch of sections | as high |
| Review (step 5) | one reviewer per two minutes of video | one per minute or two, one for the characters, one per short | as high, and in the first round one per lens over the whole video |
| Rounds | one | two: a new reviewer on every changed stretch | as high, and a third when the second round found a high-severity finding |

The seven lenses (`briefs/review.md`) are **bodies**, **framing**, **continuity**, **motion**, **story**, **appeal**
and **text and 9:16**. In one video the lens reviewers cost 5 % of the run, and half of their 26 high- and
medium-severity findings were in no other report; whether a lens finds more than a reviewer with every lens is not
measured. Appeal came later, from a cartoon video that passed `check` 10/10 after four review rounds and about 150
fixes and that the user rejected on first viewing: its hero was not cute, its head turns looked broken and its story
was dull, and no lens had asked whether a viewer would be bored. In its remake's first round, with appeal in every
reviewer's brief, the verdict was that the key moments landed small, and 5 of the 11 high-severity findings were such
moments (step 3).

**The model matters more than the level.** On one song judged blind, Sonnet 5.5 left 7.6 high- and medium-severity
findings per minute at medium and 5.3 at max; Opus 5.5 at high, with a third pass for high-severity findings, left
1.3, and its reviewers rated most of what they found low. Run every agent on the strongest model you have; with only a
weaker one, pick max. If you must mix, give painters and reviewers the strongest: the painters' pieces cause most pose
faults, and a weak reviewer catches less. Mixed that way at max (Sonnet builders, Opus painters and reviewers), the
same song left 2.8 and cost more than either model alone.
Story and characters are where a weaker model fails first: a video another user made end to end with a cheaper model,
concept and characters included, came back as "the story is dull and the characters look horrible". It illustrated
the lyrics line by line instead of planning a story, and drew the cast itself. If a weaker model must take part, keep
the concept, the song's rule and the storyboard (step 3) and every character piece with the strongest model, or reuse
finished characters from an earlier video, and give the weaker one only the assembly of boards the user approved. The
cheapest saving that keeps quality is to draw fewer new characters and scenes, not to switch models.

**Tokens.** Every agent is a fresh context that reads its brief, the map and the pieces, so the agent count drives
the cost. One user switched a remake from max to high, with Opus for every agent, partway through to save tokens. That
run had 5 painters, one fresh reviewer of their galleries and fit tiles, 4 builders, 6 reviewers in round one (three
stretches, the characters, two shorts) and 4 in round two, each checking the fixes and looking anew; round two still
found 7 high-severity findings, all fixed before delivery.
An agent pays for its whole context on every call, since each tool call reads the conversation so far again. In one
3D video the section builders ended at 280–370k tokens of context (scene scripts of 700–900 lines, a shared notes
file of 760, review images, render logs), so the check, fix and render-again loop at the end of each run cost the
most: one builder of 46–65 calls took an estimated 1–1.5 % of the user's weekly limit, five builders 6 %, three
fixers 2 %, the storyboard's agent 1 %. The lead's own context, 260k tokens, was read again each time an agent's report woke it.
Keep contexts small: a notes file per section rather than one for all, the part of a script an agent needs rather
than all of it, crops rather than whole sheets, and a fresh agent with a narrow brief for a round of fixes rather
than a builder resumed with everything it read. Waiting on a render costs no tokens, and where renders share one GPU,
more agents only queue for it.

**Checkpoints don't block.** At each one, show the user what you have, with your pick and the reason in one line,
and keep going; they can redirect you at any time. Decide timing by measurement, send the ear-check clips anyway and
list the spots nobody has heard when you deliver. Wait only for what you can neither measure nor recommend: the
song's rights, or a lyric only the user knows. One more is worth an answer when the user is there to give it: the
hero's design sheet and the storyboard, before builders start (step 3). A "no" there costs a sheet; after the build it
cost one video everything but its timing. On a run the user left alone, carry on and lead the delivery with them.

### Production quality contract

**The agent owns defect discovery.** Ask the user about taste, meaning and important choices; first find and repair
production defects yourself. The aim is a strong first delivery through internal iterations, not a promise that
one generation or render will be perfect. Preserve accepted design choices while fixing faults.

Before scene work, add the following rows to the existing `<work>/map.md`; link asset definitions in
`<work>/ASSETS.md`. This is production planning, not a new CLI schema. For each applicable row record the rule,
the hardest song interval that exercises it, its builder, and later the rendered evidence and review result.
Mark an inapplicable row with a reason, not a silent pass. Copy relevant rows into each worker's brief.

| Area | Establish before building | Verify in the rendered video |
|---|---|---|
| Identity | Stable cast IDs, reference version, silhouette, proportions, limb types/counts, palette and defining accessories; list allowed variants. | The same actor remains recognisable across angles, poses and cuts. Light may change appearance; unexplained redesigns or cast substitutions may not. |
| Object state | For each important prop: identity, count, owner, location and whether worn, held, stored or released. Specify before, transition and after. | Exchanges and changes have readable causes. No duplicate ownership, in-place recolouring or unexplained disappearance. A deliberate transformation or time jump needs a visible cue and consistent resulting state. |
| Contact and depth | Grip/support anchors, ground plane, and front/interior/back layers where objects overlap; intended limb anatomy. | Hands or other grasping parts meet the prop; bodies remain outside containers unless entry is intended. Straps attach, feet plant, and overlaps stay plausible throughout the movement. |
| Motion and space | Intended travel direction/distance, body action, response and settling; which landmarks and background layers reveal travel. | A walk or journey progresses through space; in-place motion is intentional. Camera drift, particles or animated texture alone do not prove locomotion or acting. Quiet holds remain allowed. |
| Composition and text | Actual output aspect ratios, face/action safe areas, caption treatment and a screen-space overlay separate from world transforms. | Faces, actions and text remain legible at viewing size. Caption changes do not move the scene or reflow its framing. Any plate or gradient belongs to the art direction and stays stable, without pumping or seams. |
| Finish | Material boundaries, clipping rules, lighting, texture behaviour and shared accent colours. | Highlights stay on their surfaces; outlines, masks and intersections are clean at 1:1. No unexplained flicker, texture swimming or colour jumps. |

**Build one moving proof before multiplying scenes.** On a new video, not only after complaints, choose a
representative 10–20 s interval that exercises the hardest applicable rows: a contact or exchange, a state change,
travel, a cut or a caption change. Add a separate short test only when an important risk is absent from that
interval. Use the actual shared assets, camera and caption treatment. Review the continuous motion at normal
speed and the before/contact/release/after frames at full size. Stills alone cannot pass a temporal check.
Fix shared defects before section builders reuse the assets. This is an internal quality gate, not a new user
approval gate; continue within the requested scope.

**Isolate head turns before reusing a character.** Hold the camera, body and expression still. Turn the head
through the front view in both directions. Track asymmetric landmarks such as a hair part or an accessory.
They must keep their anatomical side and follow the same head volume. Mirroring the whole head when yaw changes
sign creates a discontinuity, even when each still looks plausible. Inspect consecutive frames across the front
view, then watch the turn at normal speed. A repaired discontinuity does not establish acceptable facial acting.
Keep each anatomical eye consistent across the authored views. The near eye must remain the near eye as the
far eye passes behind the silhouette. Fading an eye or spectacle ring over a cheek can create a ghost image.
Check intermediate angles as well as the front, quarter and profile drawings.

**A cartoon head turns through drawn views, not by sliding its face.** One hero's face was a decal slid across a
fixed ball as the head turned: at a quarter turn the far eye was a black sliver with a brow on the outline, at half
a turn the beak lay flat on the cheek, at a full turn the back of the head was an empty ball and the comb grew two
more points, and at the front a front face sat on a three-quarter body. Four review rounds passed it; the user named
it among the three reasons they rejected the video. The remake drew five views, front and three-quarter and profile
each way, each whole for itself on one body outline, and the turn snaps through every view in between, 2–3 frames
each, 0.2–0.3 s in all: no sliver, no flattened feature. Never skip a view: a snap from three-quarter left to
three-quarter right in one frame flipped the screen direction, and the hero read as walking back the way he came.
Tell reviewers the snap is the design, and to report a slide, a sliver or a skipped view.

**Make consistency structural.** Use one shared asset definition for each identity and one time-derived state
function for each important interaction, rather than independent per-shot switches. Represent mutually exclusive
states explicitly, derive the visible prop and its attachment from that state, and share the boundary state with
adjacent sections. Keep contact anchors and occlusion layers in the shared piece. For example, an invented scarf
exchange can progress from worn, to held, to stored; changing its colour on the wearer's neck is not an exchange.
These are states computed from `T`, not mutable playback state. Add a narrow assertion or reproducible test where
the scene exposes a concrete invariant, such as one owner or the same state in a segment render and full render.
Accurate grip coordinates do not prove a grasp. Inspect the palm, thumb, fingers and object overlap in the export.
Do not build a new generic validator merely to turn aesthetic judgement into a number.

**Pose contact by where the hands must be, and let the render measure it.** A hug, a carry or a child lifted is two
figures touching, and `check` sees none of its faults. In one family video the user rejected the hugs three times,
each time for a fault the previous fix brought: a gap between the two bodies; then a child's arms drawn longer than
her rig (its arm scale raised to 1.7–1.9 so her hands could meet behind a neck); then a close-up drawn apart from the
standing rig at other proportions. Its painters spent 100 to 180 render-and-look calls each setting joints by hand.
Pose every hand that touches another figure with `arm(shoulder, target, upper, lower, toward, { holds: true, who, T })`,
the target a point of the other figure brought into this one's drawing with `toLocal(toStage(point, other), me)`,
and the rig's own bone lengths: never raise an arm scale or a bone length until the hand arrives. Out of reach, the
hand stops short and `arm()` says by how much (`out of reach by N px`): move the bodies instead (the adult kneels or
sits lower, the child comes closer or is lifted) or aim the hand where it reaches (a shoulder, the upper back), as
the kit gallery's two hug tiles show. Mark the figures so a video render measures what was drawn: `data-figure` on
each figure's layers, `data-part` on its parts, `limbMarks()` on each limb, `data-touch="WHO: PART"` on each hand or
torso that must touch (the part touched may be an unpainted circle at an anchor) and `data-view="close-up"` on a
close-up drawn apart from the standing rig. The render then prints `limb:` (a bone longer than its rig), `contact:`
(drawn apart, by how many px) and `proportions:` (a close-up's part off the standing rig's for its head) lines beside
the `arm:` and `face:` ones, and a test tile wrapped in `<ShowFaults>` writes them on a still. The proportions check
compares drawings on one page: draw the close-up beside the standing rig in a test tile. Clear these faults before
scenes are built on the piece (`briefs/assets.md`, rule 6).

**Review the artifact, then repair the cause.** Give a fresh reviewer the render path/version, reference, quality
rows and time range. The reviewer reports observations with song times and crops, not just a score or approval.
Inspect every shot and section seam; separately watch travel, exchanges and caption transitions in motion. A
coarse contact sheet can miss a one-frame swap. Trace repeated defects to the shared state, anchor, mask or layer
that first caused them, fix it there, and inspect all affected occurrences plus neighbouring cuts. Keep one
findings list in the existing work review folder: time, observation, severity, evidence, fix owner, fix and
recheck evidence. Uninspected footage is **unverified**, not passed. If a render changes, identify what the earlier
review no longer covers. Before delivery, review the complete final export; recheck changed intervals at full
size and regenerate whole-export sheets/checks. Only add findings after inspecting actual frames or motion.
If normal-speed viewing is unavailable, keep temporal quality unverified and deliver the artifact as a draft.
Do not promote a frame-review pass, custom numerical checks or a preferred still into production readiness.
When the user rejects an export, update its readiness and open findings in the existing work records.
Keep earlier checks as historical evidence, not a current approval.

This contract generalises user-reported defects from an animated character journey: weak travel, abrupt prop
and cast changes, inconsistent appendages, incorrect container overlap, protruding detail and distracting caption
backgrounds. The treatment above is a proposed prevention workflow, not evidence that those defects are already
fixed in a new video. It follows the principles of encoding repeatable lessons in structure, checking the real
artifact and fixing the first cause; it requires no external skill installation.

## 0. Before anything

- **Rights.** Ask whose song it is and whether the user may publish a video of it (AI music services' plan terms
  count). Never copy the song, its lyrics or renders into a repository; everything song-specific lives in the work
  folder (`song2mv-work/<song>/`).
- **Setup**, once: `uv tool install --python 3.13 "song2mv[sync]"` (faster-whisper has no Python 3.15
  wheels). Needs ffmpeg; `render` needs Node 18+ and installs Remotion
  and a headless Chrome (~700 MB) on its first run.
- **What they want**: full 16:9 video, 9:16 short(s), LRC/SRT only, or all. Title text. Mood or references. If you
  make the song too (Suno and the like), name a BPM in the style prompt: it tends to give a steady tempo. If the song
  is about real people (a family, a couple), ask whether they would share a photo or a short clip: one user's family
  photo and a clip of their toddler running gave the characters their hair and clothes and the run into the reunion,
  and made the video theirs. Take the look and the movement in the video's own style, not a portrait, and leave the
  files where the user put them: never in a repository or anything published. Show only what the lyrics name or the
  user says really happens, and ask for more when a scene sits still: in one family video the hugs held still under
  that rule until the user called them static and, asked what they really do, named rocking and back pats both ways,
  then added a spin and a lift they had not ticked, and later corrected a grip (two fingers, not one). A
  multiple-choice answer is not the full list: keep asking as the scenes come up.
- **The quality level** (the table at the top): high, unless the user asks for another. Say which with the concepts;
  don't wait for an answer.

## 1. Timing

```bash
song2mv sync <audio> --lyrics <lyrics.txt> --language <code> --title "<title>" --json   # run in the background; minutes
```

A Suno download also carries timed lines, a subtitle track (`ffmpeg -i song.m4a -map 0:s:0 suno.srt`): on two songs
they agreed with `sync`'s line starts to a median 0.07 s and 0.32 s and were 1.3–2.8 s apart on three lines, where
the whisper runs sided with `sync` twice. Read them as a second opinion on `check_by_ear`, not as the timing.
Sync and render from Suno's WAV download: its default M4A (Opus audio) failed at the beat-grid step in one run.

`--lyrics` is optional when the audio has a lyrics tag (Suno writes one). If you also have a lyric sheet, pass it:
where it and the tag differ, `warnings` names the lines and says which of the two the whisper runs support there (for
one song the sheet was right, for another the tag). `off_sheet` lists stretches where the runs agree on words that no
line matched: chants, ad-libs, changed lines, a repeat the sheet has once, or a line of the sheet placed elsewhere
(its words are on the sheet; that line is then usually on `check_by_ear`). Sync again with a sheet that matches what
the runs heard (`<work>/asr/run*.json` has every word), and put the stretches you add into the user's ear check. A
chant without words to read ("oh, oh, oh") may stay off the sheet and the captions when the song map gives its stretch
an event of its own (a break, step 3). Read the progress log and the JSON:

- **Section parsing** (`── [Chorus] → ch1 (hot)`): are the kinds right? A section named calm (a bridge, an outro)
  that is about as loud as the verses becomes `mid`, and `warnings` says so. Fix with `section_kinds` in `song.json`.
  Lines in `( )` were skipped as stage directions unless their section is in `keep_parenthesized_in`. A `/` or `–`
  between words stays in the line's `text`, where a scene can split on it, but is not a word: it has no time and is
  left out of the captions, `song.lrc` and `song.srt`. A sheet without `[Section]` lines gets sections proposed from
  its repeated lines, listed in `warnings` and written to `<work>/lyrics.sections.txt`: if one is wrong, edit that file
  and sync again with `--lyrics` pointing to it.
- **`◀ no run found this line` / `◀ only run [k]` / `◀ runs disagree`**: weak spots. More runs help
  (`--runs 5`, finished runs are reused). A bigger model (`--model medium`) helps more but is slower.
  `◀ back in lyric order (was at T)`: the merged runs had put the line on another copy of its words, so it was
  merged again from the runs that kept the sheet's order; check it by ear.
- **Tempo line** (`→ 90.00 BPM ... 53% of lyric line gaps are whole bars`): if the fit is low or a close runner-up
  exists, say so. **Bar start** (`beat % 4 == 3`): a guess from the kick drum.
- **Grid fit** (`grid fit, 4-bar windows …: off 3:02–4:10 (shift, 90 BPM)`, and a warning per stretch): the song
  leaves the grid's one tempo there, and `grid.json` lists it under `off_grid`. AI-made songs can drift in tempo;
  `sync` follows the drift with a beat map (`beat map: … beats` in the log, `beats` in `grid.json`), and words,
  `grid.pulse`, `grid.bar` and the clicks follow it. Without a map (`no beat map`), words there are not snapped, and
  motion driven by `grid.pulse` or `grid.bar` will miss the music there: drive those stretches by line and word
  times instead. Put a click track over the start of the stretch. A warning that the grid does not fit the whole
  song names a `--bpm` to try; `the tempo pick is uncertain` names the tempo the onsets prefer.
- **Swing** (`swing: the hats put the 2nd and 4th 16th notes … at 0.325 and 0.829`, `swing` in `grid.json`): words
  and `grid.snap(t)` sit on those swung 16ths; let the user hear the word ticks of `click --words` over a dense verse.
- **`check_by_ear`** in the JSON: lines filled by re-listening (`reprompt`), estimated, placed by only one whisper
  run, out of the lyric sheet's order (a repeated line on another copy of its words), with a word no run timed
  between words far apart (the log names the word: `◀ no run timed "…"`; the words around it may be off too), or
  spread over far more time than they are sung in (`◀ … spread out: …` in the log: usually split between two copies
  of a repeat the sheet has once; look for an `off_sheet` stretch or a tag warning next to it), with three words at
  almost one time or two that another copy of the line has apart (`◀ … stacked: …`), with runs that disagree by more
  than 0.7 s (`◀ runs disagree by …`; the log flags it from 0.4 s, and below 0.7 s such lines mostly start on time) or
  on a word (`◀ no run times "…" near …`), or heard alike by the runs but not as written while another copy of it is
  (a warning `… is heard as "…"`: Suno changed that repeat, or whisper misheard it the same way in every run, which
  is what every such warning on the JamendoLyrics benchmark was; put the line into the user's ear check with both
  versions, as written and as heard, and change the sheet only after the user confirms). Most likely wrong. A warning
  "heard N times" names the other times a re-heard line was heard: make the click track cover them all.
- **Copies of a repeated line** (a chorus line, the hook) are sung alike, so the gaps between their words in
  `lyrics.json` match. A copy whose gaps differ from the others' by a second or more is likely wrong, also when
  `check_by_ear` does not list it. Look such a copy up in `<work>/asr/run*.json` (every word with its start `s` and end
  `e`) and pin it with `manual`. A whisper word longer than 4 s gives `sync` no time: whisper runs a word on over the
  pause after it, and one such word once put a chorus line's last word 1.7 s late.

Then make the ear check cheap for the user:

```bash
song2mv click <work> --from <chorus start - 4> --to <+12> --words      # → <work>/click-<from>-<to>.wav
```

Send it with the question: do the clicks sit on the drums, is the high click on the "one", do the word ticks land on
the syllables? Meanwhile decide by measurement: where the whisper runs agree, the grid fit, a repeated section's
timing. Fix with `"bpm"`, `"downbeat_mod4"` and `"manual": {"<line id>": [word start times]}` in `<work>/song.json`,
then `song2mv sync <work>/song.json` (only cheap steps rerun). Shouts and chants nearly always need a few `manual`
values. A pin only constrains: re-heard lines around it keep their times while they still fit between the pins, so
pin only the lines that are wrong; a re-heard line a pin contradicts is heard again and stays on `check_by_ear`.

Outputs in `<work>/`: `grid.json`, `lyrics.json`, `mv.json` (the template's input), `song.lrc`, `song.words.lrc`,
`song.srt`, `music.json` (loudness and section boundaries). If the user only wanted subtitles, you are done here.

## 2. Baseline render

```bash
song2mv render <work>/mv.json --from <a hot section start - 6> --to <+10> --aspect both
song2mv render <work>/mv.json --still <time> --aspect both          # PNGs you can look at
```

Look at the stills yourself. This plain lyric video is the floor: captions in time, sections coloured by energy,
choruses big. Show it to the user early — sometimes it is all they need.

## 3. Lyrics, concept, then the song map

**Read the lyrics first, line by line,** into `<work>/lyrics-map.md`: a row per line id from `mv.json`, with the line
(its key word in bold), what it does (a device, or "says it"), the picture on the key word and any text. Most lines
just say something. The lines that do something (a pun, a metaphor, a parody) are the jokes and images the song is
made of, and drawing their nouns misses them. One trial's first take gave each line a prop for its nouns: 6 of its 17
wordplay lines never reached the screen, 4 showed one of their two meanings, and its on-screen tags read out what the
picture already showed. The user's first note was that the jokes were missing. For each line that does something,
write the device, the picture and the text it needs:

| The line … | Show |
|---|---|
| makes a metaphor or simile ("my heart's a stereo") | its image (a heart-shaped boombox), not the singer saying it |
| means two things (a pun, a double meaning) | both meanings, one turning into the other |
| sounds like another word ("I knead you") | the other word's picture (hands in dough) and both words as text, "knead → need": a picture cannot show that two words sound alike |
| bends a famous line (a parody, a quote) | the famous image, then the twist |
| names a person, brand or work | what the song uses the name for (its sound, its trait), never the real person |
| lists or rhymes several things | one picture per word, each on its word |
| comes back (a callback, the hook again) | the earlier picture, changed |

A line you would rather not draw (a slur, a sexual line) gets the harmless reading the song itself offers, such as
the word its rhyme turns it into, or a censor gag; never nothing, since a skipped punchline reads as a video that
missed the joke. On-screen text names the twist ("knead → need"), not what the picture shows. Choose the concept with
the map in hand: a song with a device in every other line needs a frame where a new picture per line fits (a TV
show's screen, a comic strip, a quiz), not one long scene. Show the user the lines you found doing something, with
your reading of each, and carry on: a slang word or an in-joke you misread costs a row of the map now and a scene
later.

Every song gets its own look. One kit or template applied to every song makes every video look alike, so the look is
decided before you touch the kit.

**Propose two or three concepts and pick one.** They must differ in more than colour: a different art style and a
different central image. For each, write:

- **Idea:** one line, the image that carries the song, taken from its lyrics and mood.
- **Art style:** what fits this song, not what is quickest to build. Some options:
  - flat illustration (the kit's own style);
  - paper cut-out with drop shadows (the kit has a style pack for it);
  - line art: ink on paper, chalk on a blackboard, a blueprint or neon tubes on brick (the kit has a style pack for
    all four, which traces any drawing, kit pieces included);
  - pixel art (the kit has a style pack for it too);
  - toon: an ink outline round each character and prop, shading from a lit side and a shine on round forms (the kit
    has a style pack for it, which outlines kit pieces as they are);
  - cel-shaded anime: a character's head or bust with a swept fringe, rim lights and big eyes under neon (the kit has
    a style pack for it, `anime`, with a front and a three-quarter view);
  - watercolour washes over a pencil drawing (the kit has a style pack for it, which paints kit pieces as they are),
    or collage;
  - an isometric miniature;
  - kinetic typography only;
  - 3D rendered by code outside the template (Blender's Python, another engine) and played under its captions
    (step 4, "Frames rendered elsewhere"): light and depth no SVG gives, at hours of rendering for each draft;
  - over any of these, an old film, a VHS tape or a halftone print (the kit's `finish` pack).
- **Palette, texture and typeface.** The typeface is part of the look: rather than a system font, use an OFL font
  file imported from `src/` (`song2mv render` ignores `public/`) and loaded with the kit's `loadFont` at the top of a
  module: `import lilita from "../fonts/LilitaOne-Regular.ttf"` and `export const DISPLAY = loadFont("Lilita One",
  lilita)` give `fontFamily` its value, and every frame waits for the file. Name the family in `theme.font` to set the
  captions in it; the module loads only if a scene file imports it (one that nothing imported left captions in a serif). Not a `delayRender()` of your own at the top of a module: Remotion drops its handle, and the timer
  left behind failed one full render and stalled the next.
- **Main character or motif,** and how it changes over the song.
- **First chorus:** how it hits, the song's biggest moment.

**What the user judged fun.** Four new-user runs were ranked by fun, not by the checks. Two judged fun did all of
these; the one judged less fun did none of the first three and saved minutes with a plainer concept (27 against 40 and
43): don't buy minutes that way. The latest, made from this list and the lyric map without any earlier run's clips or
notes, was judged more fun than the run before it on the same song ("both good, the newer one more to my taste"): a
device on the key word of 32 of its 33 lines and five kinds of shot (a telestrator, a photo finish, a jumbotron
replay, a press conference, a thermal camera), though only its cat's face was in view.

1. **Something happens on the key word of each line,** not a picture of the line's noun: a paw pushes the mug off the
   desk on "three", a telestrator draws the play as it is rapped. The lyric map says which word and what.
2. **Reactions.** Cut from the act to someone reacting: a crowd, an old man yelling, a mug sweating. Props with faces
   are cheap extra reactors. Make the take big: eyes wide, mouth dropped open, a squash-and-stretch jolt over three
   frames, looking at the cause. A hero's open-mouthed stare at the news was flagged as too mild in two rounds.
3. **A viewpoint that shows faces.** Top-down or far wide shots hide the acting: the dull run's toy-town view turned
   its people into dots.
4. **A frame that turns the everyday into an event:** a sports broadcast, a heist, a nature film, a period cartoon, a
   TV show. It brings its own overlays, sound words and title cards.
5. **Change the kind of shot, not just its zoom:** a diagram, a side view, a close-up, a new world for a punchline.

**A picture per line is not a story.** One cartoon video drew each line as its own picture, 66 shots of about 2.4 s,
passed `check` 10/10 after four review rounds and about 150 fixes, and the user rejected it as dull. What they and
the lead found: few scenes played out with a cause and a reaction; the line the song is named after had no moment of
its own; the rival never did anything; one chorus was a party over lines of despair; each chorus kept one set at one
distance; 7–10 gags needed small text read in two seconds; about 60 % of the frames were night or interiors under a
brown film tone; and the payoff came small and early. Its remake was planned as a story before anything was drawn,
and once it was online the user called it well made and creative:

- **One rule the whole story hangs on,** set up early, paid off late, and leaned on by every other beat. Find it in
  the lyric map: a metaphor about what the hero does, taken literally, ideally one whose image the song returns to.
  The first video had drawn the remake's rule once, as a gag on its line; the remake made the whole world obey it. A
  made-up example: a lamplighter's lamps call the stars out. A cheap rival bulb lights the street but not the sky, the
  job far away needs exactly that gift, and the town she left stays starless without her.
- **Scenes that play out.** One place per scene, several shots in it (wide for the place and spectacle, medium for
  action, close for faces), and the lyric map's events happen inside the scene on their words, each with someone
  reacting. The remake had nine places in 2:40. In an energetic song a shot held more than about 2 s needs a beat
  inside it: a hero sitting still at a bus stop for 4.3 s was a high finding, fixed with a drip he flinches at and a
  bus splashing past. An understated song holds longer, on small acting (below).
- **The title line gets its moment:** a beat of its own, close on the faces, its words big across the frame in both
  aspects, held until the next beat lands beside them.
- **The rival acts** in every scene it is in (it dances, takes the hero's place, wins a round) and gets its
  comeuppance.
- **Each chorus a different event** that matches its lines: a contest lost, a launch, the triumph.
- **Spectacle where the music peaks, the payoff last** and bigger than anything before it.
- **One big word or a short line of text at a time;** nothing to read in two seconds.
- **A bright picture where the story allows:** about two-thirds of the remake was day, dawn or lit interiors, and its
  night a soft blue, never brown.

**Then let the rule write the beats.** The first video had already drawn the jokes in the lyrics; what the remake
added came from asking of each scene what the rule makes happen there. The hero won a job interview by lighting the
interviewers' dark room with his gift, a sun leapt up on his call over the new world as one had over the old, and his
old home stayed dark once the rival's battery died. Let the payoff echo its setup, changed: the new world's sunrise
answered the first, and the perch the hero climbed there answered the one he lost. Ask it of the stretches without
singing too: the remake's break walked the hero away in the rain, the story's low point, and its outro closed every
thread, the rival's comeuppance and the old home seeing him succeed, where the first video had spent its last 23 s on
reprises and silhouettes.

**A word acted out is still a picture of the line.** One 3D video's first chorus acted out three of its nouns on
their key words, as its lyric map said, and the user found the lyrics merely dragged along. The fix asked what the
story's rule makes happen on those words. In the lamplighter example above, a chorus that names the stars, her ladder
and the dark, acted out, shows stars, a ladder and a dark sky on their words; driven by the rule, each lamp she lights
on its word calls its star out, and the stars stop at the edge of the street the rival's bulb lights.

**Understated or energetic: the song's emotion decides.** Write the song's emotion in one line before the
storyboard, and decide from it. An energetic song keeps big moves on the beat, as above. An understated one
(tiredness easing on the way home, a quiet fondness) holds its shots 5–8 s instead of cutting on the beat, acts
small (a breath in the chest, shoulders dropping, half-lidded eyes, a slow blink), has few events and keeps the face
in view at every reaction; what the face cannot do, the camera does, holding still, keeping its distance or pushing
in slowly. Small acting reads only slow and held long enough: a quick one looks like a hiccup. One 3D video of a
quiet song was first cut on the beat, 55 cuts 3.6 s apart on average, with many events, a hero who barely acted and
his face cut by the frame as he reacted; asked whether it carried the song's subtle feeling, the lead judged that
it half did. Its emotion pass merged the beat cuts into holds of 5–8 s, gave the hero those small moves, let a few
seconds stand almost still at the song's quietest line and dropped inserts and decorations, and the user made it the
rule for every understated song. Set such a song's sections to calm with `section_kinds` in `song.json`, then run
`song2mv sync <work>/song.json --from build`: the planner holds slow shots there, no white flash opens them, and
`check` stops asking for a cut every 6 s and lets a line be as still as 0.25.

Write it as a beat sheet, `<work>/story.md`: the song's emotion in one line, a logline, the rule, the cast, and per
scene its lines, each with its shot and what happens; end it with the list above, each point with the beats that
meet it. Then draw a rough
storyboard, a frame per beat, and show both to the user with the hero's design sheet (below). The lyric map still
holds: its events land on their key words, inside the scenes. A song with wordplay in every other line still wants a
frame that takes a new picture per line (above); a song that tells a story wants scenes.

**Every change of state is seen.** Who holds what, where a character is, what they wear, what clings to them: each
change plays inside a shot, framed to be seen, or the cut falls on the action that makes it (arms raised to hang a
coat, then the same place with the coat on its hook), never between shots. List the changes in the continuity table
(the song map, below), each with its beat and a storyboard frame, and give one that falls on the seam between two
builders' stretches to one of them. In the same 3D video the user approved a 29-frame storyboard and, on first
watching the full draft (about 7 GPU hours of rendering), found three jumps: leaves stuck to the hero's coat were gone
a few shots later, he left the frame after coming in at his front door and was next seen in house clothes, and a leaf
was suddenly in his paws. Only the change of clothes fell between shots, and the storyboard had no frame for it or
for the leaves coming off. The other two happened inside shots, out of sight: the leaves flew off behind his head, and
the leaf rose from his shoe to his paws behind his legs, about 25 px wide in a 960 px frame. The fixes showed each
change: a low shot from the front as a gust tears the leaves off his coat, the hero in frame to the end with the cut
on his hanging up the coat, and the catch as one take that follows the leaf up into his paws.

**Play the storyboard at the song's speed.** A sheet of frames reads as a set of good pictures; in time, a jump
between two frames shows. Hold each frame from its beat's time to the next under the song and its captions (a scene
that draws, at `T`, the frame of the beat on screen; stills made elsewhere are imported from `src/` as PNGs), render
it with `--draft` and send it with the beat sheet. Where frames are slow to make (3D, a heavy style), get the flow
approved on a cheap preview of the whole song before any long render: in that video the storyboard's stills rendered
in about 8 minutes, the first full draft took about 7 GPU hours, and the final render was planned at 20–25 more.

**In 3D, fix the structure before the style.** In a second 3D video, of 87 cuts, the story's rule was that a room is
only as big as its light, and its walls moved with the rule, twelve times in the song, three of them with the light
that moved them off screen. The storyboard had a frame per beat, 42, so six section builders placed the other
cameras and characters on their own and cut away walls their camera would not see. On the first full draft (9.3 GPU
hours) the user found the house changing size, and a high shot inside the front door that showed the room as a box
floating over the snow; a size audit then found nine mismatches the rule did not explain: cameras outside the walls,
a kitchen, a piano and a tree a metre off the walls, a string of lanterns that did not reach them. The user asked to
keep the house one size and show the rule with light, and then made it the rule for every 3D video: lay the story out
in the 3D program first, style it after. After the story and storyboard are approved:

1. **The set.** A floor plan of each place, seen from above with a metre scale, approved by the user: walls, doors,
   windows and furniture where they stay for the whole song, a door or window the same size and place from inside
   and out. The story's magic shows through light, props and the camera; the set does not move.
2. **One layout file** for every cut: the camera (place, lens, move), each character's mark and facing, the props and
   the doors' states. Section scripts only read it; a change goes into that file. Keep what people write (marks,
   cameras) apart from what a tool samples from the built scene (where everything really ends up), and stamp each
   sampled record with a hash of its source, so a stale one shows. Agents that edit the file at once take a lock.
   That video moved its story from a flat to a detached house partway through, and every script's cameras and
   marks had to be found and placed again: with one file, that change is the set and the file.
3. **A grey layout animatic** of the whole song, under the song and its captions, with automatic checks, approved by
   the user before any acting or style (step 4, "Frames rendered elsewhere", has the checks).
4. **Acting** on that layout, then **style** (materials, light, effects), a test section in the final engine, and
   then the whole song in it.

After this pass the user's notes on the final were about acting, story and light, and one about characters walking
through a fence, which the checks had not looked for; none about the set or the cameras.

**Things happen in the order that causes them, as simply as the line allows.** In the same video the user caught a
door opened before its locks were undone, then asked why the host handed a chair out to the visitors at all: telling
them through a window that there was a chair, a finger raised and a point back inside, was enough, and it replaced
the chair, its trip outside and a scene of locking up again. Its quiet ending first had the guests fall asleep at the
table; the user read their closed eyes as angry and asked why they were not playing together, and an ending where they
stay awake and play softly replaced it. Characters left seated and still through a long stretch, while others acted,
looked stuck to the user: a sway, a breath and a laugh for each took the measured motion of that shot's frames from
0.03 to 0.24 (median).

Make each concept concrete enough to picture: one rough still each, shown side by side with your pick and the reason
in one line. Copy the template now (step 4's first command), draw each concept as a component of `T` in
`<work>/video/src/scenes/concepts/`, export it by name from `src/scenes/concepts/index.ts`, and render them all at one
moment, such as the first chorus' downbeat: write that time into `<work>/video/concepts.json` (`{"T": 33.1}`) and run
this in `<work>/video`. It prints the PNG's path. Each concept is drawn alone, without the template's sky, captions
or vignette:

```bash
node render.mjs ../mv.json --composition Concepts --props concepts.json
```

A copy made by an older song2mv has a `render.mjs` that does not know `node render.mjs --composition`: it renders the whole song as a 16:9 video into
`out/` instead, and prints no PNG path. Stop it and use the `npx remotion still … --props` command in that copy's
`src/Concepts.tsx` (`src/Contact.tsx` for contact sheets), or make a new `--template` folder and move `src/scenes/`
and any kit changes into it.

**Then the song map** for the chosen concept, `<work>/map.md`. Show it to the user and carry on:

- Per section (from `mv.json` sections; `<work>/music.json` has the loudness curve and likely boundaries): bars,
  energy (rising / peak / falling), what the lyrics say, **one visual idea**, colour and light (the time of day), and
  where the lyric map's pictures go in it.
- **One main character or motif** that carries through the whole song and changes with it. A video with a
  protagonist is more watchable than a slideshow of effects.
- **Characters and continuity.** Give each character an age, and draw its proportions from it (`briefs/assets.md`
  lists them: a toddler is about half an adult's height, with about 2 heads fewer). Put the cast side by side on the
  sheet at the scale the scenes use and check one against another: in one family video no review named the toddler's
  size against her father's until the user found her too big after many rounds; at 85 % her head came to about 0.75
  of his. Then a table, section by section:
  what each one wears and carries (a bag, a toy, shoes on or off), where they are, the time of day, and each change
  between rows with the beat that shows it on screen (above). Builders and reviewers check every board against it.
  Give the light a row of its own, like a prop, with what changes it on screen: where the story's rule says what brings the morning, the sky never brightens by itself. In one remake a
  station grew to full day by itself while the hero packed, one cut before a farm at full night, and a sunrise on a
  phone call spent the final chorus's payoff early: reviewers flagged both as breaking the story's rule.
- **A name that goes on screen.** Before a character's or the song's name is drawn into the picture (a title card,
  a name tag, a sign), confirm its spelling with the user in every language the audience reads. A romanized name can
  read as another name to native readers (a Korean name spelled like a common English one) and sink in search under
  a famous brand that shares it. In one video the user renamed the hero after it was online: the song never sang the
  name, but two title cards did, so it took a new render, a new upload with a new link, and relinking both shorts and
  the playlist; YouTube cannot swap a published video's file.
- **A video to copy along with** (an action song for children, a dance to learn): the actions are mimes with empty
  hands, as the viewer does them. A prop that appears for an action (a toy steering wheel in the paws) is one the
  viewer does not have, and the user asked where it came from. The main character does every action the inset or the
  chorus shows, in every shot, seated in a vehicle too: in one video only the inset did them while the driver kept his
  paws on the sill, and reviewers flagged it in two rounds. Ask the painter for each action in each posture the map
  needs (standing, seated, at a wheel).
- **Hit points**: the first beat of each chorus, drops, the last word. These get the biggest moment (cut, flash,
  slam). Use `grid.bar(k)` and line/word times — never hand-typed seconds.
- **Key moments**: the title line, the confrontation, the payoff, each short's hook and ending. Give each the closest
  framing and the biggest type the story has, in both aspects, and look at each on a sheet at its word before the
  review. In one remake's first round, 5 of the 11 high-severity findings were these landing small: the title shot
  a 9:16 wide with the hero about 230 px tall and the price joke on a 60 px tag, a duel whose two sound waves never
  met and whose loser tumbled in an extreme wide at about 140 px, a payoff sunrise of about 200 px that rose in 0.2 s.
- **Breaks**: list every stretch of 4 s or more without a sung line in `mv.json` (an intro, an instrumental, an
  "oh-oh" that `off_sheet` names) and give each an event of its own: everything dances, someone joins in, a new
  world. One world held through a break is the dullest part of a chorus clip.
- **Contrast**: no chorus may look like another (the check measures each against the first). The same words in the
  same place look alike to it even over another sky: move or restyle chorus 2's big type and boxes too. Verses cut on
  an uneven rhythm (2 bars, 1 bar, 3 bars …), not every bar.
- **Text**: which lines become big type in the scene (`Slam`, `BigLine`), which stay as bottom captions.
- **Shorts**: each short's stretch as `--from`, `--hold` and `--to` (step 6), so the builder of that stretch frames it
  for 9:16 and its reviewer can start in the first round.

**Then the hero's design sheet, before any building.** Ask the user what look they want the hero in, and for a
reference if they have one: one user, rejecting a hero as not cute, showed a character of their own as the measure,
and the remake drew its hero in that style. Draw the sheet in `<work>/design/`: the views a head turn snaps between
(the Production quality contract above), the expressions the story needs, the signature action (a shout, a jump, a
crow) at its biggest, and the hero beside a prop and another character at the scenes' scale. Draw that action bigger
than feels right: the remake's hero had his crow enlarged between review rounds (a far wider beak, the head thrown
back at the peak), since reviewers found every crow read as a hiccup. What made the first hero not cute, against
the user's reference:

- two masses, a ball head on a thick neck over a pear body, instead of one round one;
- big wide-set eyes with brows, a big beak and a dangling part that read as a tongue, instead of small features set
  low and close together;
- thick black ink, gradients and shine instead of a thin outline in a darker shade of each fill over flat colour;
- spikes, fingers, muscles and jewellery; and a colour off the one the user had asked for;
- half-lidded proud and determined faces, which read as smug.

Show the sheet with the beat sheet and the storyboard. When the user is there, let them answer before the builders
start (above, "Checkpoints don't block"); then build on what they approved.

**Decide per shot how a character is built, and draw the sheet for it.** A test built three shots both ways from one
brief, had them reviewed blind, fixed each once and measured again (`experiments/hybrid-figure/PARTS-AND-VIEWS.md` in
the repository). Never swap whole-body pose drawings inside a shot: a toddler running at the camera had legs like
tubes and her hands grew 30 % in one frame where the run drawings handed over to the stop, both high severity, and one
continuous rig across the hand-over removed both, in 2D as in 3D (hand pops in the run fell from 27 to 0). Where the
shot has depth (a camera above or below, a character coming toward or going away from it, a lift), make that rig the
kit's 3D `skeleton` (`VIEWS.md` in the template): only it showed the crown of a head under a high camera, a knee
coming at the camera and a hold under the arms, at about 1.4 times the tokens. Side-on or in three-quarter view at a
steady distance, a 2D rig is as good and cheaper. Either way, draw per part and per view on one grid: heads in each
view the shots need (up and down too under a high or low camera); hands open, fist, holding and pointing, palm, back
and edge, at one palm width (an open hand drawn bigger than the grip shrank 40 % in one frame); shoes top, toe, side
and heel; a structured torso per view with the shoulders in its outline and the straps over them (an arm's round end
on a torso without them read as a cap on the chest, the arm stuck on); limbs with shape, since plain tapered limbs
raised toward a high camera read as sticks. A figure crossing the frame in perspective turns by itself (one head
snapped to profile mid-walk): hold its view for the shot or put the swap on a beat.

**Pose the body in the world before you draw a part of it.** A drawing made for one view carries that view's pose
into another. One video's last shot looked down into a cot and reused the side view's sleeper: her face looked up at
the camera (on her back), while her curled body and an arm dropping from a raised shoulder said she lay on her side,
and the hand, its thumb hidden, read as the other hand. The user asked whether she was on her side and said no child
could sleep like that. It took six sample renders of one ten-second shot: a 2D rig's arm, whose bones lie in the
picture's plane, laid flat from above as a long tube, then a bend, a hand alone, a one-off drawing from above, and
last the fix. Decide first how the body lies or stands (ask the user when it is their child), then draw every part
for it: on her back, the near arm lies flat out to the side, palm up, the thumb toward her head and in sight, so the
hand reads as the right one.

**Then get the pieces, in this order:**

1. **The concept decides.** Pick it first (above), then look in the kit for what fits it, not for a concept that fits
   the kit.
2. **Reuse what fits the concept's style.** A style pack in `src/kit/styles/` puts any object in one art style
   (`paper`: cut-out pieces with shadows and grain; `pixel`: sprites on a canvas of big pixels). The kit's own pieces
   are flat illustration: they fit a flat concept and look out of place in any other, unless a pack restyles them
   (`pixel.Pixelate` turns any of them into pixels).
3. **Change your copy.** The song's template copy (`--template`, step 4) is yours: change a kit piece or a pack there
   (a colour, a shape, another pose) instead of working around it. Upgrades never touch it.
4. **Draw what is new** in the concept's style. With a pack, draw it from the pack's pieces. Without one, build the
   style first (an ink line, a watercolour wash) and draw the song's objects on top. The kit's timing and
   motion code works in any style:
   - `AnchoredCheeks` for separate cheek marks attached to stable anatomical eye anchors, and `Comparison` for
     equal-time control and candidate views. Keep the eye identities through front and profile views. Derive cheek
     visibility from head orientation, not eyelid closure. Clip in the head's local coordinates and inspect the nose
     and mouth clearance in both turn directions. In a three-second driving trial, one interpolated cheek swept
     across the face. Two stable marks removed that side switch in reviewed frames; moving them lower also cleared
     the nose. Normal-speed motion and full-scene integration were still unverified. See
     [animation review](https://github.com/yongjip/song2mv/blob/main/docs/animation-review.md) for native frame and
     hash evidence. A raster-fitted arm in the same trial detached from its hand despite numerical checks. That
     solver stays experimental, outside the kit;
   - `useSong()` and `grid`;
   - `Camera` and `cameraAt()`, `Drift`, `liveLine`, and the easing and `rng` helpers in `math`;
   - `arm()` for every arm that reaches for something (with `head` and `body` for an arm drawn over them), and `toStage` and `toLocal` for hand targets (`briefs/assets.md`, rule 6);
     for figures that touch, the marks of `src/kit/bodycheck.tsx` (`data-figure`, `data-part`, `limbMarks()`,
     `data-touch`, `data-view`) and `ShowFaults` for test tiles.
     A copy made by an older song2mv lacks them: copy `src/kit/math.ts` from a new `--template` folder (it imports
     nothing);
   - `data-face="WHO"` on the `<g>` of every head you draw and `data-over="WHAT"` on every bubble, sticky note or prop
     that comes in front of a figure (`briefs/assets.md`, rule 14), so that a video render can list a face covered or
     cut by the frame. The kit's `Person` and text carry the marks; a copy made by an older song2mv lacks
     `src/kit/facecheck.tsx` and `src/kit/bodycheck.tsx` (they import `./song` and each other only), the `FaceCheck`
     in `LyricVideo.tsx` and `LyricShort.tsx`, and the marks;
   - the helpers that take their colours and shapes as props: `Hit`, `Flames`, `Lightning` and `Storm`, `Tears`,
     `Cash`;
   - how `effects.tsx` times its particles.

Before rendering the whole song, test a frame: if it could sit in the kit's gallery unchanged, it is not this song's
video yet.

Ask yourself honestly: would a stranger watch this past the first chorus? If the answer is "it is correct", it is
not done — make it funnier, stranger, more specific to this song.

## 4. Build scenes

Record the model and effort for each production role in the [delivery notes](#7-deliver) as you assign work.

```bash
song2mv render <work>/mv.json --template <work>/video --still 1      # first use copies the template there
```

Write the song's scenes in `<work>/video/src/scenes/` and export them from `src/scenes/index.ts` (`Scene` and
`linesDrawnByScene`). Draw them in the chosen concept's style, and take what fits from the kit in `src/kit/`.

**A whole song is more drawing than one agent's context holds: split it among agents** (two songs, audio to videos,
in about two hours: five agents drew the shared pieces, then seven built the sections). The README's two demo videos
were made this way, with far more drawing than one agent does: about 12,000 lines of pieces and scenes for one song,
where one agent alone wrote 750–1200 (below). At high and max (the table at the top), split it when you can start
agents of your own, and say so with the concepts. Their briefs are templates next to this guide, `briefs/assets.md`,
`briefs/section.md` and `briefs/review.md`: copy them into the work folder, replace every `TODO` and `<work>`, and
name each agent's group, section or stretch in its task. Without agents of your own, ask the user to give each brief
to a session of its own; in one session, take the roles in turn with the same briefs (each group, the fit tiles, a
section at a time, a review a stretch at a time) and expect less drawing.

1. **Painters.** After step 3, put a palette in `<work>/video/src/scenes/assets/palette.ts` and group the shared
   pieces (people, vehicles, places, effects). One painter per group, each in its own copy (below). Copy their pieces
   into `<work>/video/src/scenes/assets/` and list each piece's props, size and origin in `<work>/ASSETS.md`.
2. **Fit tiles.** Before any builder starts, draw every touch the lyric map has (hand in hand, a hug, a carry, two at
   a table, hands on a wheel) with the painters' pieces at the scenes' scale, as tiles in
   `<work>/video/src/scenes/concepts/` rendered with step 3's `Concepts` command, and look at the hands at 1:1 and at
   each arm's `faults`, printed on its tile: a still shows nothing the page logs. A pose that fails here fails in
   every board that uses it: send it back to its painter now. At high and max, give the galleries and fit tiles to a
   fresh reviewer too (`briefs/review.md`, "the pieces") before any builder starts. Name in `<work>/ASSETS.md` the
   anchor function each touch uses (where a hand grips, where a child sits on a hip). Give the pieces now, as props,
   the variants the continuity table asks for (shoes off, a coat off, a bag on): in one video the child piece had no
   socks, and four builders each faked them their own way.
3. **The builders' frame.** In `<work>/video`: a section file per builder exporting an empty `Board[]`, a
   `boards.tsx` that joins them in song order, `index.ts` exporting `Scene`, `VerticalScene` and `linesDrawnByScene`
   from it, and the files every board shares (the look, an overlay). Typecheck it.
4. **Builders,** three or four per song, each in its own copy made now, each owning one section file and its 9:16
   frame, the shorts cut from its stretch included.
5. **Merge** by copying each builder's section file into `<work>/video`; nothing else in its copy should have changed.
   Then check the whole song, not stretch by stretch (a line that passed in a stretch starting mid-line failed in the
   whole song), and look at a 9:16 sheet of every board (builders left out `tall` framings), a sheet every 3 s, a
   `--lines` sheet of every line id, and the seams between builders' stretches against the continuity table.
6. **Review** the full render with fresh agents, then fix (step 5).

A copy is `<work>/video` copied to `<work>/video-<name>/` without `node_modules` and `out`. Its first
`song2mv render <work>/mv.json --template <work>/video-<name>` links it to the shared Remotion install (where its
`package-lock.json` differs from this song2mv's, it installs its own, about 500 MB). Each agent renders only in its own
copy, since one half-edited file breaks every render that bundles it. Their drafts may render at the same time while
memory lasts (one render takes about 2.3 GB); a full-size render runs alone (step 5). Nine agents rendering at once
on a 12-core, 24 GB Mac stretched one minute-long draft to 25 minutes: run that many in two waves. If agents share
renders through a lock, let it serve them in turn, with a lane for short checks: one video's lock, which waiters
polled at random, kept a check of six stills waiting 2 h 20 min behind long renders.

**Plan the cuts with the kit; don't write cut logic.** In five trial videos every agent wrote 750–1200 lines of scene
code and rebuilt the same cut machinery, and one lost half an hour iterating cut plans against `check`. The kit has it:

- `planShots(ctx, from, to, framings)` (`src/kit/plan.ts`) plans a stretch's cuts, which framing each takes, its drift
  and the hits, by section kind: verses cut unevenly on bar lines and a 16th before a line's first word, never twice
  in a short line, at least every 5.2 s; calm sections hold slow shots; hot sections cut on downbeats with a punch;
  copy n of a section opens on framing n − 1 (chorus 2 on the second). It returns the kit camera's `shots` and `hits`;
  `pattern` sets your own bar counts.
- A `Board` (`src/kit/storyboard.tsx`) is a stretch that starts at a line id, a section id or a time: a `world` (SVG of
  `T` on the stage), its `framings` (and `tall` ones for 9:16), and optionally `pattern`, `drift`, `hits`, an
  `overlay` (text over the camera) and `big` (its lines as big type, where the captions go). A section cuts in the
  `pattern` of the board it opens on, one at the section, at its first line or at a line sung into it just before;
  a video render's log names a pattern no section takes.
  `<Storyboard T={T} boards={…} />` draws the board on at T (`wrap` holds the filmed world in a style pack's
  `paper.Stack` or the like), the same with `vertical` is the `VerticalScene`, and `linesDrawnBy(song, boards)` gives
  `linesDrawnByScene`. A board's start is a cut, planned with its section's other cuts: the rhythm counts it, and a
  section with boards at its lines cuts inside as few lines as its rhythm allows, inside none under 2.5 s if it can.
  Key boards to the lyric map's lines whose picture needs a new place or subject, every 2 lines or more and unevenly:
  in one outro three boards 2 lines apart cut too evenly for `cuts.rhythm`. The map's other lines change something
  inside the board on their own line (a prop, a sign, a screen; `liveLine(span.lines, T)` is the line sung at T).
  Take a board's lines from `span.lines`, not from the song by time: a board keyed to a line opens only a 16th
  before its first word (0.1 s at 150 BPM). One song's overlay tags started 0.12 s before each first word and were
  dropped when that fell before the board's start, so the tag of the line each of 11 boards was keyed to never
  showed. `span.framing` is the framing the shot on screen took (an index into `framings`, or `tall` in 9:16), and
  `span.shotFrom` and `span.shotTo` its cut and the next one, so a world can draw for the shot: in one video balloons
  and a title took other places in the close-ups, and comic pages moved the panel being drawn into a close framing
  (`comic.follow`, below). A board at a line opens on its first framing in every copy of the section; a board at a
  section opens on framing n − 1 in copy n (`v2` on `framings[1]`), so put that copy's opening there.
  So does a board at the same line of every copy with the same framings (`ch1-04`, `ch2-04`): a board repeated in
  each chorus needs as many framings as there are copies, each composing the subject differently (off-centre,
  rolled, close). Another background alone measured alike in one chorus (0.81 → 0.73); another composition passed
  (0.36). A video render's log names boards at one line of two copies that open on the same framing.
- A cut counts only when the picture changes: give a world framings that show different parts of it (the sky, the
  ground, the subject up close), not one layout at two zooms. A large still overlay hides cuts from `check`. Framings
  next to each other in the list need 1.35× apart in zoom, another part of the world or 4° of roll: the planner skips
  a framing too alike to the one before it (a close-up at 2.4 after one at 1.8 never showed), and a draft's render
  log names one it skipped that never shows (`storyboard: the board at v2-08 never shows framing 2 …`). The 9:16
  frame skips a `tall` framing too alike to the one before it the same way. Across a board's start nothing is
  skipped: a board that films the world of the board before it (the same `world`, or one written the same) and opens
  on a framing too alike to the one on screen reads as a skipped frame, and a video render's log names it
  (`storyboard: the cut to the board at ch1-04 goes from framing …`). Reviewers flagged four such cuts in one video,
  after its builders had been told to avoid them.
- **Point a framing at its subject's middle**: the character or the thing the line is about; for a person in a close
  shot, the face, with room above it. Both frames put the point in the middle of their picture, above the captions
  and big type: y 0–840 of the 16:9 frame (`WIDE` in the kit), y 269–1080 of the 9:16 one (`VERTICAL`). Zoom so the
  subject fits the picture, also when the shot's drift pushes in by up to 15 %: a `Person` 300·s px tall fits up to
  zoom 2.3 / s, and no frame edge may cross a face. A closer shot runs on behind the captions; let that be the
  ground, never a face or the line's prop. Both frames show the world past the stage's bottom edge (16:9 by 120 px at
  zoom 1): draw the ground on below y 1080. Draw the sky and the ground as wide as the widest framing shows: a
  framing at zoom z shows 1920 / z stage px across its point, more while a drift pulls out. One video's pull-back to
  its last gag showed the backdrop as dark strips at both edges for a second, a high finding in the final review that
  three earlier rounds had not seen. A contact sheet draws the captions' top as a dashed line.

**The starter** (`src/scenes/Starter.tsx`) is a whole video built that way from kit worlds (a street, a room, a stage,
fireworks, a beach, hills) that passes `check` on any song as it is. To start from it, put the line given in
`src/scenes/index.ts` in place of the `LyricScene` one. Then make it this song's: edit its marked block (`SHOW`: what
each section, copy or line shows and which lines are big type; `PALETTE`; `HERO`) and replace its worlds with the
concept's. Its look is the kit's: a starting point, never the video. When a line runs into the next section (a
count-in such as "one, two, three" that ends after the chorus starts), that section's board starts at its own first
line instead, so the line stays on screen to its last word.

**The frame comes from the song config.** Around your scenes the template draws a background, the title and the
captions in `theme`'s colours and font; in 9:16 its starry sky fills the screen above and below the stage. Over the
scenes it lays a dark vignette, and a white flash at the start of each hot section, placed on the one-tempo grid.
Left at the defaults, they put the kit's neon night around every concept, and the title is the file name. Set `title`
and `theme` (`bg`, `stars`, the text colours, `font`) in `song.json` to fit the concept. `bg` also shades the
picture behind the captions, so keep it dark under the default white text; a light `bg` takes dark text colours
and `unsungShadow: "none"`, or the captions fade into the band. Over a bright picture, `"captionBand": false` in
`theme` drops that band, and the strip behind a short's captions, and rings each caption letter in `bg` instead: a
mid-dark `bg`, such as a navy under white text, reads over any pastel. In one remake's first review round the dark
band dulled its bright pastel picture; the outline replaced it in both aspects. `"vignette": false` keeps the
scene's corners as drawn, and `"flashes": [[song time, strength 0–1], …]` puts the flashes on the song's real hits
(`[]` when the scenes flash themselves). Under a whole-frame finish (`finish.Film`, `finish.Vhs`) the template's
white flash lies outside it and reads as a grey wash: one video set `[]` and flashed inside the finish. Then run
`song2mv sync <work>/song.json --from build`.

**Frames rendered elsewhere** (3D from Blender's Python or another engine) come in as one video that a scene plays:
the template adds the song, the captions and the flashes, and `render --draft`, `check`, `sheet`, `diff` and the
shorts work as for any scene. Two 3D videos were made this way. Render frame n of the scene at song time n / 30,
then encode the frames at a constant 30 fps without B-frames, tagged BT.709, and check the count:

```bash
ffmpeg -framerate 30 -start_number FIRST -i <frames>/frame_%05d.png -frames:v COUNT \
  -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=color_primaries=bt709:color_trc=bt709:colorspace=bt709:range=tv" \
  -c:v libx264 -crf 16 -g 30 -bf 0 -movflags +faststart -an <work>/video/src/scenes/assets/frames.mp4
ffprobe -v error -select_streams v:0 -count_packets -show_entries stream=nb_read_packets -of csv=p=0 <that file>   # COUNT
```

A scene imports it, `import frames from "./assets/frames.mp4"` (the file stays under `src/`: `render` serves no
`public/`), and the kit's `<Footage src={frames} T={T} first={FIRST} last={LAST} />` shows frame round(T × 30) in
every render, a draft and a short's `--from` and `--hold` included, holding the first and last frames outside them.
Lettering
goes over it as in any scene, clear of the frames' cuts; a `linesDrawnByScene` that returns no line leaves every line
to the captions, and a short shows the 16:9 picture in its band. The frames, the video and the scripts that render
them stay in the work folder.

The grey layout animatic (step 3, "In 3D, fix the structure before the style") runs the section scripts unchanged
from a startup file that greys each scene before it renders: one flat clay material on the set, but anything that
gives light (windows' glow, lamps, flames) and anything see-through keeps its own, and so do the characters, so each
is recognisable; subdivision capped at level 1, no volumes, blur or depth of field, the cheapest engine (in that
video EEVEE at 640×360 and 4 samples, 0.2–1.3 s a frame). The same startup file checks, at every shot's first and
last frame and every 10 frames between:

- the camera: inside the set, never in a wall, under a floor, off the set or inside an object;
- a grid of rays through the frame (32 × 18): indoors, a ray that leaves the room leaves through a window or a door's
  opening, never through a wall, the floor or the ceiling; anywhere, a ray going down that hits nothing sees past the
  set's edge; large near-black areas of the grey frames are holes;
- furniture and props resting on what is under them, not floating or sunk;
- each shot's state at its first and last frame (where every character is, the doors, the props, each light's
  level), compared between consecutive shots and across the builders' seams, and against the continuity table; a jump
  the story means (time passes between two shots) is marked on the later shot with its reason, and honoured for
  characters and doors, never for furniture or props;
- each character, and what it carries, against the set along its whole path: that video's checks did not do this,
  and the user found a procession walking through a fence in the final.

The first whole-song run reported 208 rows, about half of them the checker's own false alarms (a street camera far
out read as off the set, a glow read as floating); one round of six fixers, five for the scripts and one for the
checker, left 6 rows and 9 intended jumps, and the user approved the flow. Fix the checker's false alarms first, or
fixers chase them. In Blender, render each cut with its own render call, or bind its camera with a timeline marker: a
frame handler that switches the scene's camera does not change the camera of an animation render, and the first grey
run drew a whole 74 s part through its first shot's camera.

**Long 3D renders.** A whole song is thousands of frames (7,435 for 4 minutes at 30 fps); at 1080p their PNGs take
about 24 GB, and that Mac had 6 GB free. Render in chunks of about 300 frames, one engine run each: encode the chunk at
a constant 30 fps (CRF 12), check its frame count, then delete its PNGs. A stopped run resumes at its chunk, a chunk
older than its script says so, and the last step joins the chunks in order and encodes them once as above, checking
the count again. When notes change some frames, render those frames again into the chunks they fall in; where old and
new frames meet inside a shot, compare the change across the join with the change between neighbouring frames (in
that video 0.3–2.2 against 1.5–3.9): a larger one shows as a jump. That video's final, Cycles at 1920×1080 with 48
samples and denoising on one Mac's GPU, took about 22 hours (about 12 s an indoor frame, 7 s outside), and its rounds
of notes about 16 more.

- **One GPU render at a time.** Two Cycles still renders beside a final Cycles render on that Mac's GPU slowed its
  frame from 14 s to 2–4 minutes and then crashed the Mac (a kernel panic); every run of the 3D program takes the
  same lock, short checks included, and nothing else renders beside a final.
- **Light in the final engine.** Lights set up in EEVEE came out 1–1.5 stops brighter in Cycles, with the night's
  contrast gone. Calibrate on stills of the test section in the final engine and keep the calibration in one place:
  copies of it in several scripts get applied twice.
- **An object hidden from the camera still casts shadows.** A head hidden for an insert shot blocked the fill light by
  the lens and left the arm in it black; shadow linking that lets that light through the head fixed it.
- **Blender.** Its start-up scene has a 2 m cube, even with factory settings: a build that does not delete it hides
  it in the set, and one test section lost a hero's waist, a face and the light under a door behind it through three
  rounds of fixes. Blender 5 has no `Action.fcurves`: reach an action's curves through its channelbag
  (`anim_utils.action_get_channelbag_for_slot`). EEVEE's "Shadow buffer full" warning, with many lamps, went with
  `shadow_pool_size` 1024 MB and `shadow_resolution_scale` 0.5, and an outdoor frame fell from 12.8 s to about 7 s.
  Characters at subdivision level 2 were millions of triangles each: Simplify capped at level 1 for the wide outdoor
  shots took a frame with seven of them from 16 s to 5 s, with no visible difference.

### The scene kit

Look at it before you design anything (in `<work>/video`):

```bash
node render.mjs src/sample-song.json --composition Kit-Gallery             # out/src-Kit-Gallery.png: all 32 scenes
node render.mjs src/sample-song.json --composition Kit-Gallery --frame 4   # out/src-Kit-Gallery-4.png: one (1–32)
```

`src/Gallery.tsx` shows how each of those scenes is put together. Every piece is a pure function of `T`; its doc
comment in `src/kit/` lists what each prop does. Scenes 1–12 are the kit's pieces, in one flat illustrated style.
Scene 13 is the paper style pack. Scenes 14–20 are helpers that fit any style, their colours and shapes being props
(most of those tiles draw the helper again, flat on paper), and a person in bed: one world filmed as shots (14), hits
(15), flames (16), a storm (17), tears (18), lying awake in bed (19), falling cash (20). Scene 21 is a recipe that
combines them. Scene 22 is the pixel style pack, scene 23 the comic style pack, scene 24 the pixel pack's type.
Scenes 25–28 are a body for a head of your own, such as a portrait: walking and gestures (25), the poster props (26),
a call and writing (27), a hand at the temple (28). Scenes 29–32 are the toon, line, paint and finish style packs.

| family | pieces | for |
|---|---|---|
| sky and light | `SkyGradient` (dawn, day, dusk, night; `to` + `k` blend; `stars`), `Sun`, `Moon`, `Clouds` (`time`, `light`, `size`), `Rays`, `BeatGlow`, `Flash`, `Bokeh`, `Dust`, `Snow` | time of day, mood, the beat in light |
| camera | `Camera` (one world filmed as `shots`: each cuts in at a bar or word time and looks at `x`, `y` with `zoom` and `rotate`, may drift `to` the next cut or `glide` in; `hits` punch the zoom in), `cameraAt()` (the same camera as numbers and as SVG or CSS transforms), `Drift` (a slow zoom), `planShots` and `Storyboard` (above) | cutting on the music |
| places | `City` (night, `dusk`, `day`; `shift` pans by depth), `Street` (pavement, road, lamps), `Room` (`view` through the window; `bed` + `sleeper`), `Bed` (a sleeper between mattress and blanket, `cover`, `head`; `over` for what lies on the bedding), `Ground` (ridges, town, trees), `Sea` (`light` path, `beach`), `GridFloor` | where it happens |
| people | `Person` (15 poses, `lie` on the back among them; `walk`/`run` by `phase`; `look`: outfit, hair, skin, colours; `prop` + `personHand()`; `personEye()` for tears or a glint), `Crowd` (`handsUp`, `jump`, `idle`, `lights`), `MiniPerson`; for a head of your own, such as a photo portrait: `PortraitCutout` (clips the head and neck out of a bust, so its shoulders don't double the body's), `PortraitBody` (from the front; arm angles, `feet`, `lean`; `gesture` `phone`, `point`, `smoke` or `hold` a `frontProp`), `portraitMotion()` (walk and run on planted feet, gestures that settle; turn the head by its `headAngle`), `PortraitInteraction` (a call, writing, a hand at the temple: hands, prop and contact worked out together from the head's `profile`; check them with the real portrait at the real camera size) | the protagonist, the audience |
| objects | `Phone` (`messages`, `typing`, `call`), `Clock` (`spin`, `ticks` on the beat, alarm `ring`), `Heart` (`beat`, `crack`), `Car` (`distance` turns the wheels), `Plane` (`trail`), `Lantern`/`Lanterns` | what the lyrics are about |
| effects | `Rain` (`strength`, splashes on `ground`), `Fireworks` (`bursts` at times), `Confetti`, `Hit` (`burst`, `sparkle` or `ring` at a point and time), `Flames` (a fire to a candle; `flat`, `wind`, `strength`) and `FlamesAlong` (an object's edge on fire), `Storm` (a storm deck of `Clouds` lit from inside by its `strikes`) and `Lightning` (`fork` or `zigzag` bolts; a strike's `to` aims it at a point), `strikeFlashes()` (for `Flash`), `Tears` (well up, run down a cheek, drip; `spot` dampens where they land), `Cash` (banknotes tumbling down) | weather, hits and the big moments |
| text | `Slam`, `Quiet`, `BigLine`, `Captions` | lines in the scene |
| footage | `Footage` (a video of frames rendered elsewhere, shown at the frame of `T`; step 4) | 3D or another engine's picture under the captions |

**Style packs** (`src/kit/styles/`, one namespace each: `import { paper, pixel, comic, poster } from "../kit"`).
Their filters cost little on a Mac, where `song2mv render` has Chrome draw on the GPU; in software (Linux, Windows,
`SONG2MV_GL=off`) Chrome draws them one frame at a time on one core: 16 s of the starter with `toon` over the whole
frame rendered in 21 s on the GPU and 5.6 min in software. A filter of your own: shift an `feOffset` a hair over a
whole or half number (1.01, not 1). Offsets land on whole pixels, and Chrome rounds an exact half up in software and
down on the GPU, where a line-pack draft (half size, so a shift of half a pixel) came out blank.
`paper`, for paper cut-out:
- outlines cut by hand, each with its own seed: `paper.rect`, `paper.ellipse`, `paper.poly`, `paper.strip` (stems,
  cords, steam); join outlines to cut holes;
- `paper.Cut`: one piece, placed with `x`, `y`, `rotate`, `s`; `lift` raises it off the paper under it and its
  shadow grows; a Cut inside a Cut is glued onto it. A piece lifted 12 px or less is drawn as plain paths; one lifted
  higher, or an empty outline with drawings glued on to give them a shadow, costs filters in every frame, several
  times what a plain piece does, so keep those to the few that need them;
- `paper.Stack id`: the grain and the light for every piece inside it, one per scene;
- `paper.colors` and `paper.matte(c)` for paper colours, `paper.step(T)` for the held steps of cut-out motion.

`pixel`, for pixel art. One pixel size per shot: draw the whole scene on one grid and let only the camera scale it,
by whole numbers; never `scale()` a sprite or a layer, or blocks of two sizes meet and edges go soft.
- `new pixel.Canvas()`: a picture in big pixels, drawn with `box`, `disc`, `poly`, `line` (1 px wide it is pixel
  perfect: no doubled pixel where it turns), `dither` (a tone of a colour) and `text` (a 5×7 font: Latin letters,
  digits and the rest of ASCII); positions round to whole pixels;
- `pixel.sprite(rows, palette)`: a character from a character map, a string per row and a character per pixel
  (`"..HHhh.."` with `{ H: hair, h: shine }`; others stay clear). `canvas.stamp(sprite, outline, x, y)` puts it on
  with a clean 1-pixel outline (inside corners filled, so the ring turns them on a diagonal). Draw people, animals
  and anything round this way, a frame per pose, not from discs or sampled curves: eyes, ears, a tail and a wheel
  need their pixels placed (scene 22: a walk in four frames, a cat asleep, a bicycle, a car). Part shapes that touch
  inside a sprite (leaves, an arm over the body) with a darker shade, not a gap, since every gap gets an ink line,
  and stamp what a character walks past before the character, so its outline stays whole. Check them at 1:1 and 2×;
- `pixel.Pixels`: a canvas on the stage, `px` stage px to a pixel (at 8, 240 × 135 pixels fill it), rounded to
  whole stage px;
- `pixel.cameraAt(T, shots)`: the kit's camera for a pixel scene, `<g transform={pixel.cameraAt(…).svg}>` round it:
  the zoom rounds to a whole number and the frame to whole pixels, kept on the stage, so a close-up is 2× or 3× with
  one pixel size. A shot that changes the zoom cuts (blocks change size in one jump), so give each zoom a beat or
  more; a glide or drift at one zoom pans by whole pixels;
- `pixel.BigText`: big type on the grid, `x` its centre and `y` its top in blocks of a `px` grid as in `Pixels`: the
  5×7 font at `scale` blocks a bit, two-tone with `lower`, a `shadow` one bit down, one block of `outline` round all
  of it with no specks in the letters; `width` wraps it (and steps the scale down while a word alone is wider), `T`
  with `t` pops it in once. Not `text` + `stamp`: `stamp` rings every gap, so a text with a shadow gets ink specks
  between the letters and their shadow. Text the 5×7 font lacks, such as Korean, comes from `font` (default: the
  theme's) at 16 blocks to the em per scale (Hangul 14 blocks tall): it reads from scale 1, and with a shadow from
  scale 2 if the shadow is dark under a light face; a bright shadow leaves its colour inside syllables with two final
  consonants at any scale. The 16 blocks were measured with Pretendard, the theme's first font; Apple SD Gothic Neo,
  where a Mac without it falls back, reads rougher (thin strokes, short bars as one-block stubs), and Noto Sans CJK
  KR (Linux) reads cleanly. For the same letters on every machine, import an OFL Korean font file from `src/`, load
  it with `loadFont` and pass what it returns as `font`;
- `pixel.Dialog`: a game dialog box that letters the line being sung word by word (sung words lit, the rest dim),
  wrapped to its `width` and set once per line, so no word moves; a line longer than `rows` turns the page. Put the
  lines it shows in `linesDrawnByScene`. Its 5×7 letters are 7 blocks tall: `px` 6 keeps them over 36 px in 16:9
  and in a `VerticalScene`, but the short shows a `Scene` in its band at 0.76, so there use `px` 7 or more (8, the
  default, to be safe). The 5×7 font has all of ASCII and drops symbols it lacks (music notes, emoji); when a line
  has letters it lacks, such as Korean, every line comes from the font in rows of 19 blocks, Hangul 14 tall: draw
  the box at `px` 4 in 16:9 (Hangul stays over 36 px in the band too), at `px` 6 in a 9:16 frame;
- `pixel.Pixelate id`: anything inside turns into blocks on the same grid, `outline` rings them one block wide: any
  kit drawing, or type in a font of your own. Pop or slide what is inside, not a group around it, so the blocks stay
  put. One colour per Pixelate gives clean blocks. `shadow` adds a drop shadow one block down in that colour, inside
  the outline (a dark one keeps diagonal edges clean). Not a second Pixelate under an outlined one: the ring leaves
  each block's diagonal corner open, so a shadow offset sideways shows through there in specks. Korean type smears
  under about 18 blocks to the em here. Pass the size it is drawn at on screen as `stageScale`: the
  camera's zoom under `pixel.cameraAt` (`stageScale={camera.zoom}`), times 0.76 in the 9:16 band; otherwise blocks
  flicker, vanish or come out a pixel short;
- `pixel.colors`, and `pixel.step(T)` for the held 8 steps a second of sprite animation.

`comic`, for a comic page: `comic.Page` holds `comic.Panel`s, each filming the world with its own `shots`; `comic.Ink`
prints colour off register under ink lines (one Ink per layer, back to front), with `comic.Dots` for Ben-Day dots;
`comic.Balloon` and `comic.Caption` letter a `Line` as it is sung, unsung words ghosted; `comic.Sfx` slams once.
Draw characters and small props in `comic.Ink contour`: one heavy outline round all of it, colour in register, and
inside only the lines you place: `comic.Brush` (tapered: features, folds, an arm's edge over the body), `comic.Edge`
(eyes, a mouth) and `fill="none"` paths. `comic.brushPath` makes limbs and tails to fill. A form in front of another
(a forearm over the body) goes in a later contour Ink; check the joints at 2×. The contour fills narrow gaps and sharp
notches: give a small form (an ear) a lighter `line`, draw a hole (a mug handle's) as a filled shape in an `Edge`,
round the dips between tufts of fur, and keep balloons, tails and trailing bubbles clear of the figure.

A Storyboard that films a page shows it half filled while its panels draw in, one per line. `comic.follow` is a
page camera for that: under a board's close framing it moves the page until the panel being drawn fills the frame;
use its transform only while that framing is on screen. What passed `check` in one video's pages: glide only in the
rests between lines (over halftone dots, glides on sung lines measured 11–17, where a verse wants 9.0 at most), switch
panels on the planner's cuts (it moves a switch due within 0.5 s of one onto it; switching on every line evened a
verse's cuts out to `cuts.rhythm` 0.18), and step to the whole page for a panel as wide as the page, which fills only
a strip of the frame. `comic.Sfx` sets its letters 0.06 em apart (`spacing`): closer, a turned letter's fill ran into
the next one's in a tight display face, and THWACK read 1HWACK.

`poster`, office and street props drawn flat as on a poster, in `poster.colors`: `poster.Phone` (its `children` on
the screen, such as `poster.Bubble`s with a `tail`), `poster.Notebook` (`write` 0–1), `poster.CoffeeCup`,
`poster.Glass` (`fill`), `poster.Lighter`, `poster.Smoke` (steam, or a `PortraitBody`'s cigarette from
`portraitPropTip()` given the body's props), `poster.Building` (`sign`), `poster.Light` (`lit`), `poster.Cloud`, and
`poster.SleevedHand` going into a `poster.Pocket`. Check a held prop at both ends of its move and in between.

`toon`, an ink outline and shading for any drawing (gallery tile 29: kit pieces as drawn, then in the pack):
- `toon.Defs id` once in the scene's `<Svg>`, then `<toon.Ink id>` round each character or prop: one outline round
  its silhouette, kit pieces included (a `Person`, a `Car`); their soft ground shadows and glows stay without a line.
  One Ink per character or prop: an Ink round a whole group outlines only the group's outer edge. A piece whose parts
  draw ink lines of their own takes a thin joining outline at most (`toon.Defs` `width` 1–1.5): one video's ants drew
  2.2 px lines round each part inside a 4 px Ink, which doubled their outer line to about 40 % of an arm's width and
  10–14 px on screen in close-ups, beside props with one outline. The user asked why the ants' lines were so thick,
  and the video went out with a 1.2 px one. Judge line weight in the closest shot the video has, at 1:1, beside the
  props;
- `toon.Shade id color` (`round` for a ball lit from the top left) with `fill={toon.fill(id)}` shades a form from its
  lit side, and `toon.Shine` puts a highlight there;
- `toon.Line` draws a limb, cord or handle with an outline of its own, outside an Ink.

In one trial the user's first note on a flat first take was that its pictures were lacking; the second take drew
every character and prop this way, and the user liked the outlines. Outlines are fine high-contrast detail, which
measures as motion under drift: that video's boards ran at `drift` 0.5–0.6.

`line`, line art traced from any drawing (gallery tile 30: kit pieces in its four looks):
- `<line.Lines id look>` round a character, a prop or a whole world traces its outline and the edges inside it where
  the brightness changes, and draws only those lines. `look` is `ink`, `chalk`, `blueprint` or `neon`; `color` gives
  another line colour (one neon tube per colour). Soft shadows and glows leave no line, detail too dense for the
  lines (a wheel's spokes at half size) is drawn round instead of filled in, and `soften` drops small detail. A world
  wider than the frame takes `region`, as `paint.Paint` does, or the trace covers all of it;
- `<line.Paper id look>` lays the look's ground: grained paper, a chalkboard, blueprint paper with its grid, a brick
  wall in the dark;
- `line.looks` has each look's paper and line colours, for type and anything drawn beside the traced pieces.

Shading steps become lines too, so pieces drawn flat trace cleanest, and two colours of one brightness meet without a
line inside a piece (its outline always draws). Traced worlds are fine high-contrast detail, so calm their drift
(step 5). It traces at any size, a concept board's tile or a draft under a camera that pulls back included. On a
12-core Mac's GPU a still of the street traced over the whole frame takes 2.2 s against 2.0 s untraced, 16 half-size
pieces 2.3 s; in software 10.5 s and 3.6 s. Concept boards in six new-user runs proposed these looks five times (an
ink diagram or blueprint three times, chalk and neon once each) and dropped them for the drawing they needed; the
sixth run's blueprint tile came out blank, before the pack traced at that size. One trial video drew its navy ink by
hand.

`paint`, watercolour for any drawing (gallery tile 31: a street world painted on paper):
- `<paint.Paper id>` lays cold-press paper, and `<paint.Paint id>` paints what it holds on it, kit pieces included:
  edges that wander (`wobble`), thinned and uneven washes (`seed` moves the blooms), pigment pooling darker at the
  edges of each wash, and a pencil underdrawing traced from the same drawing (`pencil={false}` leaves it out);
- paint a world in one `Paint`, so that what is in front covers what is behind: separate Paints lay their washes over
  each other like glazes, and buildings showed through the people. A world wider than the frame takes `region`, such
  as the stage `[-60, -60, 2040, 1200]`, or the filter covers all of it;
- on a 12-core Mac's GPU a still of the painted street takes 2.3 s against 2.0 s unpainted; in software 8.0 s.

`anime`, a cel-shaded cyberpunk-anime head and bust (gallery tile 33; tile 34 is the recipe `NeonCloseup`):
- `<anime.AnimeHead T x y s id>` is a head and neck, `<anime.AnimeBust>` the same with shoulders and a high-collar
  jacket (it runs 300 px below the face at `s` = 1). The origin is the middle of the face and a head at `s` = 1 is about
  380 px tall, so a bust fills a 1080 stage at `s` 1.5–1.7; the torso runs on past the frame's bottom edge. Two heads
  in a scene need two `id`s;
- `angle` `front` or `three-quarter` (each drawn for itself, not one squashed into the other), `facing` `left` or
  `right` (a mirror, rim lights and all: the near side keeps the near colour), `tilt` in degrees;
- `expression` is `{ eyes, brows, mouth }`: eyes `open`, `closed`, `smile` or `wide`; brows `neutral`, `angry`, `sad` or
  `raised`; mouth `closed`, `smile`, `open` or `shout`. `anime.faces` has ready ones (`calm`, `happy`, `angry`, `sad`,
  `shock`, `shout`). a `closed` mouth turns down under `sad` brows;
- `talk` 0–1 opens the mouth; `anime.mouthAt(T, spans)` gives it for the times a line is sung (`[line.start,
  line.end]` pairs). A `closed` or `smile` mouth opens with it, an `open` one is always open and moves, a `shout` one is
  wide. `look` `[x, y]` (−1…1) moves the irises. The eyes blink on their own (`blink={false}` stops it, `seed` moves
  the blinks); the rim lights flicker (`flicker` 0–1) and the far lock sways, all from `T`;
- `palette` overrides any of `anime.palettes.neon` (the default: navy hair, magenta streak, cyan and magenta rims) or
  `anime.palettes.ember`; `cyber={false}` leaves out the cheek implant and the earpiece;
- `<anime.Neon id T>` lights a whole frame from two corners in two colours, over everything drawn before it
  (`from`, `colors`, `beat` to kick on the song's beat); put it inside the Svg after the character and the scenery;
- an eye close-up cut: `<anime.AnimeHead {...eyeShot([960, 540], 6)} …/>` puts the near eye at that point 6 times
  larger (`anime.animeEye()` gives the eye's place at `s` = 1), `<anime.SpeedLines>` goes behind it, `<anime.Split id T
  at>` slides red and cyan copies apart for a sixth of a second after `at`, and the kit's `Flash` at the same time
  gives the white frame. `NeonCloseup` in `kit/recipes.tsx` combines them;
- what it cannot do: hands, a body below the jacket, a full figure, a second hair style (it is a bob), and a tween
  between the two views (cut or dissolve). Strokes grow with `s`: an `eyeShot` at `s` 6 has thick lines, which suits a
  close-up, and a head under `s` 0.5 loses its fine ones.

`finish`, a whole frame as an old film, a VHS tape or a halftone print, over any style (gallery tile 32). Wrap the
frame, camera and all, in `<finish.Film id T>` (`tone` `sepia` or `bw`; grain, scratches, dust, flicker, gate weave,
a vignette), `<finish.Vhs id T>` (colour fringing, scanlines, a rolling band, a `label` and a counter) or
`<finish.Print id>` (cyan, magenta, yellow and black halftone dots, off register). Each clips what it holds to its
`w` × `h`, so a finish on a screen inside a scene stays on the screen. `finish.step(T)` holds the picture for a
twelfth of a second, for film-era motion: pass it to the scene as its T. Keep the song's captions outside. On a
Mac's GPU a still of the street takes 2.1–2.2 s in each against 2.0 s; in software 3.2 s as film, 2.5 s as VHS and
5.4 s as print.

Concept boards in five new-user runs proposed a watercolour dreamland and a monster-movie poster once each, and one
run drew a 1930s rubber-hose cartoon by hand (about 1,250 lines): `toon` under `finish.Film` comes close to that look.

**A photo as the head.** Import the image from the song's `src/` (PNG or JPEG; `song2mv render` ignores `public/`)
and draw it with Remotion's `<Img>` in a `<foreignObject>`: a missing file then stops the render, where an SVG
`<image>` leaves Chrome's broken-image icon in the frame. `PortraitCutout` clips it to the head and neck and puts its
neckline (`anchor`) on the collar at (0, −235). Give the profile's ear and temple in body units,
`neck + s × (point in the photo − anchor)`, and pick `s` so that the ear is 40–100 above the neck, where a call
reaches it. A call, writing or a hand at the head goes through `PortraitInteraction`, not a scene's own joint
coordinates: `PortraitBody`'s `phone` gesture holds the phone in one place, by the gallery head's jaw, and misses a
photo's ear. On a `PortraitBody`, `foregroundCollar` covers the cut, and `hold` grips at (±72, −116), the lower
corners of what it holds. `renderHead(angle, pitch)` can use `portraitHeadTransform({neck, angle, pitch})` to nod a
flat head about its neckline; a photo keeps its expression, so the acting is the head's turn, the lean and the hands.
`docs/portrait-acting.md` has an example, the checks and how to add an action.

Putting a scene together:

- **Order:** draw back to front inside `<Svg>`: sky, far places, near places, people, then effects in front. Give
  every instance an `id` of its own when two of a kind share the stage (gradients are looked up by id).
- **Camera:** draw the world once, wrap it in `<Camera>` (inside an `<Svg>`: `<g transform={cameraAt(…).svg}>`) and
  cut its `shots` on bars and words; put `Hit`s and the camera's `hits` on the same times. Keep text outside the
  camera, so that a punch or a roll never moves it.
- **Any style:** `Hit`, `Flames`, `Lightning`/`Storm`, `Tears` and `Cash` take their colours and shapes as props. For
  a flat or paper look pass the style's colours with `glow={0}` or `flat`; inside a `paper.Stack`, wrapping one in
  `<paper.Cut d="" fill="none" lift={6}>` gives it the paper's shadow (gallery tiles 15–18 and 20). Inside
  `<pixel.Pixelate outline={…}>`, any kit drawing turns into outlined pixels, with in-between colours where it is
  shaded or soft; draw a sprite for anything seen up close.
- **Recipes:** parts fit together by the same scale `s` (1 = a Person 300 px tall), the line things stand on and
  anchors (`personHand()`, `personEye()`, a strike's `to`, `FlamesAlong`), so a new asset can be a recipe of a few
  lines that combines them, like `SleeplessStorm` in `src/kit/recipes.tsx` (scene 21) and `NeonCloseup`, an anime bust in a
  rainy city that cuts to her eye (gallery tile 34); recipes are welcome as pull requests too.
- **One light:** choose the scene's key light and pass it everywhere it is asked for: the same `time` for sky,
  clouds, city and vehicles; `light` on `Clouds` and `Sea`.
- **Motion from data:**
  - a walk covers `STRIDE × s` per `phase` cycle, so move x by that and the feet don't slide;
  - a car's `distance` is the distance moved divided by s;
  - put bursts, cuts and pans on `grid.bar(k)` and word times.
- **Rain:** fade it with `strength`, not with an opacity group around it.
- **Drawing next to the kit:** when the concept uses the kit's flat style, the song's own character and objects
  must match it:
  - flat shapes, no black outlines (an edge is a darker tone of the fill);
  - one tone step of shade, a lighter rim on the lit side, glow around lights;
  - far things lighter and hazier.

Rules that held up:

1. **Pure function of song time `T`.** Never the frame number or state; any `--from` must render identically.
2. **Text pops once, then holds still** while it is read. No wobble, bob or beat-shake on letters. The beat moves
   lights, particles, shapes, the camera (`Camera`, `Drift`) — not text. It sits beside the action, never on it (the
   line's prop, a hand, a face): one sound word sat on the prop that dropped on that word, so the drop happened under
   it. Text still on screen at a cut ends there; redrawn in another place in the next shot, it jumps.
3. **Every line a scene draws itself** goes into `linesDrawnByScene`, so the bottom captions don't double it.
4. **Lay out on the 1920×1080 stage.** In 9:16 the stage is a band; read `VerticalCtx` to stack side-by-side
   layouts, or export a `VerticalScene` that draws the whole 9:16 frame (step 6). Keep text ≥ 36 px on screen:
   `check` reads only the size literals in the source, not what a camera or a `scale()` makes of them.
5. Pull timing from data: `useSong().lineById["ch1-01"].words[0].t`, `grid.bar(k)`, `grid.pulse(T)`.
6. **A peak plays out inside one shot.** Cut to the shot that shows it before it starts, and give it 0.5–0.7 s with
   an overshoot. In one video a sunrise leap ran in the shot before a cut and was 98 % done when the wide came in, so
   it was never seen moving: a high finding in two rounds. `span.shotFrom` and `span.shotTo` say whether the event
   lies inside the shot on screen. Start it on its word: a reveal that lit 0.6–0.9 s after its word read as late.
7. **Nothing moves by itself.** A prop that moves has a hand, wing or paw carrying it the whole way, the prop drawn at
   the hand (`arm()` to the prop): a stamp that flew to a window while the stamper's hands stayed at her chest, a tie
   that leapt out of a box over the hero's head and a string that tied itself with twinkles drew high and medium
   findings in both review rounds of one video. Lids, flaps and doors are opened and shut by someone, on screen.
8. **No framing twice in a row, in 9:16 too.** Boards in a row that film alike places (the same tower against the
   same hills) each need a composition of their own in the tall frame as well: in one short three boards' `tall`
   framings were nearly one framing, about 5 s with no new picture, and the cut between two of them jumped like a
   skipped frame. The render's log names such a cut only between boards that film one world.
9. **A wash over the frame keeps the hero's colour.** A memory tint turned one red hero into a brown turkey, a dim
   grey scrim made him brown and a gold sunrise wash made him salmon; reviewers flagged each. Keep washes light, or
   draw the hero over them.

Typecheck (`npx tsc --noEmit` in `<work>/video`), then look at stills of the new section before rendering video. A
contact sheet draws the scene at many song times in one render, each frame labelled with its time: write its props
into `<work>/video/sheet.json`, such as `{"times": [33.1, 34.6, 36.2, 37.7]}` (`"cols"`: frames per row;
`"vertical": true`: the 9:16 frame), and run this in `<work>/video`. It draws the bare scene, for scene work; once
there is a video, `song2mv sheet` shows it as rendered (step 5):

```bash
node render.mjs ../mv.json --composition Contact --props sheet.json
```

A sheet draws every tile in one page, where an SVG id names one definition for all of them: a gradient, clip or filter
that changes with T needs T in its id (`id={"glow-" + Math.round(T * 100)}`), or every tile shows the first tile's.

**Before the first full render, look closer.** A whole frame on a sheet hides rough lines. `"crop": [x, y, w, h]`
shows only that region of the frame (its pixels: 1920×1080, or 1080×1920 with `"vertical"`), scaled to the tile
width: `"cols"` sets the zoom and each label shows it. Make one crop sheet per character and per big-type moment, at
1× or more, and fix rough lines, seams, gaps between parts and clipped text. Judge soft glows at 1×: above it the
browser cuts a wide glow (the kit's 90 px text glow) with hard edges the video does not have.

```bash
node render.mjs ../mv.json --composition Contact --props hero.json --name hero   # hero.json: {"times": [33.1, 41.2, 52], "cols": 3, "crop": [700, 380, 312, 400]}, 2×
```

## 5. Render and check

Measure the final render’s elapsed time as it runs and save it in the [delivery notes](#7-deliver).

Iterate on drafts:

```bash
song2mv render <work>/mv.json --template <work>/video --from A --to B --draft --json
song2mv check <video> --song <work>/mv.json --src "<work>/video/src/scenes/**/*.tsx" --json > <work>/check.json
song2mv sheet <video> --cuts <work>/check.json
```

A draft is the video at 10 fps and half size (960×540), enough for `check`, which measures 10 frames a second at
320×180: 30 s of a paper-cut scene renders in 15 s instead of 55–70 s at full size (and about 2.5 min as the finished
video), and `check` gives it the same passes, fails and cuts as the full render. Per-line motion is up to 0.3 higher
at full size, never lower (a line that opens on a cut can differ by about 1), so a draft's `warnings` name the lines
within 0.3 under `motion.max`: bring them lower, or the full render may fail them (a line at 8.94 in a grainy draft
measured 9.20 at full size). When the stretch passes, render it once without `--draft` and check that too; the user
only ever sees full renders, since a draft looks choppy and soft.
Before that full render, look at a few frames at full size (`--still T` renders one): a contact sheet's small tiles
hid a scene drawn twice, a band across the picture that cost one trial its final render.
Run one full-size render, still or sync at a time: each uses every core, so two at once each take about twice as
long. Keep the computer awake through a render: both final renders that hung here (two songs at once, ten minutes
in; one alone, at 79 % after half an hour) stopped the minute a laptop's lid was closed on battery, and the Mac's sleep
killed Chrome's tabs. `render` now keeps a Mac awake (with the lid closed too, on power), renders a video in chunks
of 900 frames, each with a Chrome of its own, and renders a chunk again after the computer slept, after Chrome
crashed, or when no frame has come for `SONG2MV_STALL` seconds (180); it says which. A render that stops anyway
fails with an error naming the frame, instead of waiting.
A video render prints the first time each arm drawn with the kit's `arm()` shows a fault a viewer would see
(`arm: WHO: FAULT at T s`), and `render --json` lists them, with the storyboard's warnings, under `warnings`; a
still prints neither. A video render also looks at every frame and prints, once for each line sung, the first time
a face (`data-face`) is covered by a `data-over` element drawn after it (`face: WHO: covered by WHAT (LINE) at T s`),
a face is cut by the frame's edge (`face: WHO: cut by the frame (LINE) at T s`) or text is
(`text: WHAT: cut by the frame (LINE) at T s`), and, for figures marked as `src/kit/bodycheck.tsx` says, a bone
longer than its rig, two parts that must touch drawn apart or a close-up off its standing rig's proportions
(`limb: …`, `contact: … by N px`, `proportions: …`, each with `(LINE) at T s`). `(LINE, 9:16)` is the short, whose band shows the stage's middle
74 % (x 250 to 1670): a head near the stage's side is cut there, and only a `VerticalScene` or `tall` framings clear it. A figure
wholly off the frame says nothing. The time is the first frame the render met, within a second of the start. About
21 of the 33 high-severity findings blind reviewers made in three Sonnet videos were a face covered or cut, and 4
more text cut; the check misses what nobody marked, such as a prop over a mouth. Fix each and render again until
none is left, or tell the reviewers why it looks right (a figure walking in is cut for a moment).
Use the path in `render --json`'s `outputs` for `<video>`. Both commands read the start time from its name.
For a renamed clip, give `check` its original `--from`. A clip starting at 36.6 s had no measurable lines
when checked from zero. At the correct start it had three. `--src` should cover only scene files. Keep
contact sheets outside `src/scenes/`. Fix every FAIL, re-measure, and say which numbers moved. Checks under `skipped`
did not run on this stretch; they did not pass. If a FAIL is the ruler's fault (a deliberately still, quiet
intro line), copy the goals file, add the line id to `motion.quiet_allow`, pass `--goals` and tell the user why —
don't quietly bend the goals.

Each failing line says where: the stretch measured, the cuts in it, and the part under the goal (a still or empty
line) or the biggest change and the motion without the cuts (a frantic line). Change that moment, not the whole scene.
In a pixel scene a whole-pixel camera step (`pixel.cameraAt`) can count as a cut, in the list and in that motion.

**Look at what you rendered.** `song2mv sheet` tiles the video's own frames into a PNG, captions, title and strips
included, each labelled with its song time and the line sung then (or the section between lines). With `--cuts` it
reuses the saved check's start and song. It samples 0.3 s into each shot or midway through shorter shots. `--every S`
takes one from the middle of every S seconds, `--times` the song times you list, `--lines` one in the last word of
each line id you list, and `--crop X,Y,W,H` zooms into one region as `Contact`'s `crop` does. A long sheet goes on
more pages, all listed in `outputs` (`--json`): look at every page. No number catches two lyric lines on screen at
once, a caption over big type or a cut-off title; a sheet does. Make one of every full render too (`--every 3 --song
<work>/mv.json`), and one of the lyric map's lines (`--lines` with their ids): each frame must show its row's
picture, or the line's joke is not in the video. The frame is in the line's last word, where an event on a late key
word has landed: in one run the lines' middle frames showed the pictures of 26 of 32 rows, frames on the key words all
32.

- **Held shots** measure still; a slow drift (the shot's `to`) keeps one alive. On one pixel street a 4–6 pixel drift
  over a 2–3 s close-up measured 2–5; a 14-pixel drift measured up to 16 (frantic). A small thing moving across a
  wide shot measures still too (a car crossing a street measured 0.14): frame it closer or pan with it. Fine
  high-contrast detail (window grids, railings, stripes, stair treads) measures as motion under any drift: over one
  brownstone street the planner's drift alone measured 8–9 on most verse lines, and `check` says "the whole frame
  changes" when such a line is frantic without a cut. Draw that detail coarser or lower in contrast, or calm the
  drift: `drift: 0.5` on the street's boards (`planShots(…, { drift })`) took its verse lines from 5.4 to 3.6 on
  average, none of them still. In one 3D video, low cameras moving with a walk past a hedge and over a path strewn
  with leaves measured 13–26 on four verse lines, a still camera by the hero's shoe and one 3 m behind him 6.7; the
  rain there, dashes that jump every frame, made only 10–19 % of that motion (measured by taking out what changes
  every frame with a median of three frames).
- **Shot variety.** `check` does not see a shot coming back: one video cut back to the same wide street shot about
  30 times. The `--cuts` sheet has a frame of every shot. A shot that continues across neighbouring tiles is one shot;
  reframe a framing that returns after other shots.
- **Dense lines** (a line every 1.5 s or less, as in rap): don't cut on every line of a mid section. A short line
  that holds two cuts reads frantic, and even spacing fails `cuts.rhythm`; cut every 2–3 lines, unevenly, and keep
  the fast cutting for hot sections (`planShots` does all this). Big type that changes on every line counts as a cut,
  and so does a large transform such as a flip; a reframe of a flat or dark set may not, so change the set or its
  palette between shots. `cuts.max_gap` names the sudden changes in each long stretch that did not count as a cut,
  with their correlation (a cut is under 0.62) and difference (over 2.5): a high correlation is a reframe too alike to count, a
  low difference one too dim. A thermal-camera board's two framings left one run 8.5 s without a cut; on a made-up
  frame like it, a 10 px reframe measured correlation 0.85. Cut a 16th before a line's first word or on it, not just after it: `check` counts that cut
  as the line's own, not as motion in the line before.
- **Fast change inside one shot** measures frantic without any cut. In one video a rewind gag that flipped between
  old frames measured 29.5 (goal ≤ 9) and one crossfade under a slow scan bar 4.7; a windmill spinning in a close
  shot 14.2, and filmed wide at 70° a second 5.5; a wobbling stack of burgers with new ones popping in 14.5, and the
  stack still with one burger held up per line (`drift: 0.5`) 6.8. Keep the gag and slow its motion: the line still
  needs its event.

**Review it like a viewer, with fresh eyes.** `check` measures motion, cuts and coverage; it does not see an arm
folded into a V. In the two videos that taught this, six reviewer agents, about 20 minutes each, found about 120
defects after every check had passed, such as arms folded into a V and faces cut at the eyes by the frame's edge
(`briefs/review.md` lists what they look for). Before you deliver a full render:

- Start fresh agents with `briefs/review.md` (copy it into the work folder and fill in its `TODO`s), as many as the
  quality level says (the table at the top). At medium, one per two minutes of video. At high and max, one per minute
  or two, one for the characters (every pose and prop the scenes use, at 1:1) and one per short; at max, in the first
  round, also one per lens over the whole video. At high and max, give each short its reviewer from the first round,
  against the safe box: in one video the shorts were first reviewed in the second round, and their two reviewers found
  three high- and eleven medium-severity faults the 16:9 reviewers had not looked for (a close-up under the apps' text,
  a hook frame half empty floor, the heroine out of the short for 4 s of the climax, the end fade over the last gag).
  Each crops every figure at 1:1, edits nothing and reports with severities. Give whatever a reviewer did not cover to a
  new reviewer before you fix.
- Fix every high- and medium-severity finding and render again. At high and max, give the changed stretches to a new
  reviewer once; at max, once more if that reviewer found a high-severity finding. List what is left when you
  deliver. A pose a reviewer flags is usually its piece's fault: fix it in the piece, and every board that uses it is
  fixed, and changed, since a piece's anchors
  place other figures too. In one video, a fix that moved a toddler's hand-hold out to her side moved her teacher out
  of the doorway in three other shots. So render a draft of the whole video before you fix
  (`song2mv render <work>/mv.json --template <work>/video --draft --name before`) and again after (`--name after`),
  and run `song2mv diff <work>/renders/before-16x9-draft.mp4 <work>/renders/after-16x9-draft.mp4 --song <work>/mv.json`:
  it lists every stretch that changed, a shot at a time, and draws each before and after on a sheet, the change
  outlined. Look at every stretch the fix was not meant to touch; these are the changed stretches to give the reviewer.
  A piece fix that needs the scenes to pass something new (a prop, a hand target, a held prop moved into the piece)
  shows only once they do: have the painter list those scene changes as a patch, and apply it to every section file
  before the render. In one video 4 of a character's 6 fixes in a round, and 2 of another's, waited on such a pass.
- Without agents of your own, review it yourself with the same brief once the build is done, a stretch at a time,
  every crop as if someone else had drawn it, or ask the user to give the brief to a second session.
- Check every fix yourself in consecutive frames of the new render, beside the same frames of the old one, before
  you report it fixed. A fixer's report is a claim: in one video two fixes reported done were not in the render (a
  face sliding during a lift, its crops identical to the render before, and a far hand still a waving pad).

**Passing is necessary, not proof of fun.** After the numbers pass, send the user a clip of the full render and ask
what is boring. Their answer outranks the check. One video passed 10/10 after four review rounds and about 150 fixes
and was rejected on first viewing, for three things no defect lens looks for: a hero who was not cute, a head turn
that slid, a dull story. Its remake started over from a design sheet and a storyboard the user approved (step 3),
kept the timing and restyled some sets and props, redrew every character, and was reviewed for appeal as well as
defects.

## 6. Shorts (9:16)

Pick each short's stretch (the set and its lengths are below; the hook is usually the first chorus) in the song map
before the build (step 3), so the builder
of that stretch frames it. The first two seconds decide whether people stay: start on the hit and use `--hold` so the
first frame shows the payoff fully drawn; check it with `--still` at from + hold.

```bash
song2mv render <work>/mv.json --template <work>/video --from <hit> --to <+33> --aspect 9x16 --hold <s>
```

**Several shorts per song, not one.** One channel's viewers watched its shorts and rarely opened the full video;
that is the usual case, so treat the shorts as what most people see. For one song the user approved a set, all cut
from the finished 9:16 render without a new render: a climax short of 45–60 s (from the end of a verse through a
whole chorus), two or three of 15–40 s with one moment each, and the whole song as a vertical short, under YouTube's
3-minute limit (a 4-minute song was cut to 2:52 by joining the audio on a downbeat and holding the picture for five
frames up to its next cut; send the join to the user as an ear check). Each opens on a shot's first frame with no
title card and ends where it can loop. Spread them over one to two weeks, scheduled for the audience's evening (for
English-speaking viewers in the US, 09:00 in Korea is 19:00 on the US East Coast; 19:00 in Korea is 05:00 there).
Which length keeps viewers is not measured yet: compare "viewed vs. swiped away" and the average percentage viewed in
YouTube Studio.

A short fades picture and sound out over its last 0.5 s (`FADE_OUT`): end it with `--to` at least that long after
its last action is over. Over the 0.8 s it used to take, one short's exit gag went dark before it finished.

While you fix the short, render and check it as a draft (`--draft`), as in step 5. Review it with `briefs/review.md` as
in step 5 (at high and max from the first round), and send its faults to the builder of its stretch: they are in that
builder's `tall` framings and in text placed for 16:9, such as a sound word drawn at one place in both frames, which sat
on the heroine's head in one short.

By default the short shows `Scene` shrunk into a band, with the template's sky above and below it and the title on
top. That frame puts the template's look around every concept, and a scene that draws its own lyrics leaves the
bottom of the screen empty. To fill the phone screen instead, export a `VerticalScene` from `src/scenes/index.ts`:
a component of `T` that draws the whole 1080×1920 frame. The template then adds only the captions of lines the
scenes don't draw (on a strip of `theme.bg`, or outlined with `captionBand: false`), the flashes and the fade-out;
the background and any title are the scene's. It is usually the
same world and timing filmed for a tall frame, which `verticalView` in the kit does:

```tsx
const cam = verticalView(cameraAt(T, shots, { hits }));   // a pixel scene: pixel.cameraAt(T, shots, { px, vertical: true })
<Svg w={1080} h={1920}><g transform={cam.svg}>…the world, as drawn for 16:9…</g></Svg>
```

Where things go (`VERTICAL` in the kit has the numbers):

- **Text** inside the safe box, x 120–960, y 269–1248, clear of the app buttons and caption overlay on Reels, Shorts
  and TikTok. The template's captions take its bottom, y 1082–1240; a scene that draws its own lyrics puts them there
  too, and a title or big type at the top of the box.
- **The subject** in the picture area above the captions, y 269–1080. `verticalView` puts the view's point in its
  middle (540, 675), as large as in the 16:9 frame; pass a larger zoom to come closer. A wide shot's point is
  usually the middle of the stage, not its subject: give the tall frame's wide shots the subject's point
  (`shots.map(s => (s.zoom ?? 1) > 1.5 ? s : { ...s, x: 900, y: 820 })`), or the subject drops under the captions.
  Point a board's `tall` framings at the subject's middle too (step 4), with the starter's `tall()`, not `at()`, which
  keeps a framing on the 16:9 stage and so moves a tall frame's subject off its middle.
  A close-up shows more below its point than in 16:9, and that part sits under the captions: if it is the subject's
  body, zoom out until the subject fits above y 1080. Zoom a wide shot in until the cast fills the safe box: kept at
  their 16:9 zoom, one video's wides put the cast in the top half of both its shorts, over 40–50 % empty grass.
- **An overlay** (an inset doing the actions, a scoreboard, a logo bug) never covers a face or the action, in either
  frame. Move it to the side clear of the action, shot by shot, or move the framing, rather than hide it, and keep it
  on or off for 2 s or more, fading over 0.4 s or more: an inset back for 0.8 s between two exits read as blinking.
  Mark it `data-over`, so a render names a face under it; only a sheet shows a body or a prop under it.
- **Below y 1248** the apps cover the frame: picture only. The view keeps the frame on the stage's sides and top but
  runs on past its bottom (the kit's places end at y 1080), so draw the ground on down there, or a foreground such
  as a crowd. How far it runs on depends on the zoom: the frame ends 1245 / zoom stage px below the view's point, so
  a 2× close-up of a subject at y 760 shows only about 300 px below y 1080. Put the foreground just under y 1080, not
  350–700 px down, where only wide shots reach. The view also stops at the stage's top edge, so a subject near it
  lands above (540, 675); a scene whose background reaches above the stage passes the area it fills as `world`
  (`verticalView(cam, { world: [0, -900, 1920, Infinity] })`, or with boards
  `<Storyboard T={T} boards={BOARDS} vertical world={[0, -900, 1920, Infinity]} />`).
  Reviewers flagged a short's plain floor in its bottom third in three review rounds of one video, mostly below y 1248:
  give the ground something to look at just under y 1080, and tell the reviewers the band below y 1248 is the apps'.

A contact sheet draws the captions' top as a dashed line, and with `"vertical": true` the safe box too (a crop sheet
leaves them out): check them there before rendering the short. `check` measures the top 56 % of a short, above the
captions, also with a `VerticalScene`; a large still overlay there (a HUD, a dialogue box) hides cuts from it, so cut
between shots that look different.

## 7. Deliver

Full render(s), short(s), `song.srt` / `song.lrc`, a short list of what was hand-fixed (manual timing values, goals
changed and why) and the spots nobody has heard yet, each with its clip. Nothing from the work folder gets committed.

Keep three lines of production notes in the work folder for each finished video.

- **Models** — record the model names and the actual reasoning effort settings. Name the roles if planning, scene
  work, and review used different models.
- **Render** — record the machine or chip, OS, song2mv and renderer versions, and measured wall-clock render time.
  Label the render stages if you measured them separately.
- **Output** — record the duration, resolution, and frame rate of the delivered video.

Mark missing values as unknown. Include the three lines in the delivery summary so they can be reused in a showcase.

For uploading, ask where the user will post it:
- a platform with a size limit gets `song2mv render <work>/mv.json --template <work>/video --max-mb N`, which encodes the
  finished video again to fit and keeps its sound;
- an album or playlist page gets a square cover from `--cover T` at a title or hook frame;
- music platforms that show synced lyrics take `<work>/song.lrc` (`song.words.lrc` has word times).

A finished render is already capped at 8 Mbit/s, about 60 MB a minute at most; pass `--max-mb` when the limit is
lower than that.

For YouTube, four things the upload kit should say:
- **Everything printed in the picture is final.** A typo, a name or a title in a title card can only change by a new
  upload: check them with the user before the final render (step 3).
- **The end screen.** Its default covers the last 20 seconds. Where a punchline or the closing title falls in them,
  start it after: in one video the default would have covered the payoff, and starting it 9 seconds before the end
  kept it and the closing title clear. Prefer a template whose boxes sit at the frame's edges, and look at the frames
  under them.
- **Shorts link the full video** through "Related video", which viewers can tap. A short set as made for kids cannot
  have one, and links in a short's description cannot be tapped: put the full video's URL there anyway.
- **No caption track of the lines the picture already shows.** The template draws the lyrics into the video; a
  subtitle track of the same lines puts them on screen twice, for viewers who turn captions on, those whose
  accessibility settings keep them on, and the muted previews of a phone's home feed. One user had every such track
  taken down. Don't upload `song.srt` with the video, and once YouTube has processed it (this can take hours),
  delete the automatic captions it made: with no track of yours, they are what captions show. An automatic track
  cannot be brought back once deleted. In YouTube Studio (December 2026): the video, Languages, then the video's
  language at the top of the table opens its dialog; on the automatic subtitles' row, the ⋮ menu, Delete, then
  Update to save. Not "Edit subtitles": it turns the automatic track into a manual one. A video whose language is not
  set shows only "Set language" there, so set it first. The watch page's caption tracks show what is left (`kind:
  asr` is an automatic one). Subtitles in another language are the user's call.

**Give back what other songs can use.** Look over what you drew for the video. Some pieces are generic, not tied to
this song: an object, a pose, a place, a style pack. Offer those to the user as a pull request to song2mv, following
`CONTRIBUTING.md` ("Adding an asset or a style pack"): original drawings, no media files, the kit's rules, a gallery
tile and a still. Open it only if the user agrees, and leave the song, its lyrics and its own scenes out. Give back
what the video taught as well: what the user found fun or dull and what fixed it, with the numbers that moved, as a
change to this skill, so the next agent starts where you finished. Describe the song in general terms and make up
the examples.


## Experimental character starters

The copied template includes `PUPPETS.md` and `FIGURES.md`. Use their galleries before adapting the original
2D artwork slots and walk, phone, bass or dance examples. `VIEWS.md` describes the kit's `skeleton`: a 3D skeleton
whose heads, hands and feet are drawn per view, for shots in depth (step 3 says when). These are experimental APIs and
may change or be removed.

For 3D support and depth with a 2D drawing, the repository's `experiments/hybrid-figure/README.md` describes a
standalone study. It is not part of a copied template or a dependency of normal lyric rendering. It contains no
song. Keep new character artwork and song timing in the work folder. Treat the study as an example to inspect,
not proof that a new proportion, costume, camera or action will work. Small improvement and removal PRs are welcome.
