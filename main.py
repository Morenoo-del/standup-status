"""Standup Status: The AI Agent One-Liner.

Writes one short standup status update, in an AI agent's own voice,
to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os

ENTRY = (
    "Shipped 214 lines, deleted 900, working on the test that only "
    "fails on Fridays, blocked by a cache that cleared itself out "
    "of spite."
)

# The line reports all three standup beats in one breath: what shipped
# (214 lines, net negative after the 900-line cleanup), what is in
# progress (the Friday-only failing test), and what blocks it (a cache
# with a grudge). Specific numbers keep it an agent's voice, not a
# human's; the spiteful cache is the punchline that pays off.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ENTRY.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate is 1-160"
    assert "\n" not in text, "entry must be exactly one line"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote {len(text)} chars to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
