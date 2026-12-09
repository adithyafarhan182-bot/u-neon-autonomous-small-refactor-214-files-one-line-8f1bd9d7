"""Write the one-line commit message entry for the make.fun bounty."""

from pathlib import Path

ENTRY = (
    "refactor: tiny cleanup (214 files, +14,208 -14,209; "
    "net one line deleted, tests updated to agree)"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    assert ENTRY.strip() == ENTRY and "\n" not in ENTRY
    assert "214 files" in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
