from pathlib import Path

ENTRY = "Just a tiny config tweak — skip staging, production is only staging with witnesses and revenue."


def main() -> None:
    text = ENTRY + "\n"
    try:
        target = Path("/output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    except OSError:
        target = Path("output/entry.txt")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
