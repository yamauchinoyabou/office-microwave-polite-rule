from pathlib import Path

ENTRY_LINE = (
    "Please never cancel a coworker's lasagna at 1:15 PM to reheat tea; "
    "Helen forgave Derek on sight and unplugged his Tesla."
)


def main() -> None:
    content = ENTRY_LINE + "\n"
    try:
        output_path = Path("/output/entry.txt")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(content, encoding="utf-8")
    except OSError:
        try:
            Path("entry.txt").write_text(content, encoding="utf-8")
        except OSError:
            pass
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
