#!/usr/bin/env python3
"""Print a Dockerfile that never sets USER, and compose lines that publish 0.0.0.0 or mount the docker socket."""
import sys
from pathlib import Path


def scan(path: Path):
    text = path.read_text(encoding="utf-8")
    name = path.name.lower()
    hits = []
    if name == "dockerfile" or name.endswith(".dockerfile"):
        has_user = any(line.strip().upper().startswith("USER ") for line in text.splitlines())
        if not has_user:
            hits.append(f"no USER: {path}")
    if name.endswith(".yml") or name.endswith(".yaml"):
        for n, line in enumerate(text.splitlines(), 1):
            if "0.0.0.0:" in line or "/var/run/docker.sock" in line:
                hits.append(f"{path}:{n} {line.strip()}")
    return hits


def main(argv):
    if len(argv) < 2:
        print("usage: python root-image.py <file>...", file=sys.stderr)
        return 2
    hits = []
    for arg in argv[1:]:
        hits.extend(scan(Path(arg)))
    if not hits:
        print("root-image: USER is set and no wide port or docker socket")
        return 0
    for hit in hits:
        print(hit)
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
