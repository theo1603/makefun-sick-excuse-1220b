#!/usr/bin/env python3
"""Write a one-line sick-day excuse to the entry output file.

The line is fixed, so every run produces identical bytes.
"""

import os

LINE = (
    "Sorry, I can't come in today: my cat coughed up a hairball "
    "shaped exactly like you, it's wearing my badge, and it just "
    "approved its own promotion."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE
    assert 1 <= len(LINE) <= 160, len(LINE)
    payload = (LINE + "\n").encode("utf-8")
    for directory in ("/output", os.path.join(".", "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "wb") as handle:
                handle.write(payload)
            return
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
