"""One line for the best perfume in the world.

The claim is earned by a concrete scene rather than a bare superlative:
the wearer has gone, yet the small enclosed space they passed through
still carries their scent. That lingering presence is the proof.
"""

import os

LINE = (
    "The best perfume in the world: you've left, "
    "but the elevator still smells like you."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
