"""Write the entry line to entry.txt.

The excuse escalates in three beats: a debug flag nobody ships, a cache
old enough to be archaeology, and a clock still living in yesterday.
Production has none of those crutches, so the punchline lands on the
worst possible witness at the worst possible hour. The line itself is
kept verbatim below; OUTPUT_DIR only changes where it is written.
Craft note: the precise 3:07 a.m. timestamp makes the demo feel witnessed,
not hypothetical, which sharpens the embarrassment without adding length.
"""
import os

LINE = "It works on my machine, where DEBUG=true, the cache is from March, and it's still yesterday — production, cruelly, has none of those, as our CEO learned live at 3:07 a.m."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
