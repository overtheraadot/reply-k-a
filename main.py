# The worst excuse for replying k to a three-paragraph message (Python 3, standard library
# only): deterministically writes the entry line to the output directory.
import os

LINE = (
    "My therapist told me to set boundaries, so I read your three paragraphs, "
    "felt every word, and replied with the smallest boundary I own: k."
)


def main() -> None:
    out_dir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not LINE.strip():
        raise ValueError("entry line is empty")
    if len(LINE) > 280:
        raise ValueError(f"entry line is {len(LINE)} characters, over the 280 limit")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(f"wrote entry.txt: {len(LINE)} characters")


if __name__ == "__main__":
    main()
