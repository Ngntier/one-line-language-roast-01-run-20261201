"""One-Line Language Roast: TypeScript.

Writes a single roast line (<=160 chars) to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""

import os

LINE = (
    "TypeScript built a type system to catch your bugs, then quietly handed "
    "you `any` \u2014 a trapdoor labelled 'trust me' that every codebase falls "
    "through by Friday."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
