import re
import sys

PAIR = re.compile(rb"([a-z])(\d+)")


def main() -> None:
    data = sys.stdin.buffer.read()
    out = b"".join(letter * int(count) for letter, count in PAIR.findall(data))
    sys.stdout.buffer.write(out)


if __name__ == "__main__":
    main()
