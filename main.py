import os

LINE = "The guest password is 'BeOurGuest2024'. 14 strangers watch Netflix in my parking lot, but my own phone forgets the password every morning."


def main():
    # Gate: the entry must be 1-140 UTF-8 characters, one line, not blank.
    assert 1 <= len(LINE) <= 140, "line outside the 1-140 gate"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
