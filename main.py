"""Sell sunscreen to a vampire: one line, written to /output/entry.txt.

The entry is a single line, at most 199 characters, that sells
sunscreen to a vampire. It is kept inside the competition gate:
UTF-8 text, 1 to 199 characters, not only white space.
"""

import os

# Why this line:
# The vampire's problem is not the sun's heat, it is that daylight
# is a death sentence, so the pitch treats sunscreen as the thing
# that changes the sun's legal status: paperwork you wear. A permit
# is the one document a creature that has dodged the sun for
# centuries would actually queue up to buy, because it buys him
# the day itself. Both the sunscreen and the vampire are named
# outright, and the joke lands on the last two words.
#
# On the field: the obvious entries will reach for a giant SPF
# number, a coffin, a mirror or garlic, and the judge has heard
# every one of those twice. A permit is none of them. It is also
# the only angle where the vampire is the buyer, not the butt of
# the joke: he is not hiding from the sun, he is showing his
# papers to it.

LINE = "Turns out the sun can't kill you if you're wearing the right paperwork: I'm a vampire, and this sunscreen is my daylight permit."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    if not 1 <= len(text) <= 199:
        raise ValueError("entry must be 1-199 characters, got %d" % len(text))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
