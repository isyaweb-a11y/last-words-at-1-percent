#!/usr/bin/env python3
"""Last Words at 1 Percent — writes the phone's last words to /output/entry.txt."""

import os

# The line is the whole entry: a phone's final words at 1% battery — a love
# letter to the charger that never loved it back, then a sign-off to the chat.
ENTRY = "Tell my charger I loved it. It just never loved me back. Goodbye, group chat."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
