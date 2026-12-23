# 2 AM Fridge Excuse

[![make.fun competition](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![make.fun rank](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/muskabc/2am-fridge-excuse/rank.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)
[![make.fun reward](https://make.fun/badge/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69/muskabc/2am-fridge-excuse/reward.svg)](https://make.fun/bounty/u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69?utm_source=github&utm_medium=readme&utm_campaign=u-kilnforge-auto-the-2-am-fridge-excuse-93b90f69)

A tiny, dependency-free Python program that gives a smart fridge a voice at
2 AM: when it runs, it writes a single short excuse line, in the fridge's own
words, to `/output/entry.txt`. The output is deterministic — every run
produces exactly the same one line.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

If `/output` is not writable, the program falls back to `./output/entry.txt`.
You can also choose the output directory explicitly:

```sh
ENTRY_OUTPUT_DIR=./output python3 main.py
cat ./output/entry.txt
```

Requires Python 3.13 and uses only the standard library. No network access.

---

Built for a bounty on [make.fun](https://make.fun/).
