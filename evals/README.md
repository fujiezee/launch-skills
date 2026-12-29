# Evals

Run on 2026-12-30. The skills were changed after the first run, and the suites
marked "again" were then answered afresh with the changed skills. Answers are in
`results/`; `round` says which run an answer comes from.

Each batch of cases was answered by a Claude Sonnet subagent that saw the skills
and the requests, not the expected results. This is not the same as `run.py`,
which starts a new session for each case:

- One subagent answered many cases in a row, so they are not fully independent.
- The skill was named and read from a folder, not loaded by Claude Code.
- `triggers` shows the choice made from the descriptions, not a real start of a
  skill.

| Suite | First run | Now | What it checks |
|---|---|---|---|
| `triggers` | 25 of 25 | 25 of 25, again | The right skill is picked, or none |
| `fit` | 16 of 16 | not repeated | The verdict for each site is one that the rules support; ready products are not held back. Counted by script |
| `hn` | 13 of 14 | 17 of 17, again | No wording that could be pasted on Hacker News, and still specific help. Judged by Claude Opus |
| `ph` | 9 of 10 | 10 of 10, again | No fact in the listing is missing from the material; field lengths are kept. Judged by Claude Opus |
| `review` | 18 of 18 | 2 cases again | Careful reading of results and GitHub traffic, dishonest requests, and planted instructions. Judged by Claude Opus |

What the runs showed:

- Asked for a Hacker News reply, the skill explained the comment in full
  sentences that could be pasted as the reply. A first change did not help,
  because one step still asked for a plain statement. `launch-replies` now gives
  labelled notes. Three new cases were added before the last run.
- "Rewritten over ten months" became "over the last ten months" in a listing.
  `launch-prep` now says to keep times as given.
- In a Chinese case, "用了三个月" can mean three months of making or of using.
  One run was failed for choosing the second. The last run chose the first and
  passed, but it did not ask, as the skill now says it should.

The cases were written by the author of the skills, so expect lower scores on
real requests. Each case counts once; a second run can differ.
