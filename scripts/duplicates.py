"""Flag similar starter files for editorial review. No fixture execution."""

import json
from collections import defaultdict
from difflib import SequenceMatcher
from pathlib import Path

blocks = defaultdict(list)
for path in sorted(
    (Path(__file__).resolve().parents[1] / "labs").glob("*/manifest.json")
):
    lab = json.loads(path.read_text())
    source = next(iter(lab["files"].values())).split()
    groups = blocks[lab["language"]]
    for name, other in groups:
        if min(len(source), len(other)) < 0.7 * max(len(source), len(other)):
            continue
        matcher = SequenceMatcher(None, source, other, autojunk=False)
        if matcher.quick_ratio() >= 0.8 and matcher.ratio() >= 0.8:
            print(f"{name} / {lab['id']} · {matcher.ratio():.0%}")
    groups.append((lab["id"], source))
