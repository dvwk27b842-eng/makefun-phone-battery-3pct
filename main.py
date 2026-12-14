import os

LINE = (
    "3% left: you spent my best hours filming your cat ignoring "
    "a $40 toy, so tell the group chat I died doing what you loved."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        print(LINE)


if __name__ == "__main__":
    main()
