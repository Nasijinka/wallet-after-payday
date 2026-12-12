"""Write one honest wallet line (max 200 characters) to entry.txt."""

import os

ENTRY = (
    "I held a whole paycheck yesterday; now I'm a leather envelope for one "
    "bus token, a Steam-sale receipt, and the $86 wedding envelope you "
    "called 'basically savings.'"
)

LIMIT = 200


def main() -> None:
    assert 1 <= len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit {LIMIT}"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
