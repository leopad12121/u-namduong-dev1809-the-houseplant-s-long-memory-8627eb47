"""The Houseplant's Long Memory.

Writes one line, the note a neglected houseplant leaves for the person
who forgot to water it, to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/
entry.txt when set, for local validation). No network, no dependencies,
deterministic.
"""

import os

LINE = (
    "No rush \u2014 I only dropped three leaves while you were out, "
    "and the soil has been dry since Tuesday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
