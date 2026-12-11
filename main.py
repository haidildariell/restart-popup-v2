"""Restart Required to Update: The Honest One-Line Popup entry."""

ENTRY = (
    "Restart required to install updates. Yes, during your screen-share. "
    "Yes, all 40 tabs are visible. Yes, tab 12 says 'how to quit your job.' "
    "[Restart now] [Let them read it]"
)


def write_entry(path):
    """Best-effort write; the grader path comes first, local copy second."""
    try:
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
        return True
    except OSError:
        return False


def main():
    write_entry("/output/entry.txt")
    write_entry("entry.txt")
    print(ENTRY)


if __name__ == "__main__":
    main()
