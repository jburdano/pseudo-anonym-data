# src/generate_key.py
import os
import secrets
from pathlib import Path

key_path = Path.home() / ".pseudo_key"

if key_path.exists():
    raise SystemExit(f"{key_path} existiert bereits. Nichts überschrieben.")

key = secrets.token_hex(32)  # 32 Byte = 256 Bit, kryptografisch sicher

# O_EXCL verhindert Überschreiben, 0o600 setzt die Rechte beim Anlegen
fd = os.open(key_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
with os.fdopen(fd, "w") as f:
    f.write(key + "\n")

print(f"Schlüssel gespeichert unter {key_path}")
