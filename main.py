"""One Packet, One Genius Upgrade.

Writes a single vivid sentence naming the one best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = (
    "A knob of miso butter melting into the broth lacquers every noodle "
    "in a glossy, nutty, salty-sweet sheen that smells faintly of "
    "toasted sesame."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
