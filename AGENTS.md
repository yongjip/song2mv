# AGENTS.md

This repository ships `song2mv`: song in, beat-synced lyric timing (LRC, SRT, word-timed JSON) and a code-drawn
music video out. It is a command-line tool built for coding agents. Seven commands: `sync`, `beats`, `click`, `check`,
`sheet`, `diff`, `render`.
The full music-video loop, scene design included, is the skill `.claude/skills/song2mv/SKILL.md`. An installed song2mv
carries the skill and this file in its package folder `song2mv/guide/`; `song2mv --help` prints the skill's path.

**The aim:** anyone with this repository alone, through any coding agent, makes a high-quality music video quickly.
So what makes a video good is written down here, in the skill, in this file and in the kit: not kept in one agent's
memory or in notes outside the repository, where it helps nobody else.

## Start with one result

Use the latest request and the user's preferred example to state the outcome and what must stay intact.
Trace one real input to the output the user sees. Compare the simplest fix with a different approach,
including removing a step. Keep each fact in one place. Prove the smallest useful change end to end
before expanding it. Report the result, evidence and remaining uncertainty. Ask only about choices that
change the outcome. For video work, follow the moving proof in the skill.

## Using song2mv for a user

Experimental character starters are documented in the template's `PUPPETS.md`, `FIGURES.md` and `VIEWS.md` (a 3D
skeleton drawn per part and per view, for shots in depth). The separate `experiments/hybrid-figure/` study has its
own installation and checks. These are testable starting points, not stable APIs or a claim of finished animation
quality. Improve, simplify or remove them through focused PRs. Follow the skill's Production quality contract and
report frame-only or unheard review limits.

The checkpoints below don't block: show what you have with your pick and the reason in one line, and carry on; the
user can redirect. Decide timing by measurement, make the ear-check files anyway and list the unheard spots when you
deliver. Wait only for the song's rights or a lyric only the user knows, and, when the user is there to answer, for
their verdict on the hero's design sheet and the storyboard before builders start (step 5).

1. **Rights first.** Ask whose song it is and whether the user may publish a video of it (an AI music service's
   plan terms count). Never copy the song, its lyrics or renders into a repository; keep them in the work folder.
   It defaults to `./song2mv-work/<song>/`, relative to the current directory: run outside the user's repository
   or pass `--out`, and make sure `song2mv-work/` is in that repository's `.gitignore` if you work inside it.
2. **Timing.** Run `song2mv sync AUDIO --lyrics LYRICS --language CODE --title "TITLE" --json` in the background —
   three whisper runs take a few minutes on a laptop CPU. Read the JSON on stdout: `outputs` has every file path,
   `line_sources` counts the lines per source (each line's own `source` is in `lyrics.json`), `check_by_ear` lists
   the lines most likely to be wrong, and `warnings` says what to tell the user.
   If the audio has a lyrics tag (Suno writes one), `--lyrics` is optional; where a lyric sheet and the tag differ,
   `warnings` says where and which one the whisper runs support, and `off_sheet` lists words the runs hear that no
   line has: sync again with a sheet that matches what they heard. Always set `--language`. Compare the copies of a
   repeated line in `lyrics.json`: one whose word gaps differ from the others' by a second or more is likely wrong,
   also when `check_by_ear` misses it.
3. **You cannot hear the song.** Turn every judgement that needs ears into a ten-second check for the user:
   `song2mv click WORK --from A --to B --words --json` mixes clicks and word ticks over a stretch into a wav; send
   it with the question in `ask_the_listener`. Fix with `bpm`, `downbeat_mod4` and `manual` in `WORK/song.json`,
   then rerun `song2mv sync WORK/song.json` (finished whisper runs are reused; options such as `--runs 5` given
   there are saved to song.json). A `manual` pin only constrains: re-heard lines around it keep their times while
   they still fit between the pins, so pin only what is wrong.
4. **Subtitles only?** Stop after `sync` and hand over `song.srt` (video editors) or `song.lrc` / `song.words.lrc`.
   For a video made in HyperFrames or in the user's own Remotion project,
   https://github.com/yongjip/song2mv/blob/main/docs/timing-layer.md maps `lyrics.json` and `grid.json` to their
   formats.
5. **Video.** Read the skill before any scene work (`song2mv --help` prints its path): it has this order in full,
   brief templates for splitting the work among agents (`briefs/`), and the rules that keep the characters' arms,
   hands, faces and props right. `song2mv render WORK/mv.json --still T --aspect both` writes PNGs you can look at; render short stretches
   as drafts (`--from A --to B --draft`, 10 fps at half size) while working, and the finished video once without it. For
   the user's own scenes use `--template DIR` and write them in `DIR/src/scenes/`: a scene is a pure function of song
   time `T`; text pops once and then holds still; lay out on the 1920×1080 stage. First read the lyrics line by line
   into `WORK/lyrics-map.md`: every line that does something (a pun, a sound-alike, a metaphor, a parody, a list)
   gets an event on its key word and, for a sound-alike, both words as text ("knead → need"); a picture of the line's
   noun misses the joke. Show the user your reading and carry on. The skill's quality level (medium, high, max) sets
   how many agents draw and review: high unless the user asks for another (with only a weaker model, max); say which
   with the concepts and don't wait, and run every agent on the strongest model you have. Then start from a concept:
   propose two or three, in
   different art styles, as stills side by side, and pick one; the skill's step 3 lists what the user judged fun
   (reactions, faces in view, a frame that makes the everyday an event). Before the build, plan a story, not a
   picture per line: a beat sheet on one rule the story hangs on, scenes that play out with reactions, the title
   line's own moment, a rival that acts. Write the song's emotion in one line first: an understated song holds its
   shots 5–8 s on small acting slow enough to read (a breath, shoulders dropping, a slow blink), with few events and
   the face in view at each reaction, its sections set to calm in `song.json` so `check` does not ask for a cut every
   6 s; an energetic one keeps big moves on the beat. Draw the hero's design sheet in the look the user asks for, its head turns as
   drawn views a turn snaps between, never a face sliding over the head; show it with a rough storyboard. One video
   passed every check and four review rounds and was rejected for a hero that wasn't cute, a sliding head turn and a
   dull story, none of which the user had seen before the build. Play the storyboard at the song's speed, and let
   every change of who holds what, where they are and what they wear happen in sight: in a 3D video the user
   approved the storyboard as a sheet and found three such jumps only in its draft, after about 7 GPU hours of
   rendering. In 3D, fix the structure in the 3D program before the style: a floor plan of each place that never
   moves, one layout file for every cut's camera, marks and props, and a grey animatic of it with automatic checks,
   approved before acting, light and materials; in one video six builders placing their own cameras changed the
   house's size between shots. The scene kit in
   `DIR/src/kit/` (people, places, sky, objects, effects; style packs such as `paper` that put any object in another
   art style) is optional: reuse what fits the concept, change it in DIR, draw the rest. See it with
   `node render.mjs src/sample-song.json --composition Kit-Gallery` in DIR. When the video is done, offer the user
   anything generic you drew as a pull request (`CONTRIBUTING.md`), and what the video taught (what the user found
   dull, what fixed it) as a change to the skill. Remotion is not MIT — tell company users about its
   license before they rely on it.
6. **Check after every render.** `song2mv check VIDEO --song WORK/mv.json --json`. A render name supplies the
   start time. For a renamed clip, give `--from A`. Fix FAILs and
   say which numbers moved. The default goals are a starting point; if one is wrong for this song, copy the goals
   file, change it and tell the user why. Then look at the video: save that result and run
   `song2mv sheet VIDEO --cuts CHECK_JSON` for a PNG with a frame of every shot as rendered, captions included, each
   labelled with its song time and line; `--lines` with the lyric map's ids shows whether each joke made it on screen.
   Passing is necessary, not proof of fun — send a clip and ask what is
   boring. The user's answer outranks the numbers.
   For head turns, keep each facial mark attached to the same anatomical landmark across front and profile views.
   Prove the front crossing in both directions with a fixed camera and expression. Use the kit's `AnchoredCheeks`
   and `Comparison`, and [native frame review tools](docs/animation-review.md). Normal-speed viewing remains a separate
   check; frame sheets and hashes do not prove natural motion.
7. **Review before you deliver.** `check` does not see an arm folded into a V or a face cut at the eyes or covered (arms
   drawn with the kit's `arm()`, and heads and bubbles marked `data-face` and `data-over`, print their faults when
   rendered, and so do figures that touch, each hand posed by `arm()` to a point of the other figure, never by
   scaling the arm, and marked as `src/kit/bodycheck.tsx` says: clear those first). Give the
   finished render to fresh agents with the skill's `briefs/review.md`, a stretch, a lens or a short each (at high and
   max every short from the first round), defects and appeal (where a viewer gets bored, whether the key moments
   land big) alike, as many as the quality level says, or review it yourself with that brief, crop
   by crop, when you cannot start agents. Fix every high- and medium-severity finding and have the fixed stretches
   looked at again, for as many rounds as the level says. In two videos this found about 120 defects after every check
   had passed. A fix in a character piece moves every shot that uses it: render a draft of the whole video before and
   after each round of fixes and look at every stretch `song2mv diff BEFORE AFTER` lists.
8. **Every command takes `--json`.** Progress goes to stderr, stdout carries one object with `schema_version` and
   `ok`. Exit code 2 is an error: read `error.message` and do what `error.hint` says. Exit code 1 only means `check`
   found a failing check. Check `schema_version` before relying on field names (docs/contract.md).

## Changing this repository

1. **What a video teaches goes into the repository, in the same change.** A user's verdict on what was fun or dull,
   the cause of a failure, the numbers measured before and after a fix: write it into `.claude/skills/song2mv/SKILL.md`
   where an agent will need it, and in short into "Using song2mv for a user" above when every agent must follow it; a
   pattern that several songs repeat becomes kit code. Give the evidence (the runs compared, the numbers), describe the
   song only in general terms and make up the examples: never its lyrics.
2. Keep the public grammar small: seven commands. Before adding a command, flag, config key or output file, apply
   the admission test in `docs/product-scope.md` and prefer extending an existing one.
3. Every `--json` result and every output file in `docs/contract.md` is stamped by `song2mv.contract.stamp`. An
   incompatible change bumps `SCHEMA_VERSION`, updates `docs/contract.md` and gets a `CHANGELOG.md` entry.
4. Add your `CHANGELOG.md` entry under `## Unreleased`. Do not bump the version outside a release-preparation change.
5. Heavy dependencies stay optional (extras `beats`, `sync`). `song2mv --help` and `song2mv check` must work with
   only numpy installed; import heavy modules inside the command that needs them.
6. Before committing: `ruff check src tests` and `pytest -q` in the activated `.venv` (or `uv run --no-sync …`).
   Tests build synthetic audio and video; never add songs, lyrics, renders or other media to the repository.
7. Pin a dependency upper bound only with a comment that says what broke (see `av<19` in pyproject.toml).
8. Write everything in English: code, docs, test data, messages and commits. Write a non-Latin character range in
   a regex as escapes (`\uac00-\ud7af`).
9. Add a comment only when the code cannot say it; prefer clear names and types.
10. Read `CONTRIBUTING.md` before you commit: it says how a change lands on `main`.
