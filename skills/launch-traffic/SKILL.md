---
name: launch-traffic
description: "Save and read a GitHub repository's traffic (views, clones, referrers, stars) before and after a launch, because GitHub keeps only 14 days. Use for \"did my launch bring visitors to the repo\", \"save my GitHub traffic\", \"where do my repo's visitors come from\", \"I have 80 clones, are those users\", \"看看仓库的访问量\", \"发布后有多少人来看仓库\", \"克隆数是不是用户数\". Not for points and comments on Show HN or Product Hunt (launch-review), website analytics, git clone problems, or getting more stars."
---

# Launch Traffic

Read `references/ground-rules.md` and `references/traffic.md`.

1. **Read the numbers.** They need write access to the repository. With the `gh`
   tool, in a temporary folder:

   ```bash
   gh api repos/OWNER/NAME/traffic/views > views.json
   gh api repos/OWNER/NAME/traffic/clones > clones.json
   gh api repos/OWNER/NAME/traffic/popular/referrers > referrers.json
   gh api repos/OWNER/NAME --jq .stargazers_count
   ```

   These only read. If `gh` is missing or not signed in, the user can type the
   numbers from Insights → Traffic; then answer without saving days.
2. **Save them:** `launchbook.py traffic-add OWNER/NAME --views views.json --clones clones.json --referrers referrers.json --stars N`.
   Tell the user the `read_again_before` date: later than that, days are lost.
   Nothing runs by itself. For a launch, read once before it and once 8 days
   after.
3. **Show them:** `launchbook.py traffic OWNER/NAME --plan L1`, or
   `--since <launch date>` without a plan.
4. **Answer:**
   - views first, then referrers, then stars; clones last, with the warning
   - before and after as plain counts, only when both weeks are complete.
     Otherwise say when they will be
   - days that are missing
   - what this does not show, in one or two lines

If the goal of the launch was something else, such as installs or replies, say
that traffic does not answer it.
