---
name: launch-fit
description: "Decide whether a product or open-source project should launch on Show HN (Hacker News) or Product Hunt now, later, or not at all, by checking it against each site's published rules. Use for \"should I launch on Product Hunt\", \"is this ready for Show HN\", \"can I post my project on Hacker News\", \"can I relaunch on Product Hunt\", \"where should I launch this\", \"这个项目适合发 Show HN 吗\", \"要不要上 Product Hunt\", \"现在可以首发了吗\". Not for preparing the post (launch-prep), results of a past launch (launch-review), deployments or releases, or posts on Reddit, X, or Xiaohongshu."
---

# Launch Fit

Read `references/ground-rules.md` and `references/site-rules.md`.

1. **Find out what it is.** Read the repository or text the user points to. You
   need: what it does, whether they made it, how someone tries it today, how
   much work is behind it, whether they can answer comments on the day, and for
   Product Hunt the date of any earlier launch. Ask only for what would change
   the verdict; with enough to decide, decide.
2. **Judge each site they asked about on its own**, or both when they named none:

   | Verdict | When |
   |---|---|
   | launch | No rule is broken and people can try it now |
   | fix first | A rule or a missing piece blocks it, and the user can change that |
   | not a fit | The site does not take this kind of thing |

   Only a rule from `site-rules.md` or a product nobody can try blocks a launch.
   A sign-up step, a rough design, a small audience, or a crowded field does not.
   On Product Hunt, something that is not featured can still be submitted: call
   it "not a fit" and say that this is the reason.
3. **Answer** with the verdict for each site first. For each reason, give the
   fact and the rule with its link. Put advice under a separate heading, at most
   three items, and say it is advice.
4. **Set expectations** for Show HN in one line, from `launchbook.py baseline`,
   with its date and sample. Do not turn it into a forecast.

"Do not launch this yet" is a good answer. So is "it is ready": do not look for
problems to seem thorough. When something is unknown, such as whether their
account is restricted, say how they can find out.
