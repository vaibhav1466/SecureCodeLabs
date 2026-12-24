"""Optional local author check. Parse only committed-style synthetic database examples.

See CONTENT_QUALITY.md for tool prerequisites. No learner submissions are read.
"""

import json
import subprocess
import tempfile
from collections import Counter
from pathlib import Path

import tree_sitter_c_sharp
import tree_sitter_php
from tree_sitter import Language, Parser

root = Path(__file__).resolve().parents[1]
checks = root / "dist/checks"
parsers = {
    "cs": Parser(Language(tree_sitter_c_sharp.language())),
    "php": Parser(Language(tree_sitter_php.language_php())),
}


def run(args, source=None):
    subprocess.run(
        args,
        input=source,
        text=True,
        check=True,
        stdout=subprocess.DEVNULL if args[0] == "gofmt" else None,
    )


with tempfile.TemporaryDirectory(dir=checks) as directory:
    work = Path(directory)
    counts = Counter()
    paths = json.loads((root / "paths.json").read_text())
    for name, ids in paths.items():
        if not name.endswith(" database security") or name.startswith("Python"):
            continue
        for slug in ids:
            lab = json.loads((root / "labs" / slug / "manifest.json").read_text())
            filename, source = next(iter(lab["files"].items()))
            ext = filename.split(".")[-1]
            if source != lab["reference_code"]:
                raise ValueError(f"Also check the separate solution in {slug}")
            counts[ext] += 1
            if ext == "js":
                run(["node", "--check"], source)
            elif ext == "ts":
                (work / f"{slug}.ts").write_text(source)
            elif ext == "go":
                run(["gofmt"], "package review\n" + source)
            elif ext == "java":
                source = f"import java.sql.*; import java.util.*; class Review{counts[ext]} {{\n{source}\n}}"
                (work / f"{slug}.java").write_text(source)
            elif ext in parsers:
                if ext == "cs":
                    source = "class Service {\n" + source + "\n}"
                if parsers[ext].parse(source.encode()).root_node.has_error:
                    raise ValueError(slug)
            else:
                raise ValueError(ext)
    run(["javac", "-proc:none", "--release", "21", "-d", work, *work.glob("*.java")])
    run(
        [
            checks / "node_modules/.bin/tsc",
            "--strict",
            "--noEmit",
            "--target",
            "ES2022",
            "--module",
            "node16",
            "--typeRoots",
            checks / "node_modules/@types",
            *work.glob("*.ts"),
        ]
    )
    print(dict(counts))
