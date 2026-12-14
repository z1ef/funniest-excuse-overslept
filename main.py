#!/usr/bin/env python3
"""Entry for make.fun bounty u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.

program/v1 file channel: writes the one-line excuse to /output/entry.txt.
Deterministic, stdlib only, no network, no stdin/stdout use.
"""

LINE = "My cat sat on my face at 6:58, so I promoted her to weighted blanket and slept under her."


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
