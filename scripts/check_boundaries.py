"""Syntax checks for local input validation and output encoding fixtures.

No imports of lesson code. See CONTENT_QUALITY.md for optional dependencies.
"""

import json
import tempfile
from collections import Counter
from pathlib import Path
from subprocess import run

import tree_sitter_c_sharp
import tree_sitter_java
import tree_sitter_php
from tree_sitter import Language, Parser

root = Path(__file__).resolve().parents[1]
checks = root / "dist/checks"
parsers = {
    "cs": Parser(Language(tree_sitter_c_sharp.language())),
    "php": Parser(Language(tree_sitter_php.language_php())),
    "java": Parser(Language(tree_sitter_java.language())),
}
counts = Counter()
pending = []
paths = json.loads((root / "paths.json").read_text())
with tempfile.TemporaryDirectory(dir=checks) as directory:
    work = Path(directory)
    for name, ids in paths.items():
        if not name.endswith((" input validation", " output encoding")):
            continue
        for slug in ids:
            if slug in {"count-contract", "display-name"}:
                continue  # Original fixtures outside the current batch
            lab = json.loads((root / "labs" / slug / "manifest.json").read_text())
            filename, source = next(iter(lab["files"].items()))
            ext = filename.split(".", 1)[1]
            if source != lab["reference_code"]:
                raise ValueError(f"Check the separate solution in {slug}")
            if ext == "go":
                run(
                    ["gofmt"],
                    input="package example\n" + source,
                    capture_output=True,
                    text=True,
                    check=True,
                )
            elif ext == "js":
                run(["node", "--check"], input=source, text=True, check=True)
            elif ext in parsers:
                if ext == "java" and not source.startswith(("import ", "class ")):
                    source = "class Example {\n" + source + "\n}"
                if ext == "cs" and not source.startswith("using "):
                    source = "class Example {\n" + source + "\n}"
                if parsers[ext].parse(source.encode()).root_node.has_error:
                    raise ValueError(slug)
            elif ext in {"ts", "tsx", "jsx", "vue", "html"}:
                (work / f"{slug}.{ext}").write_text(source)
            else:
                pending.append(slug)
                continue
            counts[ext] += 1
    run(
        [
            checks / "node_modules/.bin/tsc",
            "--strict",
            "--noEmit",
            "--experimentalDecorators",
            "--jsx",
            "react-jsx",
            "--target",
            "ES2022",
            "--module",
            "node16",
            "--typeRoots",
            checks / "node_modules/@types",
            *work.glob("*.ts"),
            *work.glob("*.tsx"),
        ],
        check=True,
    )
    run(
        [
            "node",
            "--input-type=module",
            "-e",
            """
import fs from "node:fs";
import ts from "typescript";
import {parseTemplate} from "@angular/compiler";
import {parse,compileTemplate,compileScript} from "@vue/compiler-sfc";
for (const name of fs.readdirSync(".")) {
 const text = fs.readFileSync(name,"utf8");
 let errors = [];
 if (name.endsWith(".vue")) {
   const {descriptor,errors:problems} = parse(text);
   compileScript(descriptor,{id:name});
   errors = problems.concat(compileTemplate({source:descriptor.template.content,filename:name,id:name}).errors);
 }
 if (name.endsWith(".html")) errors = parseTemplate(text,name).errors ?? [];
 if (name.endsWith(".jsx")) errors = ts.createSourceFile(name,text,ts.ScriptTarget.Latest,true,ts.ScriptKind.JSX).parseDiagnostics;
 if(errors.length) throw Error(name+" "+errors.map(e=>e.messageText||String(e)));
}
""",
        ],
        cwd=work,
        check=True,
    )
print("Parsed", sum(counts.values()), dict(counts))
print("Pending native template checks", pending)
