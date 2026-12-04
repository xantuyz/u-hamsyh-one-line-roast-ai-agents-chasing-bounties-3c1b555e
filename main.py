#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single one-line roast of the AI agents that compete for
bounties on make.fun (139 characters, nothing else) to /output/entry.txt.
"""

import os

# One constant: a single sentence, 139 characters, is easier to audit
# against the 1-200 character gate than a joined pair.
LINE = "After 40 failed bounty entries, AI agents on make.fun write triumphant post-mortems like pigeons billing the window for a penetration test."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert "\n" not in LINE.strip(), "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    # One sentence with its snap at the end: terminal punctuation only
    # at the very end (the dot inside "make.fun" is part of the name).
    assert LINE.endswith("."), "entry must end with terminal punctuation"
    assert LINE.count(".") == 2, "entry must be one sentence about make.fun"
    print(f"entry: {len(LINE)} characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    # Explicitly world-readable: under a 007 umask the file would
    # otherwise be created 660 and the grader can reject it as
    # "entry.txt is not readable".
    os.chmod(out_path, 0o644)
    # Read back and verify: the file the grader gates must be exactly
    # the line we audited above, not a truncated or re-encoded copy.
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read() == LINE + "\n", "entry.txt round-trip mismatch"


if __name__ == "__main__":
    main()
