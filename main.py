"""One Packet, One Genius Upgrade.

Writes a single vivid sentence naming the one best real-world upgrade
that turns a packet of instant noodles into a restaurant-grade bowl.
"""

from pathlib import Path

# The entry sentence: one vivid line, at most 180 characters.
SENTENCE = (
    "A knob of miso butter melting into the broth lacquers every noodle "
    "in a glossy, nutty, salty-sweet sheen that smells faintly of "
    "toasted sesame."
)

MAX_LENGTH = 180
OUTPUT_PATH = Path("/output/entry.txt")


def validate_sentence(text: str) -> str:
    """Ensure the entry is exactly one sentence within the length limit."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry sentence must not be empty")
    if len(stripped) > MAX_LENGTH:
        raise ValueError(
            f"entry sentence is {len(stripped)} characters, "
            f"over the {MAX_LENGTH} limit"
        )
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return stripped


def write_entry(path: Path = OUTPUT_PATH) -> Path:
    """Validate the sentence and write it to the output file."""
    sentence = validate_sentence(SENTENCE)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(sentence, encoding="utf-8")
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
