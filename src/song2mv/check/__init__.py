"""Song time shared by the video review commands."""
import os
import re

STRETCH = re.compile(r"-(?:16x9|9x16)-(\d+(?:\.\d+)?)-(?:\d+(?:\.\d+)?|end)(?:-draft)?\.mp4$")


def start_in_name(video: str) -> float | None:
    """Song time of the first frame in a NAME-ASPECT-FROM-TO.mp4 render."""
    match = STRETCH.search(os.path.basename(video))
    return float(match.group(1)) if match else None
