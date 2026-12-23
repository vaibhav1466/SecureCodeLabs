"""Create a private local configuration without overwriting operator settings."""

import os
import secrets
from pathlib import Path

template = Path(".env.example").read_text()
with open(".env", "x", opener=lambda path, flags: os.open(path, flags, 0o600)) as file:
    for key in ("SECRET_KEY", "POSTGRES_PASSWORD"):
        template = template.replace(key + "=", key + "=" + secrets.token_hex(40))
    file.write(template)
