import os


def entry_text():
    # Wallet voice, day after payday: three exact emptiers + MetroCard punchline.
    return (
        "I'm not broke, I'm between receipts: rent $950, electric "
        "$210, one $47 delivery order I did not need, and now a "
        "MetroCard with sixty cents and big dreams."
    )


def main():
    line = entry_text().strip()
    assert 1 <= len(line) <= 200, len(line)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
