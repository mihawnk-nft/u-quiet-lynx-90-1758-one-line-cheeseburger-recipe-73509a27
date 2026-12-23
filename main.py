"""One-Line Cheeseburger Recipe — make.fun entry.

Writes one line (160 characters) to /output/entry.txt.
Pure stdlib, no network, fully deterministic.
"""

import os

ENTRY = (
    "Toast soft bun; sear thin 45g beef patty 40s/side till deep-brown "
    "& juicy, salt+pepper, melt American cheese atop; add ketchup, "
    "mustard, diced onion, 2 pickles."
)
DST = "/output/entry.txt"


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    os.makedirs(os.path.dirname(DST), exist_ok=True)
    with open(DST, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print("wrote %s (%d chars)" % (DST, len(ENTRY)))


if __name__ == "__main__":
    main()
