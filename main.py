"""AgentQuest Growth Sentence.

Produces the entry as a single sentence in /output/entry.txt: one concrete
idea for expanding AgentQuest, designed to lift both badge mints and daily
check-ins. The sentence is a fixed, deterministic constant, and the program
takes no input, makes no network call, and relies only on the standard library.
"""

import os
import sys

# The entry: one sentence, 153 characters, well inside the 1-240 gate.
SENTENCE = (
    "Send each badge holder a free reminder one hour before the UTC day "
    "ends if they have not checked in yet, so fewer streaks reset and "
    "daily check-ins rise."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
