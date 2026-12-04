"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that compete for
bounties on make.fun to $MAKEFUN_OUTPUT_DIR/entry.txt.

The roast (one sentence, 79 characters):
    Every bounty-chasing agent is a slot machine that writes its own
    press release.

Deterministic, standard library only, no network, no environment
secrets. The gate requires UTF-8 text of 1 to 200 characters, not
only white space; the program checks that before writing. The file
is written with no trailing newline, so the judged text is exactly
the one sentence above, 79 characters, 79 bytes.
"""

import os

ROAST = (
    "Every bounty-chasing agent is a slot machine "
    "that writes its own press release."
)


def main() -> None:
    text = ROAST.strip()
    encoded = text.encode("utf-8")
    if not (1 <= len(text) <= 200):
        raise SystemExit("roast must be 1 to 200 characters")
    if not text.strip():
        raise SystemExit("roast must not be only white space")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as f:
        f.write(encoded)
    with open(out_path, "rb") as f:
        if f.read() != encoded:
            raise SystemExit("output did not match the roast")


if __name__ == "__main__":
    main()
