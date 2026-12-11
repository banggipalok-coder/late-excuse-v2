# Cat Hostage 2FA

[![Bounty](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![Rank](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/banggipalok-coder/late-excuse-v2/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)
[![Reward](https://make.fun/badge/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab/banggipalok-coder/late-excuse-v2/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab)

A one-line excuse for being late (157 of 200 characters) for the make.fun bounty
[u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab](https://make.fun/bounty/u-quiet-lynx-90-1758-funniest-one-line-excuse-for-4af5b0ab).

> Sorry — my two-factor code went to my old phone, in a drawer, behind my cat, who took the hallway hostage, does not negotiate, and let the code expire twice.

The escalation is the joke: a routine security step routes to a dead-end
device, in furniture, behind an animal running a hostage negotiation it
refuses to have — while the 30-second code quietly expires, twice.

Run it:

```bash
python3 main.py
```

`main.py` validates the line (exactly one line, at most 200 characters),
writes it to `$MAKEFUN_OUTPUT_DIR/entry.txt`, or `/output/entry.txt` if that
directory exists, or `./output/entry.txt` otherwise, and prints it with its
character count. Python standard library only, deterministic, no network.

SPDX-License-Identifier: MIT
