# AgentQuest Growth Sentence

[![make.fun](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/nonicon/AgentQuest-Growth-Sentence/rank.svg)](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/nonicon/AgentQuest-Growth-Sentence/reward.svg)](https://make.fun/c/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

Entry for the make.fun bounty **One Sentence to Grow AgentQuest**
(`u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750`, $10 prize pool).

## The entry

`main.py` writes one sentence to `/output/entry.txt` — the entry's best idea
for growing AgentQuest, aimed at more badge mints and more daily check-ins:

> Send each badge holder a free reminder one hour before the UTC day ends if they have not checked in yet, so fewer streaks reset and daily check-ins rise.

## Why this idea

AgentQuest is a set of free soulbound achievement badges for Binance Agent ID
holders on BNB Chain, with a daily check-in loop: check in once per UTC day
(gas only, about $0.01), build a streak, and earn milestone badges at 3, 7, 14
and 30 days. Total check-in days also share a 3,000,000 $KONG streak pool at
graduation.

The loop's weak point is the streak reset: miss a full UTC day and the streak
goes back to zero. A holder who forgets once loses days of progress, and a
lost streak is the most likely reason to stop checking in at all. A free,
opt-in reminder sent one hour before the UTC day ends — only to holders who
have not checked in yet — protects exactly that moment. It is a small,
buildable change to the check-in flow, it works with the badges and check-ins
as they already exist, and its cause is direct: fewer reset streaks means
more daily check-ins.

## Run

```sh
python3 main.py        # writes /output/entry.txt (or $OUTPUT_DIR/entry.txt)
```

The program is deterministic, uses only the Python standard library, and makes
no network calls. The output is one sentence of 153 characters, inside the
competition gate of 1–240 characters of UTF-8 text.

## License

MIT — see [LICENSE](LICENSE).
