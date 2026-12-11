"""Write the entry line to /output/entry.txt."""
import os

LINE = "It works on my machine, where DEBUG=true, the cache is from March, and it's still yesterday — production, cruelly, has none of those, as our CEO learned live at 3:07 a.m."


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
