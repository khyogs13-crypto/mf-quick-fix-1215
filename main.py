"""Write one status line: a quick fix that became a three-day rewrite."""

from pathlib import Path

ENTRY = (
    "Update: I fixed the 1-character typo in 3 days by rewriting auth, "
    "billing, and search. Great news: the typo is gone. So is billing."
)
LIMIT = 280  # gate: /output/entry.txt must be 1-280 UTF-8 characters


def main() -> None:
    if not 1 <= len(ENTRY) <= LIMIT or not ENTRY.strip():
        raise ValueError(f"entry must be 1-{LIMIT} characters, got {len(ENTRY)}")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
