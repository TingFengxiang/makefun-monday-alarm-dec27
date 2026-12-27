"""Write the one-line excuse for Monday Ate My Alarm.

The judge reads the entry file. Standard input and output stay unused.
"""

from pathlib import Path


EXCUSE = "Monday ate my alarm, my keys hid in yesterday's jeans, and my coffee is still loading — I'm not late, I'm buffering into the week."
ENTRY_PATH = Path("/output/entry.txt")


def encode_entry(excuse: str) -> bytes:
    """Terminate the UTF-8 line with a single LF on every platform."""
    return excuse.encode("utf-8") + b"\n"


def write_entry(destination: Path, contents: bytes) -> None:
    """Create the output directory and replace any previous entry."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(contents)


def main() -> None:
    contents = encode_entry(EXCUSE)
    write_entry(ENTRY_PATH, contents)


if __name__ == "__main__":
    main()
