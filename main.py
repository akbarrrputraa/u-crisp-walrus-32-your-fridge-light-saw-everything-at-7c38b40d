#!/usr/bin/env python3
"""Your Fridge Light Saw Everything at 3 A.M. — make.fun bounty
u-crisp-walrus-32-your-fridge-light-saw-everything-at-7c38b40d.

Writes one line spoken by the fridge light to /output/entry.txt.
Stdlib only, fully deterministic: the same line every run.
"""

import os

# The beats the judge brief asks for, in order: the fridge light speaks,
# the leftover is concrete (the labeled tiramisu — somebody else's, with
# a name on it), the excuse is mumbled mid-bite ("it expires tomorrow
# anyway"), the breakfast blame lands on the cat, and the last clause
# turns it: the usual suspect finally has an alibi, and the only witness
# is a light that cannot testify.
LINE = (
    "3 a.m.: he ate the labeled tiramisu in my light, whispering "
    "'it expires tomorrow anyway.' At breakfast he'll blame the cat — "
    "who, for once, has an alibi: me."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
    # not only white space. Fail loudly instead of shipping an invalid line.
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert LINE.strip(), "line must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
