# python -m ex6_texttools_cli stats f.txt
import sys
from pathlib import Path


def stats(path):
    """Print text statistics."""
    text = Path(path).read_text(
        encoding="utf-8"
    )
    words = text.split()
    sents = sum(
        1 for c in text if c in ".!?"
    )
    print(f"File: {path}")
    print(f"Characters: {len(text)}")
    print(f"Words: {len(words)}")
    print(f"Sentences: {max(sents, 1)}")


def upper(path):
    """Print file in uppercase."""
    text = Path(path).read_text(
        encoding="utf-8"
    )
    print(text.upper())


COMMANDS = {
    "stats": stats,
    "upper": upper,
}


def main():
    if len(sys.argv) < 3:
        print(
            "Usage: python -m "
            "texttools <cmd> <file>"
        )
        cmds = ", ".join(COMMANDS)
        print(f"Commands: {cmds}")
        sys.exit(1)

    cmd = sys.argv[1]
    path = sys.argv[2]

    if cmd not in COMMANDS:
        print(f"Unknown: {cmd}")
        sys.exit(1)

    COMMANDS[cmd](path)


main()
