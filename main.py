"""The Useless Invention Pitch Tank entry.

Writes a single one-line pitch for a completely useless everyday
invention to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR outside
the grader). Stdlib only, deterministic, no network, no clock,
no randomness: the same line every run.
"""

import os

PITCH = (
    "Investors, meet the UmbrellaDome: an umbrella that opens only "
    "indoors, keeping your furniture bone dry while you stand "
    "outside getting soaked."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
