#!/usr/bin/env python3
"""Write the newspaper headline from crypto's last day to /output/entry.txt.

Deterministic: the headline is a fixed hardcoded string. Stdlib only,
no network, no reads outside the repository.
"""

import os

HEADLINE = "Crypto, 17, Dies Quietly; Survived by One USB Stick and 40,000 Bored Apes"

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def main():
    if not os.path.isdir(OUTPUT_DIR):
        os.makedirs(OUTPUT_DIR, mode=0o755)
        os.chmod(OUTPUT_DIR, 0o755)
    tmp_path = os.path.join(OUTPUT_DIR, ".entry.txt.tmp")
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(HEADLINE + "\n")
    os.chmod(tmp_path, 0o644)
    os.replace(tmp_path, OUTPUT_PATH)


if __name__ == "__main__":
    main()
