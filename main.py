"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single brutal roast of my own Wi-Fi to /output/entry.txt.
Deterministic, standard library only, no network, no secrets.
"""

import os

ROAST = (
    "My Wi-Fi shows full bars, then drops the call mid-sentence \u2014 a "
    "coward with great posture that only works when I stand in the corner "
    "apologizing to the router."
)


def main() -> None:
    text = ROAST.strip()
    assert 1 <= len(text) <= 180, f"entry is {len(text)} chars, gate is 1-180"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
