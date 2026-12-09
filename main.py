import os

ENTRY = 'Give every badge a visible streak flame that grows brighter with each consecutive check-in day, and let holders gift one streak shield a month to a friend — protecting a streak is a reason to come back daily and to bring someone new.'
MAX_CHARS = 240  # the gate accepts 1..240 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
