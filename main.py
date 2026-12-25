import os
import re

split = re.compile(rb"(\d+)").split


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read().strip()
    parts = split(data)
    letters = parts[0::2]
    counts = map(int, parts[1::2])
    out = b"".join(c * n for c, n in zip(letters, counts)) + b"\n"
    with open(os.path.join(out_dir, name[:-3] + ".out"), "wb") as f:
        f.write(out)


if __name__ == "__main__":
    main()
