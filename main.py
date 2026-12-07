"""The One-Line Excuse-Off entry.

Writes a single original excuse line to /output/entry.txt (via
$MAKEFUN_OUTPUT_DIR first, then /output/entry.txt, then a fallback next
to this script). Stdlib only.
"""

import os

LINE = (
    "I renamed the production database 'test' so the migration would "
    "feel safe, and the migration believed me \u2014 that is the whole "
    "incident, and I would do it again."
)


def _write(path):
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


def main():
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    targets.append(os.path.join("/output", "entry.txt"))
    targets.append(
        os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
    )
    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            _write(target)
        except OSError:
            continue


if __name__ == "__main__":
    main()
