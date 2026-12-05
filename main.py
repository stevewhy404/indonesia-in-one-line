#!/usr/bin/env python3
"""Indonesia in One Line — make.fun entry.

Writes a single line promoting Indonesia to /output/entry.txt.
Deterministic: no network, no randomness, no clock, no environment
input beyond the output directory. The line is one sentence, well
under the 280-character gate.
"""

import os

ENTRY = (
    "Wake at dawn on a black-sand Bali beach, eat sate hot off the "
    "charcoal for a dollar, then climb a volcano as the mist lifts "
    "and gamelan drifts up from the village below — Indonesia is "
    "closer, cheaper and more alive than you think, so book the "
    "ticket tonight."
)


def output_dir() -> str:
    """Resolve the output directory, honouring the harness variables."""
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        value = os.environ.get(var)
        if value:
            return value
    return "/output"


def main() -> None:
    out_dir = output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
