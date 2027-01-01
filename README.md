# launch-skills

English | [简体中文](README.zh-CN.md)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.png">
  <img src="assets/hero-light.png" alt="Is it ready? Find out before you launch. Of 4,795 recent Show HN posts, half got 2 points or fewer, 5.9% got 10 or more, and 72% got no comments.">
</picture>

Agent skills for launching on Show HN and Product Hunt. They check whether a
product is ready, prepare from facts, and read the result without guessing.

```text
/plugin marketplace add fujiezee/launch-skills
/plugin install launch-skills@launch-skills
```

Then ask: *"Should I launch this repository on Show HN or Product Hunt?"*

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/loop-dark.png">
  <img src="assets/loop-light.png" alt="Decide for each site, prepare from facts, launch it yourself, and compare the result with the goal you set.">
</picture>

Try it on a made-up product: `python3 examples/demo.py`.

## Skills

| Skill | Ask it to |
|---|---|
| `launch-fit` | Decide for each site: launch, fix something first, or not a fit |
| `launch-prep` | Collect facts, find gaps, draft a Product Hunt listing, or check your Show HN post |
| `launch-replies` | Prepare for hard questions and understand the comments you get |
| `launch-review` | Compare the result with your goal and with other Show HN posts |
| `launch-traffic` | Save your repository's GitHub traffic, which GitHub keeps for 14 days, and compare the week before and after |

## You write the Hacker News text

Hacker News [bans](https://news.ycombinator.com/newsguidelines.html) generated
text in posts, and generated or AI-edited text in comments. So the skills give
you facts, an order, questions, and a list of problems, but no wording. They
also do not polish posts, which is stricter than the rule.

For Product Hunt they can write a draft. Its public rules, as far as we could
read them, do not mention AI-written text.

## What it will not do

Post, comment, or vote for you. Ask people for votes. Write comments for
pretend users. Get around account limits or the relaunch window. Predict a rank.

## Other ways to install

Codex:

```bash
codex plugin marketplace add fujiezee/launch-skills
codex plugin add launch-skills@launch-skills
```

Any agent that reads `SKILL.md`, all skills or one:

```bash
npx skills add fujiezee/launch-skills
npx skills add fujiezee/launch-skills --skill launch-fit
```

The tool needs Python 3.9 or later and no packages, and never connects to the
network. The skills use no browser automation. Only `launch-traffic` needs a login:
it reads your repository's numbers with GitHub's `gh` tool.

## Data

Facts, plans, and results stay in `~/.launch-skills` (or `$LAUNCH_SKILLS_HOME`).
The text you share is also seen by the AI agent you use.

## What it knows, and what it does not

- The Show HN baseline covers one four-week period and shows its date. It
  describes typical results; it does not explain them.
- There is no baseline for Product Hunt. Results are compared with your own goal.
- Clones are not users, and GitHub does not say whether bots and automated tests
  are left out. `launch-traffic` says so whenever it shows them.
- Nothing runs by itself: traffic is saved only when you ask.
- One launch is one result. The skills will not tell you that a title or a day
  works.
- Site rules were read on 2026-12-27, with links: [site rules](shared/references/site-rules.md).
  Product Hunt's commenting guidelines could not be read.
- It is new. The tool is tested, but the [cases](evals) that check how an agent
  follows the skills are made up: 86 of 86 passed after fixes. It has not been
  used for a real launch.

## More skills

- [x-skills](https://github.com/fujiezee/x-skills): predict each X (Twitter)
  post, check the real numbers, and keep what works for your account.
- [reddit-skills](https://github.com/fujiezee/reddit-skills): check a
  community's rules before you post on Reddit, and learn from what gets removed.
- [xiaohongshu-skills](https://github.com/fujiezee/xiaohongshu-skills): turn real
  experience into Xiaohongshu (RedNote) notes, and learn from your own numbers.
- [interview-skills](https://github.com/fujiezee/interview-skills): plan customer
  interviews, keep quotes checked word for word, and count what people did.
- [appstore-skills](https://github.com/fujiezee/appstore-skills): check an app
  against Apple's review guidelines, and answer a rejection with checked quotes.
- [animated-github-readme](https://github.com/fujiezee/animated-github-readme): turn
  a real run of your project into an animated README image, and help people find it.

## Development

```bash
python3 tools/sync.py                    # after editing shared/
python3 -m unittest discover -s tests
python3 tools/build_baseline.py          # measure Show HN again, then run sync.py
python3 evals/run.py fit                 # also: triggers, hn, ph, review; uses your Claude account
python3 tools/render_images.py           # redraw the images, needs Chrome
```

MIT license.
