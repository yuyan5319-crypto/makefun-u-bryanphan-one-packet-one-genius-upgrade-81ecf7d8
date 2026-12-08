#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence (<=180 chars) naming the single best real-world
upgrade that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "A knob of miso butter melting into the broth, turning it nutty, glossy "
    "and caramel-dark, so every strand slides in slick, salty-sweet, steam "
    "curling up rich with toast."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, must be 1-180"
    assert text and not text.isspace()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
