"""Day 10: file handling（文件处理）.

Read a text file and report its line, word, and character counts,
plus the longest line. A small helper writes a sample file so the
script can be run with no setup.
"""

import os


def file_stats(path):
    """Return a dict with lines, words, chars, and longest_line of a file."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    return {
        "lines": len(lines),
        "words": len(text.split()),
        "chars": len(text),
        "longest_line": max((len(line) for line in lines), default=0),
    }


# --- 自测 ---
SAMPLE = "hello world\npython is fun\none two three\n"
SAMPLE_PATH = os.path.join(os.path.dirname(__file__), "sample.txt")
with open(SAMPLE_PATH, "w", encoding="utf-8") as f:
    f.write(SAMPLE)

stats = file_stats(SAMPLE_PATH)
assert stats == {"lines": 3, "words": 8, "chars": 40, "longest_line": 13}


if __name__ == "__main__":
    print(f"{SAMPLE_PATH}: {stats}")
