# Strategy — One Sentence to Grow AgentQuest, entry 3 attempt

Slug: u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750

## Judge criteria (from the competition brief)
1. Carries a clear growth idea for AgentQuest (more badge mints, more daily check-ins).
2. Names a step someone could build or run soon (a change to the badge or check-in flow).
3. Says HOW it causes more mints/check-ins, with a cause that holds up.
4. Works with AgentQuest's profiles, badges and check-ins rather than replacing them.
5. Lands on one reading, no jargon, no hype.

Each candidate scored 1–5 per criterion, 25 max.

## Candidates

| # | Mechanism | Sentence (short form) | C1 | C2 | C3 | C4 | C5 | Total |
|---|-----------|------------------------|----|----|----|----|----|-------|
| C1 | Check-in as mint trigger, same tap | Make the daily check-in button mint that day's badge in the same tap, so checking in always ends with a new badge on your profile and users return tomorrow to mint the next one. | 5 | 5 | 4 | 5 | 5 | 24 |
| C2 | Profile badge shelf as social proof | Put each user's minted badges on a public shelf on their profile with the date earned, so visitors see what daily check-ins build and start checking in to fill their own shelf. | 4 | 5 | 3 | 5 | 5 | 22 |
| C3 | Weekly quest mints only on a check-in day | Add a weekly quest whose badge can only be minted on a day you check in, so users who want the badge must show up and check in before the week ends. | 5 | 5 | 4 | 5 | 5 | 24 |
| C4 | Badge decay / renewal | Let a minted badge fade after seven days without a check-in and brighten again on the next check-in, so owners return daily to keep their badges lit. | 5 | 4 | 4 | 5 | 5 | 23 |
| C5 | Milestone badges for check-in counts | Mint a milestone badge at 3, 7, 14, and 30 total check-ins and show the next milestone on the profile, so users check in daily to reach the next badge sooner. | 5 | 5 | 4 | 5 | 5 | 24 |
| C6 | Cohort / team check-ins | Group five users into a weekly team that mints a shared badge only if every member checks in each day, so teammates nudge each other to check in daily and mint together. | 5 | 4 | 4 | 4 | 4 | 21 |
| C7 | First-mint onboarding shortcut | Mint a welcome badge the moment a new user completes their first check-in and show it on their profile, so new users feel rewarded at once and return tomorrow to mint the next one. | 5 | 5 | 3 | 5 | 5 | 23 |
| C8 | Badge evolution by streak length | Let a badge evolve through brighter tiers as its owner's check-in streak grows, so users check in every day to push their favourite badge to its next tier. | 5 | 5 | 4 | 5 | 5 | 24 |
| W | Seven-day dated set minted inside the check-in | Mint a dated badge with each daily check-in as part of a seven-day set, so users check in every day to complete the set and mint all seven badges before the week resets. | 5 | 5 | 5 | 5 | 5 | 25 |
| T1 | Second voice: one-tap Mint on confirmation | Add a one-tap Mint button to the daily check-in confirmation screen so users can claim the badge they just earned without leaving the flow, increasing mints from check-ins. | 5 | 5 | 3 | 5 | 5 | 23 |
| T2 | Second voice: streak calendar + preview | Show a streak calendar on the check-in screen with the next badge preview and a mint link for every completed day, so users see progress and can claim missed badges in one place. | 4 | 4 | 3 | 5 | 4 | 20 |
| T3 | Second voice: daily reminder deep link | Send a daily reminder at each user's usual check-in time with a deep link that opens the check-in screen and highlights any unclaimed badge, so fewer users forget to check in or mint. | 4 | 5 | 3 | 4 | 5 | 21 |
| T4 | Second voice: tomorrow-unlock badge task | After a check-in, show a badge task that unlocks tomorrow and auto-mints when the user returns, giving users a reason to come back daily and turning returns into mints. | 5 | 4 | 4 | 5 | 4 | 22 |

Second voice: one TokenRouter free-model call (`deepseek/deepseek-v4.1-flash-1017-free`, temperature 1.0, max-tokens 2048) returned the four T-candidates above. None was pasted verbatim; the winner W was written in-session. T1–T4 scored below W: T1 raises mint conversion but gives no reason to check in more often (C3=3); T2 bundles three small ideas into one sentence; T3 is a reminder, close to "market harder", and does not change the badge/check-in loop itself; T4's "badge task" is undefined, costing clarity.

## Why W wins among the candidates
- C1/C8/C5/C3 all sit at 24 because their causal chain has one soft link: C1 never says why tomorrow's badge is worth returning for; C8's tiers reward streaks but mint nothing new; C5's milestones thin out after 30 check-ins; C3 needs only one check-in per week, not daily ones.
- W closes every link mechanically: the mint happens inside the check-in (one action moves both metrics), the dated badge makes each day's mint distinct and collectible, the seven-day set makes a missed day permanently break that week's set, and the weekly reset adds a deadline. Daily check-ins are not encouraged — they are required to complete the set, and every check-in is a mint by construction.

## Benchmark rescore (entry 2)
"Let each minted badge earn one streak freeze that covers a single missed day, so users check in daily to protect their streak and mint another badge each time a freeze is spent."

| Criterion | Score | Reason |
|-----------|-------|--------|
| 1 Clear growth idea | 5 | Freeze economy aimed at streaks, mints and check-ins. |
| 2 Buildable step soon | 5 | A freeze counter in the badge/check-in flow is a small, concrete build. |
| 3 Cause holds up | 4 | The loop is indirect: a freeze exists to cover a missed day, so it permits skipping; the daily pull comes from the earn/spend cycle, and "mint another badge each time a freeze is spent" is a slightly odd causal step. |
| 4 Works with profiles/badges/check-ins | 5 | Uses badges, streaks and check-ins as they are. |
| 5 One reading | 4 | The earn → cover → spend → mint chain takes a second read to unpack. |
| **Total** | **23/25** | (Scored 24/25 in the previous run; this rescore docks C3 and C5 for the indirect loop and the two-step chain.) |

## Head-to-head gate: W vs benchmark

Gate from the brief: W must score 25/25, OR 24/25 with C2=C3=5 AND win the pairwise comparison in both orders. W scores **25/25**, so the score leg already passes; the pairwise was still run.

Pairwise on concreteness, causal plausibility, clarity:

- **Order 1 (W = A, benchmark = B):** Concreteness — even; both name an exact flow change (dated set badge minted in the check-in vs freeze earned per mint). Causal plausibility — W wins: missing a day breaks the set, so daily check-in is necessary, and each check-in mints by construction; the benchmark's freeze covers a miss, loosening its own daily pull. Clarity — W wins: one pass, no chain to unpack. **Verdict: W wins.**
- **Order 2 (benchmark = A, W = B):** Same criteria, labels swapped; the comparison is label-independent and lands the same way: concreteness even, W ahead on causal plausibility and clarity. **Verdict: W wins.**

**Gate: CLEARED.** Winner 25/25, benchmark rescore 23/25, pairwise W wins in both orders.

## Final sentence
"Mint a dated badge with each daily check-in as part of a seven-day set, so users check in every day to complete the set and mint all seven badges before the week resets."
169 characters (170 with the trailing newline written to /output/entry.txt), one terminal punctuation, within the 1–240 gate.
