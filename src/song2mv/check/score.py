"""Check a rendered music / lyric video against goals: measure the mp4 per sung line.

What it catches is the floor, not the fun: lines sung over a frozen picture, empty black screens, a second
chorus that looks like the first, long stretches without a cut. A coding agent cannot watch the video, so these
numbers tell it where to look. Passing is necessary, not proof of fun — a person still judges that.

Measures, per sung line (from the song's mv.json):
  motion     — mean frame difference (is anything moving?)
  coverage   — share of lit pixels (is the screen empty?)
  variation  — repeated sections (chorus 1 vs chorus 2) should not look the same
  cuts       — uneven cut rhythm inside verses; no long stretch without a cut
  text       — no tiny font sizes in scene sources (only with --src)

The default goals.json is a starting point measured on one video. Copy it, adjust it to your song and say why;
a goals file of your own only needs the values it changes. Checks that cannot run on this stretch (no repeated
section, too few cuts, no --src) are listed under "skipped". Needs ffmpeg and numpy. Exit code 0 only when every
check passes.

  python -m song2mv.check.score out/my-song-16x9.mp4 --song work/my-song/mv.json [--from 92 --to 102]
"""
from __future__ import annotations

import argparse
import glob
import json
import math
import os
import re
import subprocess
import sys
from dataclasses import dataclass

import numpy as np

from ..contract import load_mv, stamp
from ..errors import Song2mvError
from . import start_in_name

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_GOALS = os.path.join(HERE, "goals.json")
# A full render measures each line's motion up to this much higher than its draft (half size, 10 fps), never lower:
# it keeps more fine detail, such as grain (+0.27 on one grain-heavy video, +0.00–0.09 on a flat one)
DRAFT_SPREAD = 0.3
# A cut is a frame that correlates with the one before under CUT_CORR and differs from it by over CUT_DIFF on average:
# real cuts measured under 0.6, changes within a shot 0.70 at their 5th percentile
CUT_CORR, CUT_DIFF = 0.62, 2.5
# A frame pair that changes this much more than both pairs beside it changes at once, as a cut or a reframe does;
# motion, a fade and a one-frame flash change neighbouring pairs alike
JUMP = 1.0


def load_lines(song: dict) -> list[dict]:
    kind = {s["id"]: s["kind"] for s in song["sections"]}
    rows = sorted(song["lines"], key=lambda r: r["start"])
    out = []
    for k, r in enumerate(rows):
        nxt = rows[k + 1]["start"] if k + 1 < len(rows) else song["duration"]
        out.append({"id": r["id"], "sec": r["section"], "kind": kind.get(r["section"], "mid"), "start": r["start"],
                    "end": max(min(r["end"], nxt), r["start"] + 1.5), "text": r["text"]})
    return out


def probe_size(mp4: str) -> tuple[int, int]:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", mp4],
                       capture_output=True, text=True)
    try:
        w, h = r.stdout.strip().split(",")[:2]
        return int(w), int(h)
    except ValueError:
        detail = (r.stderr.strip().splitlines() or ["no video stream"])[-1]
        raise Song2mvError(f"ffprobe could not read a video stream from {mp4}: {detail}") from None


def decode_gray(mp4: str, W: int, H: int) -> np.ndarray:
    """Frame k is the picture at k / 10 s: ffmpeg's default rounding would take the one 1/30 s later from a 30 fps video,
    so a draft rendered at 10 fps would be measured on other frames than its full render."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", mp4, "-vf", f"fps=10:round=up,scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                       capture_output=True)
    n = len(r.stdout) // (W * H)
    if n < 2:
        detail = (r.stderr.decode(errors="replace").strip().splitlines() or ["no frames"])[-1]
        raise Song2mvError(f"{mp4} has no frames to measure: {detail}")
    return np.frombuffer(r.stdout[: n * W * H], np.uint8).reshape(n, H, W).astype(np.int16)


FONT_SIZE = re.compile(r"\bfontSize\s*[:=]\s*\{?\s*[\"']?(\d+)(?![\d.])"
                       r"|<(?:comic\.)?(?:Slam|Quiet|Captions|Balloon|Caption|Sfx)\b[^>]*?\bsize=\{?\s*[\"']?(\d+)(?![\d.])")


def lint_text(pattern: str, min_px: int) -> tuple[int, list[int], list[str]]:
    """Font sizes in scene sources, `fontSize` and `size` on the kit's text: (files, sizes, offenders)."""
    files = glob.glob(pattern, recursive=True)
    sizes, offenders = [], []
    for f in files:
        src = open(f, encoding="utf-8").read()
        for m in FONT_SIZE.finditer(src):
            px = int(m.group(1) or m.group(2))
            sizes.append(px)
            if px < min_px:
                offenders.append(f"{f}:{src[: m.start()].count(chr(10)) + 1} {px}px")
    return len(files), sizes, offenders


def load_goals(path: str | None) -> dict:
    """The bundled goals, with a goals file of your own laid over them: it only needs the values it changes."""
    goals = json.load(open(DEFAULT_GOALS, encoding="utf-8"))
    if path:
        try:
            mine = json.load(open(path, encoding="utf-8-sig"))
        except FileNotFoundError:
            raise Song2mvError(f"goals file not found: {path}") from None
        except ValueError as e:
            raise Song2mvError(f"{path} is not valid JSON: {e}") from None
        for k, v in mine.items():
            if isinstance(v, dict) and isinstance(goals.get(k), dict):
                goals[k].update(v)
            else:
                goals[k] = v
    return goals


@dataclass
class Video:
    """A video measured in song time, from its first frame (t0) to t_end, ten frames a second. Per frame: the gray
    picture above the captions (body), its change from the frame before (diff), its correlation with it (corr) and its
    lit share (cover); the cut frames; each sung line with its mean motion and coverage (per) and the frames it is
    measured on (span)."""
    t0: float
    t_end: float
    size: tuple[int, int]
    body: np.ndarray
    diff: np.ndarray
    corr: np.ndarray
    cover: np.ndarray
    raw_cuts: set[int]  # frames that look like a cut, before cuts within 0.3 s count once
    cut_idx: list[int]
    cut_t: list[float]
    lines: list[dict]
    per: list[tuple[dict, float, float]]
    span: dict[str, tuple[int, int]]  # line id → (i0, i1): measured on diff[i0:i1], frames i0 … i1

    def idx(self, t: float) -> int:
        return int(round((t - self.t0) * 10))

    def song_t(self, i: int) -> float:
        return round(self.t0 + i / 10, 2)


def measure(mp4: str, song: dict, goals: dict, t0: float, t1: float | None, warnings: list[str]) -> Video:
    vw, vh = probe_size(mp4)
    portrait = vh > vw
    W, H = (180, 320) if portrait else (320, 180)
    body_frac = goals["frame"]["body_frac_9x16" if portrait else "body_frac_16x9"]
    F = decode_gray(mp4, W, H)
    # the measured stretch, in song time: from the video's first frame to its last (or --to, if earlier)
    video_end = t0 + len(F) / 10
    if t1 is not None and t1 > video_end + 0.5:
        warnings.append(f"--to {t1:g} is after the video's end (song time {video_end:.1f} s); measured up to there")
    t_end = min(video_end if t1 is None else t1, video_end, float(song["duration"]))
    F = F[:max(0, math.ceil(round((t_end - t0) * 10, 6)))]
    lines = [r for r in load_lines(song) if r["start"] >= t0 and r["end"] <= t_end + 0.01]

    body = F[:, : int(H * body_frac), :]
    diff = np.abs(np.diff(body, axis=0)).mean(axis=(1, 2))
    cover = (body > 40).mean(axis=(1, 2))
    idx = lambda t: int(round((t - t0) * 10))  # noqa: E731

    # cuts: a cut is a frame whose correlation with the previous one collapses
    small = body[:, ::2, ::2].astype(np.float32)
    small -= small.mean(axis=(1, 2), keepdims=True)
    num = (small[1:] * small[:-1]).sum(axis=(1, 2))
    den = np.sqrt((small[1:] ** 2).sum(axis=(1, 2)) * (small[:-1] ** 2).sum(axis=(1, 2))) + 1e-6
    corr = num / den
    # pair k is frames (k, k+1); the cut is at k+1
    raw = [k + 1 for k in range(len(diff)) if corr[k] < CUT_CORR and diff[k] > CUT_DIFF]
    cut_idx: list[int] = []
    for i in raw:  # cuts within 0.3 s count once
        if not cut_idx or i - cut_idx[-1] > 3:
            cut_idx.append(i)
    cut_t = [t0 + i / 10 for i in cut_idx]

    # A line sung into the next section is measured up to that section's start, or up to the last cut in the beat
    # before it: a scene hits the downbeat it hears, which can lead mv.json's bar line.
    beat = song.get("grid", {}).get("beat", 0.5)
    ordered = sorted(song["sections"], key=lambda s: s["start"])
    stop = {}  # section id → the first frame change (index into diff) that belongs to the next section
    for s, nxt in zip(ordered, ordered[1:]):
        hits = [t for t in cut_t if nxt["start"] - beat <= t <= nxt["start"]]
        stop[s["id"]] = math.ceil(round(((hits[-1] if hits else nxt["start"]) - t0) * 10, 6)) - 1

    raw_cuts = set(raw)
    starts = sorted(r["start"] for r in load_lines(song))
    per = []
    span = {}
    for r in lines:
        i0, i1 = idx(r["start"]), min(len(diff), idx(r["end"]), stop.get(r["sec"], len(diff)))
        if i0 + 1 in raw_cuts:  # a cut on the line's first word opens its shot
            i0 += 1
        nxt = next((t for t in starts if t > r["start"]), None)
        if nxt is not None:  # a cut from just before the next line's first word on is the next line's
            i1 = min([i1] + [c - 1 for c in raw_cuts if i0 < c <= i1 and t0 + c / 10 >= nxt - 0.2])
        if i1 - i0 < 3:
            continue
        per.append((r, float(diff[i0:i1].mean()), float(cover[i0:i1].mean())))
        span[r["id"]] = (i0, i1)
    if not per:
        raise Song2mvError(f"no sung line lies inside song time {t0:g}–{t_end:.1f} s, so there is nothing to measure",
                           hint="--from is the song time of the video's first frame (the --from it was rendered with)")
    return Video(t0, t_end, (vw, vh), body, diff, corr, cover, raw_cuts, cut_idx, cut_t, lines, per, span)


# Every result: ok, value (the measured number), goal ({"min": x} or {"max": x}), msg. Per-line checks count the failing
# lines (goal: none) and list each with its own value and goal.
def put(results: dict, name: str, ok, value, goal: dict, msg, **detail) -> None:
    results[name] = {"ok": bool(ok), "value": value, "goal": goal, "msg": str(msg), **detail}


def failing(rows: list[dict]) -> list[tuple]:
    return [(x["id"], x["value"]) for x in rows][:12]


def under_goal(series: np.ndarray, i0: int, i1: int, goal: float) -> tuple[int, int, float]:
    """The longest part of series[i0:i1] whose every second (all of it, when shorter) is under the goal, or else
    its lowest second, without the frames at its ends that reach the goal: (first index, end index, mean)."""
    n = min(10, i1 - i0)
    c = np.cumsum(np.r_[0.0, series[i0:i1]])
    means = (c[n:] - c[:-n]) / n
    a = b = int(np.argmin(means))  # first and last one-second window of the stretch
    start = None
    for k, m in enumerate([*means, np.inf]):
        if m < goal and start is None:
            start = k
        elif m >= goal and start is not None:
            if k - 1 - start > b - a:
                a, b = start, k - 1
            start = None
    lo, hi = i0 + a, i0 + b + n
    while hi - lo > 1 and series[lo] >= goal:
        lo += 1
    while hi - lo > 1 and series[hi - 1] >= goal:
        hi -= 1
    return lo, hi, float(series[lo:hi].mean())


def whole_frame(body: np.ndarray, i0: int, i1: int) -> bool:
    """Whether a line's change covers the frame: in most frames, 70 % of a 4×8 grid's cells change by at least half
    the mean (a camera move over fine detail, a flicker), not one part of it (a mover)"""
    d = np.abs(np.diff(body[i0:i1 + 1], axis=0))
    cells = np.stack([c.mean(axis=(1, 2)) for band in np.array_split(d, 4, axis=1) for c in np.array_split(band, 8, axis=2)], 1)
    return float(np.median((cells >= cells.mean(axis=1, keepdims=True) / 2).mean(axis=1))) >= 0.7


def where(v: Video, x: dict, name: str) -> dict:
    """Where a failing line failed: its measured stretch, the cuts in it, and the part or moment behind the number."""
    i0, i1 = v.span[x["id"]]
    cuts = [i for i in v.cut_idx if i0 < i <= i1]
    x.update({"from": v.song_t(i0), "to": v.song_t(i1), "cuts": [v.song_t(i) for i in cuts]})
    (bound, goal), = x["goal"].items()
    said = [f"{v.song_t(i0):.1f}–{v.song_t(i1):.1f} s: {x['value']} (goal {'≥' if bound == 'min' else '≤'} {goal})"]
    if name == "motion.max":
        k = i0 + int(np.argmax(v.diff[i0:i1]))
        rest = [v.diff[j] for j in range(i0, i1) if j + 1 not in v.raw_cuts]
        x["peak"] = {"t": v.song_t(k + 1), "value": round(float(v.diff[k]), 2)}
        x["without_cuts"] = round(float(np.mean(rest)) if rest else 0.0, 2)
        said.append(f"biggest change at {v.song_t(k + 1):.1f} s ({v.diff[k]:.1f}{', a cut' if k + 1 in v.raw_cuts else ''})")
    else:
        series, word, digits = (v.diff, "still", 2) if name == "motion.min" else (v.cover, "empty", 3)
        a, b, m = under_goal(series, i0, i1, goal)
        x["stretch"] = {"from": v.song_t(a), "to": v.song_t(b), "value": round(m, digits)}
        said.append(f"{word} throughout" if (a, b) == (i0, i1) else f"{word} {v.song_t(a):.1f}–{v.song_t(b):.1f} s ({m:.{digits}f})")
    said.append("cuts at " + ", ".join(f"{v.song_t(i):.1f}" for i in cuts) if cuts else "no cut")
    if name == "motion.max" and cuts:
        said.append(f"{x['without_cuts']} without the cuts")
    elif name == "motion.max" and whole_frame(v.body, i0, i1):
        said.append("the whole frame changes, as under a camera move over fine high-contrast detail")
    x["msg"] = "; ".join(said)
    return x


def check_motion(v: Video, goals: dict, results: dict, warnings: list[str]) -> None:
    g = goals["motion"]
    floor = lambda r: g["quiet_min"] if r["kind"] in g["quiet_kinds"] or r["id"] in g["quiet_allow"] else g["min_per_line"]  # noqa: E731
    low = [where(v, {"id": r["id"], "value": round(m, 2), "goal": {"min": floor(r)}}, "motion.min") for r, m, c in v.per if m < floor(r)]
    high = [where(v, {"id": r["id"], "value": round(m, 2), "goal": {"max": g["max_per_line"]}}, "motion.max")
            for r, m, c in v.per if r["kind"] in g["max_kinds"] and m > g["max_per_line"]]
    put(results, "motion.min", not low, len(low), {"max": 0}, f"{len(low)} still lines {failing(low)}", lines=low)
    put(results, "motion.max", not high, len(high), {"max": 0}, f"{len(high)} frantic lines {failing(high)}", lines=high)
    if max(v.size) <= 960:
        near = [f"{r['id']} {m:.2f}" for r, m, c in v.per
                if r["kind"] in g["max_kinds"] and g["max_per_line"] - DRAFT_SPREAD < m <= g["max_per_line"]]
        if near:
            warnings.append(f"motion near the goal (≤ {g['max_per_line']}) in this draft: {', '.join(near)}. A full render "
                            f"measures up to {DRAFT_SPREAD} higher than its draft, so these may fail at full size: bring them "
                            f"{DRAFT_SPREAD} under the goal")


def check_coverage(v: Video, goals: dict, results: dict) -> None:
    gc = goals["coverage"]
    empty = [where(v, {"id": r["id"], "value": round(c, 3), "goal": {"min": gc["min_per_line"]}}, "coverage.min")
             for r, m, c in v.per if c < gc["min_per_line"]]
    med = float(np.median([c for _, _, c in v.per]))
    put(results, "coverage.min", not empty, len(empty), {"max": 0}, f"{len(empty)} empty-screen lines {failing(empty)}", lines=empty)
    put(results, "coverage.median", med >= gc["median_min"], round(med, 3), {"min": gc["median_min"]},
        f"median {med:.3f} (goal ≥ {gc['median_min']})")


def check_variation(v: Video, song: dict, goals: dict, results: dict, skipped: dict) -> None:
    """Sections whose ids differ only by the trailing number are repeats (ch1, ch2)."""
    gv = goals["variation"]
    groups: dict[str, list[str]] = {}
    for s in song["sections"]:
        if re.search(r"\d+$", s["id"]):
            groups.setdefault(re.sub(r"\d+$", "", s["id"]), []).append(s["id"])
    by_sec: dict[str, list[dict]] = {}
    for r in sorted(v.lines, key=lambda r: r["id"]):
        by_sec.setdefault(r["sec"], []).append(r)
    pairs = []
    for ids in groups.values():
        for other in ids[1:]:
            for r1, r2 in zip(by_sec.get(ids[0], []), by_sec.get(other, [])):
                cs = []
                for off in (0.5, 1.0, 1.5, 2.0):
                    i, j = v.idx(r1["start"] + off), v.idx(r2["start"] + off)
                    if not (0 <= i < len(v.body) and 0 <= j < len(v.body)):
                        continue
                    f1, f2 = v.body[i].astype(float), v.body[j].astype(float)
                    f1 -= f1.mean()
                    f2 -= f2.mean()
                    cs.append(float((f1 * f2).sum() / (np.sqrt((f1 ** 2).sum() * (f2 ** 2).sum()) + 1e-9)))
                if cs:
                    pairs.append((f"{r1['id']}~{r2['id']}", float(np.mean(cs)), "hot" in (r1["kind"], r2["kind"])))
    if not pairs:
        skipped["variation.repeats"] = "no repeated section (ch1 and ch2 …) has lines in both copies in this stretch"
        return
    # a verse may come back to the same place, but no chorus line may look like its first copy
    goal = gv["repeat_corr_max_mean"]
    pairs.sort(key=lambda p: -p[1])
    m = float(np.mean([c for _, c, _ in pairs]))
    hot = [(name, c) for name, c, is_hot in pairs if is_hot]
    worst = max(m, hot[0][1]) if hot else m
    chorus = f", worst chorus pair {hot[0][0]} {hot[0][1]:.2f}" if hot else ""
    shown = [(name, round(c, 2)) for name, c, _ in pairs]
    put(results, "variation.repeats", worst <= goal, round(worst, 2), {"max": goal},
        f"mean correlation {m:.2f}{chorus} (goal ≤ {goal}); worst first {shown[:8]}", pairs=shown)


def check_cuts(v: Video, song: dict, goals: dict, results: dict, skipped: dict) -> None:
    """Cuts are uneven inside cv_kinds sections, and never too far apart."""
    gk = goals["cuts"]
    for s in song["sections"]:
        if s["kind"] not in gk["cv_kinds"] or s["end"] <= v.t0 or s["start"] >= v.t_end:
            continue
        inside = [t for t in v.cut_t if s["start"] <= t <= s["end"]]
        if len(inside) >= 4:
            iv = np.diff(inside)
            cv = float(iv.std() / iv.mean())
            put(results, f"cuts.rhythm.{s['id']}", cv >= gk["interval_cv_min"], round(cv, 2), {"min": gk["interval_cv_min"]},
                f"cut interval CV {cv:.2f} over {len(inside)} cuts (goal ≥ {gk['interval_cv_min']})")
        else:
            skipped[f"cuts.rhythm.{s['id']}"] = f"{len(inside)} cuts in this stretch of {s['id']} (the rhythm needs 4)"
    ordered = sorted(song["sections"], key=lambda s: s["start"])
    gaps, longest = [], 0.0
    edges = [v.t0] + v.cut_t + [v.t_end]
    for s0, e0 in zip(edges, edges[1:]):
        # only the parts of the stretch outside exempt sections count, each on its own
        parts: list[list[float]] = []
        for s in ordered:
            lo, hi = max(s0, s["start"]), min(e0, s["end"])
            if hi <= lo:
                continue
            if s["kind"] in gk["gap_exempt_kinds"]:
                parts.append([])
            elif parts and parts[-1]:
                parts[-1][1] = hi
            else:
                parts.append([lo, hi])
        for lo, hi in (p for p in parts if p):
            longest = max(longest, hi - lo)
            if hi - lo > gk["max_gap_sec"]:
                gaps.append((round(lo, 1), round(hi, 1)))
    msg = f"{len(gaps)} stretches over {gk['max_gap_sec']} s without a cut {gaps[:10]}"
    sudden = []  # a reframe of a smooth picture can stay too alike to count as a cut, one of a dark picture too dim
    for lo, hi in gaps[:10]:
        i0, i1 = max(0, v.idx(lo)), min(v.idx(hi), len(v.diff))
        jumps = [(v.diff[k] - max(v.diff[k - 1], v.diff[k + 1]), k) for k in range(i0 + 1, i1 - 1) if k + 1 not in v.raw_cuts]
        if jumps and max(jumps)[0] >= JUMP:
            k = max(jumps)[1]
            sudden.append(f"{v.song_t(k + 1):.1f} s (correlation {v.corr[k]:.2f}, difference {v.diff[k]:.1f})")
    if sudden:
        msg += (f"; sudden changes that did not count as a cut: {', '.join(sudden)}; a cut needs correlation under {CUT_CORR} "
                f"and difference over {CUT_DIFF}")
    put(results, "cuts.max_gap", not gaps, round(longest, 1), {"max": gk["max_gap_sec"]}, msg, gaps=gaps)


def check_text(src_glob: str | None, goals: dict, results: dict, skipped: dict) -> None:
    """Font sizes in the scene sources, only when they are given."""
    gt = goals["text"]
    if not src_glob:
        skipped["text.min_font"] = 'pass --src "DIR/src/scenes/**/*.tsx" to check font sizes in scene sources'
        return
    n_files, sizes, off = lint_text(src_glob, gt["min_font_px"])
    if not n_files:
        skipped["text.min_font"] = f"no files match {src_glob}"
        return
    put(results, "text.min_font", not off, min(sizes) if sizes else None, {"min": gt["min_font_px"]},
        f"{len(off)} sizes under {gt['min_font_px']}px {off[:10]}", offenders=off)


def print_report(v: Video, results: dict, skipped: dict, warnings: list[str], passed: int, quiet: bool) -> None:
    for w in warnings:
        print(f"  ! {w}")
    if not quiet:
        print(f"{'id':8s} {'move':>5s} {'cover':>6s}  text")
        flagged = {x["id"] for k in ("motion.min", "motion.max", "coverage.min") for x in results[k]["lines"]}
        for r, m, c in v.per:
            print(f"{r['id']:8s} {m:5.2f} {c:6.3f}  {r['text'][:28]}{' ◀' if r['id'] in flagged else ''}")
        print(f"cuts at: {[round(t, 1) for t in v.cut_t]}\n")
    for k, r in results.items():
        if not quiet or not r["ok"]:
            print(("PASS " if r["ok"] else "FAIL ") + k + " — " + r["msg"])
            for x in r.get("lines", [])[:12]:
                print(f"     {x['id']:8s} {x['msg']}")
            if len(r.get("lines", [])) > 12:
                print(f"     … and {len(r['lines']) - 12} more (--json lists every line)")
    if not quiet:
        for k, why in skipped.items():
            print(f"SKIP {k} — {why}")
    print(f"\n{passed}/{len(results)} passed (song time {v.t0:g}–{v.t_end:.1f} s)")


def score(mp4: str, song_path: str, goals_path: str | None = None, t0: float | None = None, t1: float | None = None,
          src_glob: str | None = None, quiet: bool = False, report: bool = True) -> dict:
    if t0 is None:
        t0 = start_in_name(mp4) or 0.0
    if t0 < 0 or (t1 is not None and t1 <= t0):
        raise Song2mvError(f"--from must be zero or more and --to after it (got --from {t0:g}, --to {t1})")
    goals = load_goals(goals_path)
    song = load_mv(song_path, keys=("duration", "sections", "lines"))
    warnings: list[str] = []
    v = measure(mp4, song, goals, t0, t1, warnings)
    results: dict[str, dict] = {}
    skipped: dict[str, str] = {}
    check_motion(v, goals, results, warnings)
    check_coverage(v, goals, results)
    check_variation(v, song, goals, results, skipped)
    check_cuts(v, song, goals, results, skipped)
    check_text(src_glob, goals, results, skipped)
    passed = sum(r["ok"] for r in results.values())
    if report:
        print_report(v, results, skipped, warnings, passed, quiet)
    return stamp({
        "command": "check",
        "video": os.path.abspath(mp4),
        "song": os.path.abspath(song_path),
        "goals": os.path.abspath(goals_path or DEFAULT_GOALS),
        "from": t0,
        "to": round(v.t_end, 2),
        "passed": passed,
        "total": len(results),
        "ok": passed == len(results),
        "results": results,
        "skipped": skipped,
        "per_line": [{"id": r["id"], "motion": round(m, 3), "coverage": round(c, 4)} for r, m, c in v.per],
        "cuts": [round(t, 2) for t in v.cut_t],
        "warnings": warnings,
    })


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("mp4")
    ap.add_argument("--song", required=True, help="the mv.json the video was rendered from")
    ap.add_argument("--goals", default=None)
    ap.add_argument("--from", dest="t0", type=float)
    ap.add_argument("--to", dest="t1", type=float, default=None)
    ap.add_argument("--src", default=None)
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    res = score(a.mp4, a.song, a.goals, a.t0, a.t1, a.src, a.quiet)
    sys.exit(0 if res["ok"] else 1)


if __name__ == "__main__":
    main()
