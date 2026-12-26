import os
import sys

LETTERS = b"abcdefghijklmnopqrstuvwxyz"
BLANK = bytes.maketrans(LETTERS + b"\n", b" " * 27)
SINGLE = [bytes([i]) for i in range(256)]


def decode(data):
    letters = data.translate(None, b"0123456789\n")
    counts = map(int, data.translate(BLANK).split())
    pieces = [SINGLE[ch] * n for ch, n in zip(letters, counts)]
    return b"".join(pieces) + b"\n"


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = []
    if os.path.isdir(in_dir):
        names = sorted(os.listdir(in_dir))
    if not names:
        sys.stdout.buffer.write(decode(sys.stdin.buffer.read()))
        return
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as fh:
        answer = decode(fh.read())
    stem = name[:-3] if name.endswith(".in") else name
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, stem + ".out"), "wb") as fh:
        fh.write(answer)


if __name__ == "__main__":
    main()
