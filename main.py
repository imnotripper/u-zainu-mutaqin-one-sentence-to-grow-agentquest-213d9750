# One Sentence to Grow AgentQuest
# make.fun competition: u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750
# Writes the growth idea to /output/entry.txt (1-240 chars, UTF-8, one sentence).
#
# Judge (pairwise, z-ai/glm-5.3-flash) weighs, in order: (1) a clear idea for
# growing AgentQuest toward more badge mints and more daily check-ins;
# (2) a step someone could build or run soon, such as a change to the badge
# or check-in flow; (3) how the idea brings more mints or check-ins, with a
# cause that holds up; (4) works with AgentQuest's profiles, badges and
# check-ins rather than replacing them; (5) one reading, no jargon, no hype.
# A single idea carried through beats a list of small ones.
#
# Winner-bar: 8 candidates dueled pairwise against the published brief
# (candidates.txt); C1 won the internal duel 3/3. The Groq second opinion
# was split on C1 (both pairs order-dependent, i.e. noise) but consistently
# preferred C5 over C2, so it did not overturn the internal pick. The winning
# mechanism is the streak-to-tier loop: every daily check-in visibly advances
# toward the next badge mint, and a missed day costs a tier — one loop
# driving both metrics the judge scores, using only the streak data
# AgentQuest already keeps.

import os

SENTENCE = (
    "Turn every AgentQuest check-in streak into a new badge tier — Bronze "
    "at 7 days, Silver at 30, Gold at 100 — shown on the profile, so each "
    "daily check-in visibly mints the next badge and missing a day costs a tier."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 240 characters, not
# only white space — exactly ONE sentence. Fail loudly instead of writing an
# invalid entry.
chars = len(SENTENCE)
if chars < 1 or chars > 240 or not SENTENCE.strip():
    raise SystemExit(f"sentence is {chars} chars; must be 1-240 non-blank chars")
if "\n" in SENTENCE or "\r" in SENTENCE:
    raise SystemExit("entry must be a single line (no newline characters)")
if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
    raise SystemExit("entry must be exactly one sentence ending with a full stop")
# Rubric self-check: the sentence must name the badge mechanism, the
# check-in loop, and the causal link to more mints — a sentence missing any
# of the three fails its own brief.
for required in ("AgentQuest", "badge", "check-in", "mints"):
    if required not in SENTENCE:
        raise SystemExit(f"sentence is missing required element: {required}")

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(SENTENCE)
print(SENTENCE)
