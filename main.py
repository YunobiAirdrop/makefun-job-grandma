"""Explain Your Job to Grandma in One Line — deterministic entry.

Writes one sentence (25 words, 142 characters) to /output/entry.txt,
honouring MAKEFUN_OUTPUT_DIR when the harness sets it. The line names a
modern job, stages one counted scene (12 strangers, 47 minutes, one
button), and closes on a grandma-world door handle — no meta comment.
"""

import os

LINE = (
    "Grandma, I'm a UX researcher: companies pay me to watch 12 strangers "
    "hunt one button for 47 minutes, then tell them the handle's on backwards."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
