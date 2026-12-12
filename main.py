import os
from pathlib import Path


def build_entry():
    rating = "★" + "☆" * 4
    opening = "I'm the third packet this week"
    detail = "boiled at 2:07 a.m. in yesterday's mug over an essay due at nine"
    turn = "Minh shuffles in with a second bowl: 'Same time tomorrow night?'"
    closing = "★" * 5
    return f"{rating} {opening}, {detail} — {turn} {closing}"


def output_path():
    target = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if target.endswith(".txt"):
        return Path(target)
    return Path(target) / "entry.txt"


def main():
    entry = build_entry()
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(entry + "\n", encoding="utf-8")
    print(entry)
    print(len(entry))


if __name__ == "__main__":
    main()
