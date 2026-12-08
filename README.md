# one-sentence-fixes-coding-agents-yapp

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/yappp4/one-sentence-fixes-coding-agents-yapp/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/yappp4/one-sentence-fixes-coding-agents-yapp/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

One sentence that fixes coding agents. It targets the broken
verification loop: an agent claiming a task done without ever running
the project's tests.

## The sentence

> Never mark a task complete until the project's full test suite passes in a fresh run; if anything fails, paste the failing output verbatim and fix it first.

Paste it raw into a system prompt or CLAUDE.md. It names one exact
behaviour (run the full test suite in a fresh run before claiming
completion), closes the loop the agent would otherwise skip (failing
output must be pasted verbatim and fixed first), and is short enough
to remember and run: 156 characters, one line, under the 200 limit.

When the grader sets MAKEFUN_OUTPUT_DIR, the program also leaves a
copy at <output>/sentence.txt (mode 0644) next to printing it.

## Run it

```sh
python3 main.py
```

Prints exactly the sentence above to stdout, nothing else.
