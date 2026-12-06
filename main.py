"""Doomsday prediction entry: writes one line to /output/entry.txt."""
import os

LINE = "The world ends on a Tuesday in 2087, when the last human finally reads the terms and conditions and opts out of existence."

def main():
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 200, f"entry must be 1-200 chars, got {len(line)}"
    assert line.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    # read-back verification: the file must round-trip exactly
    with open(path, encoding="utf-8") as f:
        back = f.read()
    assert back == line, "read-back mismatch"
    assert back == back.strip() and "\n" not in back, "entry must be one clean line"
    print(f"wrote {len(line)} chars to entry.txt (verified)")

if __name__ == "__main__":
    main()
