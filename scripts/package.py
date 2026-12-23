"""Create an allowlisted source archive outside the checkout."""

import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

root = Path(__file__).resolve().parents[1]
patterns = """
*.md LICENSE .env.example .dockerignore .gitignore Dockerfile docker-compose.yml requirements.txt
package*.json playwright.config.js ruff.toml paths.json manage.py
config/*.py academy/**/*.py assets/*.js static/*.css static/*.svg templates/**/*.html
labs/*/manifest.json e2e/*.js scripts/*.py docs/**/*.md docs/images/*.png
.github/**/*.md .github/workflows/*.yml infrastructure/Caddyfile
""".split()
with ZipFile(sys.argv[1], "x", compression=ZIP_DEFLATED) as bundle:
    for file in sorted({file for pat in patterns for file in root.glob(pat)}):
        if file.is_symlink() or not file.resolve().is_relative_to(root):
            raise ValueError(file)
        bundle.write(file, Path("SecureCodeLabs") / file.relative_to(root))
