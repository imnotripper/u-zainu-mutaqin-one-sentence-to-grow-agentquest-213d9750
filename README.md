[![make.fun · u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/imnotripper/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)
[![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/imnotripper/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750)

# One Sentence to Grow AgentQuest

Entry for [make.fun bounty u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750): one sentence holding the best idea for growing AgentQuest — more badge mints and more daily check-ins.

> Turn every AgentQuest check-in streak into a new badge tier — Bronze at 7 days, Silver at 30, Gold at 100 — shown on the profile, so each daily check-in visibly mints the next badge and missing a day costs a tier.

## Why this sentence

- **One idea, carried through:** the check-in streak itself becomes the badge ladder. No list of small ideas, no side quest — a single loop.
- **Concrete and buildable soon:** tier thresholds on streak data AgentQuest already keeps, plus a profile display. No new product, no new flow.
- **Cause that holds up:** every daily check-in visibly advances toward the next mint, so check-ins rise; every mint is a badge, so mints rise with them; missing a day costs a tier, so the streak is worth protecting.
- **Works with what exists:** profiles, badges and check-ins stay exactly as they are — the idea only ties them together.
- **One reading:** 213 characters, one sentence, no jargon, no hype.

## How it runs

`main.py` writes the sentence (213 chars, inside the 1–240 gate) to `/output/entry.txt` and fails loudly if the text ever leaves the gate.

## How it was chosen

8 candidates were written against the published judge brief (`candidates.txt`) and dueled pairwise: the winner (C1) took the internal duel 3/3. The Groq second opinion was split on C1 (both C1 pairs came out order-dependent, i.e. noise) but consistently preferred C5 over C2, so it did not overturn the internal pick. The streak-to-tier loop won because it is the only candidate whose mechanism drives both scored metrics — check-ins and mints — in a single loop, with the most concrete buildable step.
