#!/usr/bin/env python3
"""The 3 A.M. Refactor Commit Message, in One Line.

Five candidates were scored against the judge brief (on-subject 3 a.m.
refactor commit, genuine twist, avoids the ruled-out developer lines,
cheerful overconfidence, tight enough to quote):

1. renamed every variable / temp_final_v2 load-bearing  -> best twist
2. deleted 4,000 lines / on-call engineer awake
3. billing module reads like a poem, behaves like a rumor
4. haunted function alone with its choices
5. 2019 workaround promoted to infrastructure

Candidate 1 wins: concrete artifact (temp_final_v2, 2019), three beats,
and the punchline reframes a rename as touching load-bearing code.
"""

import os
from pathlib import Path

LINE = (
    "refactor: renamed every variable to what it actually does, including "
    "temp_final_v2 from 2019, which turns out to be load-bearing in ways "
    "I now respect."
)


def output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    if os.path.isdir("/output"):
        return Path("/output")
    return Path(__file__).resolve().parent / "output"


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError(f"line is {len(LINE)} chars, must be 1-160")
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(LINE, encoding="utf-8", newline="")
    written = out_path.read_text(encoding="utf-8")
    if written != LINE or written.endswith("\n") or written != written.strip():
        raise ValueError("verification failed: entry.txt mismatch")
    print(f"Wrote {len(written)} chars to {out_path}")


if __name__ == "__main__":
    main()
