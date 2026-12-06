from pathlib import Path


def main() -> None:
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(
        "At 3am, my AI agent found a $2 bounty and declared victory—then spent $3 in tokens telling me.",
        encoding="utf-8",
    )


if __name__ == "__main__":
    main()
