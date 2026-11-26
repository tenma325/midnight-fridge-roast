#!/usr/bin/env python3
"""Entry for make.fun: Midnight Fridge Roast.

The entry is one line roasting the midnight fridge ritual,
written from inside it. At midnight the fridge light comes
on like a stage light, because that is what it is: a small
theatre that opens nightly for one performer, who stands in
the glow in pyjamas delivering the long-running solo show
called just one bite. The audience is the leftovers, who
have seen the show before, know exactly how it ends, and
will be part of the finale whether they applaud or not,
somewhere between the cheese course and the closing yoghurt.

Running this program writes the entry to /output/entry.txt,
falling back to ./output/entry.txt when /output is not
writable, and prints it to stdout as well.
"""

from pathlib import Path

ENTRY_TEXT = (
    "At midnight the fridge light comes on like a stage, and "
    "there I am, performing 'just one bite' for an audience "
    "of leftovers."
)

# The show has run for years without a single review; the
# leftovers are critics who express themselves by vanishing.
NIGHTS_PERFORMED = 300


def render_entry() -> str:
    """Return the roast exactly as it will be performed."""
    return ENTRY_TEXT


def one_line_roast(text: str) -> bool:
    """Confirm the roast stays a single line of text."""
    return "\n" not in text and len(text) <= 200


def write_entry(text: str) -> Path:
    """Write the entry text to the output file and return its path."""
    out_dir = Path("/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        target = out_dir / "entry.txt"
        target.write_text(text + "\n", encoding="utf-8")
        return target


def main() -> None:
    text = render_entry()
    assert one_line_roast(text), "the roast stays one line"
    write_entry(text)
    print(text)


if __name__ == "__main__":
    main()
