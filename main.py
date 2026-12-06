"""Vibe Check entrypoint — writes one line to /output/entry.txt."""

import os

# Resolve output directory: MAKEFUN_OUTPUT_DIR > OUTPUT_DIR > /output
env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
if env_dir:
    output_dir = env_dir
else:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")

# Ensure the chosen output directory exists (do not create /output itself)
if output_dir != "/output":
    os.makedirs(output_dir, exist_ok=True)

line = "BountyPilot is a customs desk for side quests: `scanner/scan.py` fingerprints bounties, `analyzer/analyze.py` flags risky ones ОПАСНО, and `profit_engine/profit_v1_3.py` won't touch wallets."

# Ensure the line is within the competition limits: 1–199 UTF-8 characters
encoded = line.encode("utf-8")
assert 1 <= len(encoded) <= 199, f"Line length {len(encoded)} out of range 1–199"

# Write atomically: temp file (world-readable) → os.replace
tmp_path = os.path.join(output_dir, ".entry.tmp")
with open(tmp_path, "w", encoding="utf-8") as f:
    f.write(line)
os.chmod(tmp_path, 0o644)
os.replace(tmp_path, os.path.join(output_dir, "entry.txt"))