import os

ENTRY = (
    "\u2605\u2605\u2606\u2606\u2606 He named me Biscuit, rode me into a dragon's lair, "
    "fast-traveled home alone, and left me facing a wall for three in-game days "
    "\u2014 so I chewed through the reins and walked myself home."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
