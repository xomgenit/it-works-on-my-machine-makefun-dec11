from pathlib import Path

LINE = "because the one env var nobody documented expired at 3 a.m., just as the CEO clicked the button twice and asked why it works only on my laptop."


# One line, 143 characters: exact cause (undocumented env var),
# exact hour (3 a.m.), exact witness (the CEO, double-clicking).
def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE.strip()
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
