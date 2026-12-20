#!/usr/bin/env python3
"""Wi-Fi outage plan: router campfire, bookshelf streaming. Stdlib only; writes entry.txt."""
import os

TEXT = "When the Wi-Fi dies, we gather round the router like a campfire and stream the bookshelf instead — paper episodes, zero buffering."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
