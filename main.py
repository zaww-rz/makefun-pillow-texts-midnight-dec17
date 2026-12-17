from pathlib import Path

ENTRY = "Stolen at 11:30, stolen back at 12:04, and my pillowcase came off in the transfer. I am not a custody arrangement."


def main() -> None:
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
