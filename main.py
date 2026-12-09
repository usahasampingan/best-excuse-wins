"""Best Excuse Wins entry: writes one killer excuse line to /output/entry.txt."""

import os

TEXT = (
    "I missed the deadline because I saved it as final_v2_REAL_final, "
    "then spent the afternoon hunting a file called final_v2_REAL_final_FINAL."
)


def main() -> None:
    if not 1 <= len(TEXT) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(TEXT)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
