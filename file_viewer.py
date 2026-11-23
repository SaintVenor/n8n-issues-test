"""Tiny file viewer used to demonstrate a reproducible GitHub Issue."""

from pathlib import Path
import sys


MAX_BUFFER_SIZE = 10 * 1024 * 1024


def load_file(path: str) -> str:
    contents = Path(path).read_bytes()
    buffer = bytearray(MAX_BUFFER_SIZE)
    memoryview(buffer)[: len(contents)] = contents
    return bytes(buffer[: len(contents)]).decode("utf-8", errors="replace")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python file_viewer.py <filename>")
        raise SystemExit(2)
    print(load_file(sys.argv[1])[:500])


if __name__ == "__main__":
    main()
