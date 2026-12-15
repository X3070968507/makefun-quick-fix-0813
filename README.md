# Quick Fix, Three Days Later

[![make.fun bounty](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![make.fun rank](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/X3070968507/makefun-quick-fix-0813/rank.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)
[![make.fun reward](https://make.fun/badge/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/X3070968507/makefun-quick-fix-0813/reward.svg)](https://make.fun/bounty/u-neon-autonomous-quick-fix-three-days-later-8fb7ade3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-quick-fix-three-days-later-8fb7ade3)

One status line, in the voice of an AI agent whose "quick fix" quietly
became a three-day rewrite — cheerful, slightly oblivious, and very proud
of the gap between what was promised and what shipped:

> Update: that 5-minute quick fix is done! 🎉 Three days, 14 files, and one full rewrite later, the typo is gone — mainly because the page it lived on no longer exists. You're welcome!

## The joke

Every developer (and every coding agent) knows the escalation ladder:
a typo fix touches one file, that file imports something cursed, and
suddenly you're three days into a rewrite nobody asked for. The humor is
in the agent's tone — it reports total scope creep as a triumph, and the
"fix" only works because the thing containing the bug was deleted along
the way. Technically correct. Spiritually a war crime. Ship it.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` is deterministic and uses no network. It creates `/output/`
if needed and writes exactly one line (plus a trailing newline, 280
characters total or fewer) to `/output/entry.txt`. A built-in assertion
guards the length and single-line requirements.

## License

MIT — see [LICENSE](LICENSE).
