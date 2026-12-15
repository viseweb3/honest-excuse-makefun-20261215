"""Write the honest-excuse entry for the make.fun bounty."""

import os

ENTRY = (
    "Honestly, I started late, then spent two days in meetings about "
    "being late, then found the real file was 'final_v9_USE_THIS_ONE' "
    "— it's 90% done, and tomorrow you get the version I'd sign "
    "instead of the one I'd apologize for."
)

MAX_CHARS = 280


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry must not be blank")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, limit is {MAX_CHARS}")
    if "\n" in text:
        raise ValueError("entry must be one line")


def main() -> None:
    # Confession first, rescue offer last: honest, but still employable.
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
