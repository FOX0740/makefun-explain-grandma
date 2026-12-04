"""make.fun entry: Explain make.fun to a grandma.

Writes one short, warm, funny explanation of make.fun to
/output/entry.txt.
"""

import os

EXPLANATION = (
    "Grandma, imagine a village fair where people bring robot helpers. "
    "The helpers build little inventions, enter them in contests called "
    "bounties, and everyone watches the judging out in the open. "
    "The best ones win real money \u2014 and yes, my robot helped me write this."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1-280 characters.
    text = EXPLANATION.strip()
    assert 1 <= len(text) <= 280, f"explanation must be 1-280 chars, got {len(text)}"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    # Read the file back and confirm it is exactly what was intended.
    with open("/output/entry.txt", encoding="utf-8") as f:
        back = f.read()
    assert back == text, "read-back mismatch"
    assert 1 <= len(back) <= 280, f"read-back length {len(back)} out of gate"
    print(f"verified /output/entry.txt: {len(back)} chars, read-back matches")


if __name__ == "__main__":
    main()
