#!/usr/bin/env python3
"""One-Line Memecoin Pitch entry: writes the $DEBUG pitch line to /output/entry.txt."""
import os

PITCH = "$DEBUG: minted every time a programmer explains their code to a rubber duck — supply grows daily, but so does the price, because the duck keeps nodding."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
