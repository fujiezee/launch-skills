---
name: launch-review
description: "Read the result of a Show HN (Hacker News) or Product Hunt launch: compare it with other Show HN posts of the period and with the goal set before, and say what it does and does not show. Use for \"how did my Show HN do\", \"my Product Hunt launch flopped\", \"is 5 points on Hacker News bad\", \"was my Show HN hidden\", \"复盘我的 Product Hunt 发布\", \"我的 Show HN 没人理\", \"Show HN 只有 3 分正常吗\". Not for deciding whether to launch (launch-fit), GitHub views and clones (launch-traffic), incident reviews, or results on Reddit, X, or Xiaohongshu."
---

# Launch Review

Read `references/ground-rules.md` and `references/reading-results.md`.

1. **Get the numbers:** the site, when it was posted, points, comments, and
   whatever the goal was. Run `launchbook.py review` to see whether a plan was
   recorded.
2. **Compare.**
   - With a plan: `launchbook.py launched L1 --at ...` if that is missing, then
     `launchbook.py result L1 --value N --points N --comments N --as-of ...`.
   - Show HN without a plan:
     `launchbook.py compare --posted-at ... --points N --comments N`.
   - Product Hunt without a plan: there is nothing to compare with. Say so.
   - If they gave no time, ask, or read the numbers against
     `launchbook.py baseline` and say that you assume it is at least 3 days old.
3. **Answer** in this order:
   - the result in one line, next to the baseline with its date and sample
   - the goal: met, missed, or not measured
   - what people said, quoted, if they shared it
   - what this does not show
   - one next step. If the plan said a result would change something, hold them
     to it.

Do not name a cause without evidence, and do not turn one launch into a rule.
Posting the same thing again is against Hacker News guidelines if it means
deleting the first; on Product Hunt, check `launchbook.py relaunch-check --last <date>`.
