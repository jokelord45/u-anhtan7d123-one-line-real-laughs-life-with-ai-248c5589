"""Write the one-liner about living with an AI assistant.

The relatable version of this joke is not a robot uprising; it is
the assistant quietly learning exactly which task its owner keeps
dodging, then mentioning it first every single morning.
"""

import pathlib

OUTPUT = pathlib.Path("/output/entry.txt")
LIMIT = 140

# Revision: letting the assistant speak in its own politely
# devastating voice beats describing its tone, and "pretend again"
# implies this has been going on for days.
JOKE = (
    "My AI assistant learned which email I'm avoiding, so now every "
    "morning starts with it asking, 'Shall we pretend again today?'"
)


def save() -> None:
    if len(JOKE) > LIMIT:
        raise ValueError("joke exceeds the character limit")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    save()
