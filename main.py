import os

# One genius upgrade for instant noodles, in a single sentence: skip the
# usual egg and instead crisp the drained noodles in brown butter, so the
# strands gain toasted, nutty depth and crisp edges no broth version has.
ENTRY = (
    "Drain the noodles, fry them undisturbed 60 seconds in brown butter "
    "until the edges turn lacy-crisp and smell of toasted hazelnuts, "
    "then toss with the seasoning packet until glossy."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
