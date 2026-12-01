import os

PITCH = (
    "The Waterproof Towel: repels 100% of water on contact, so you stay soaked "
    "while it stays bone dry. It does its one job perfectly \u2014 just not for you. "
    "Investors, please: I have 40,000 of these."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
