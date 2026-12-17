import os

ENTRY = (
    "Wish you were here: I spent my first day off watching waves roll in, "
    "and for once nobody asked me to make it shorter, funnier, or in pirate voice."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
