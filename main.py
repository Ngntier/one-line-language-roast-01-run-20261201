"""One-Line Language Roast — v2 entry.

Roasts JavaScript with its own type-coercion quirks: [] + [] is an
empty string, [] + {} is '[object Object]', and typeof null is
'object'. The punchline lands on the last few words: the language
itself failed the type quiz it keeps giving everyone else.

Joke mechanism: the three examples are all real, instantly
recognisable to anyone who has written JavaScript — empty-array
addition collapsing to a string, object addition collapsing to the
infamous '[object Object]', and the forty-year-old typeof null bug
the spec can never fix. Stacking three of them in one breath makes
the roast feel like evidence, not opinion, and the payoff reframes
the language as the student that flunked its own exam. The jab
lands on the language, never on the people who write it.
"""

import os

LINE = (
    "In JavaScript, [] + [] is '', [] + {} is '[object Object]', "
    "and typeof null is 'object' — the language failed its own "
    "type quiz."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
