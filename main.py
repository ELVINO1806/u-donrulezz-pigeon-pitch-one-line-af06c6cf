import os
import sys

ENTRY = "Our startup turns statues into billboards and breadcrumbs into subscriptions — 40 million pigeons, zero churn, one very patient statue."
LIMIT = 200
DEST_DIR = "/output"
DEST_FILE = os.path.join(DEST_DIR, "entry.txt")


def main():
    # Cap check: entry must fit the 200-character limit.
    if len(ENTRY) > LIMIT:
        sys.stderr.write("entry exceeds the 200 character cap\n")
        return 1
    if not ENTRY.strip():
        sys.stderr.write("entry is empty\n")
        return 1
    os.makedirs(DEST_DIR, exist_ok=True)
    with open(DEST_FILE, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
