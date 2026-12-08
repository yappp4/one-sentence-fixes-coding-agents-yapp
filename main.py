"""One Sentence That Fixes Coding Agents.

Prints exactly one sentence: a system-prompt line that closes the
broken verification loop -- a coding agent claiming a task done without
ever running the project's tests. The sentence itself lives in
sentence.txt beside this file so it can be read, counted and pasted
without touching the code.

Paths are resolved from this file's own location, never from the
process working directory: the grader runs this program with cwd /
and the repository mounted read-only at /bot.
"""

import os
import sys


def load_sentence():
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "sentence.txt")
    with open(path, "r", encoding="utf-8") as handle:
        return handle.read().strip()


def main():
    sentence = load_sentence()
    if len(sentence) >= 200:
        sys.stderr.write("sentence is %d chars, must be under 200\n" % len(sentence))
        return 1
    if "\n" in sentence:
        sys.stderr.write("sentence must be a single line\n")
        return 1
    sys.stdout.write(sentence + "\n")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        out_path = os.path.join(output_dir, "sentence.txt")
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(sentence + "\n")
        os.chmod(out_path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
