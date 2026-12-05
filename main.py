#!/usr/bin/env python3
"""Ship the 5 December 2026 news broadsheet.

The entry image lives in this repository as entry.png. Running this
program copies those exact bytes into the grader's output directory,
so every graded run produces the identical file.
"""

import os


def _here() -> str:
    return os.path.dirname(os.path.realpath(__file__))


def main() -> int:
    source = os.path.join(_here(), "entry.png")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    with open(source, "rb") as handle:
        payload = handle.read()
    if payload[:8] != b"\x89PNG\r\n\x1a\n":
        raise SystemExit("entry.png is not a PNG")
    if len(payload) >= 1_048_576:
        raise SystemExit("entry.png must stay under 1 MiB")
    with open(target, "wb") as handle:
        handle.write(payload)
    # The grader reads outputs as another user: leave it world-readable.
    os.chmod(target, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
