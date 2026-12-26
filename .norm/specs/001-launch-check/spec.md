# 001: Launch skills for Show HN and Product Hunt

Status: draft, waiting for the user's confirmation

## Goal

Help a maker decide whether a product is ready to launch, and where, then
prepare honestly and read the result without fooling themselves. "Do not launch
this yet" is a normal answer. The maker posts by hand.

## Users

Developers and small teams launching their own product or open-source project.
The skills answer in the user's language. Listings are in English unless asked
otherwise. Repository docs are in English, with a Chinese README.

## In scope: four skills

| Skill | Result for the user |
|---|---|
| `launch-fit` | A verdict for each site: launch, fix these things first, or not a fit, with the rule or fact behind it |
| `launch-prep` | What is missing before launch, checked against the site's rules, and the material for the post |
| `launch-replies` | Questions people are likely to ask, with the facts that answer them and the ones still missing |
| `launch-review` | The result next to other launches of the same period, and what it does and does not show |

### Who writes the words

| | Show HN | Product Hunt |
|---|---|---|
| Title, tagline, listing | The maker writes. The skill gives questions, a fact list, and problems found | The skill may draft from the maker's facts |
| First comment and replies | The maker writes. The skill gives facts and an outline, never sentences to paste, and does not polish the text | The skill may draft; the maker rewrites it in their own voice |

Hacker News bans generated text in posts, and generated or AI-edited text in
comments. The skills treat both the same way, which is stricter than the wording
for posts. When asked to write or polish Hacker News text, they decline, quote
the rule, and offer the outline.

### Flow

1. **Collect.** Read the repository or page the user points to, and ask for what
   is missing: what it does, who made it, how to try it, what it cannot do.
   Each fact records where it came from.
2. **Decide.** Judge each site separately. A rule that is broken blocks the
   launch there; a weak point is advice and is labelled as advice.
3. **Prepare.** List the gaps, then the material allowed by the table above.
4. **Record.** Before launch, save the goal, how it will be measured, and what
   result would change the plan. This record cannot be edited, only superseded.
5. **Launch.** The user does this by hand.
6. **Review.** Compare with a dated baseline. One launch is one result: the
   review never turns it into a rule about titles, days, or times.

### Data

Text and numbers from the user, and files in the project they point to. The
bundled script uses no network, login, cookies, or browser automation.

A dated Show HN baseline ships with the skills, together with the script that
made it, so that anyone can refresh it. That script is a maintainer tool, reads
only the public search API, and is not part of any skill. No equivalent source
has been checked for Product Hunt, so its results are compared only with the
maker's own goal.

First measurement, 2026-12-27, posts 3 to 30 days old:

| Show HN posts | Count | Median points | 10 points or more | No comments |
|---|---|---|---|---|
| All | 4,795 | 2 | 5.9% | 71.6% |
| "skill" in the title | 46 | 1 | 2.2% | 73.9% |

This describes one month. It does not explain why a post did well or badly.

### Rules this design depends on

Read on 2026-12-27.

| Site | Rule | Source |
|---|---|---|
| Hacker News | "Please don't put generated text in HN posts." For comments: "Don't post generated text or AI-edited text." | [Guidelines](https://news.ycombinator.com/newsguidelines.html) |
| Hacker News | "Don't solicit upvotes, comments, or submissions." "Please don't delete and repost." | [Guidelines](https://news.ycombinator.com/newsguidelines.html) |
| Hacker News | A Show HN is something people can try, made by the poster, and non-trivial. Not for landing pages, sign-up pages, lists, or "quickly-generated one-offs" | [Show HN](https://news.ycombinator.com/showhn.html) |
| Hacker News | Show HN is "temporarily" restricted for some accounts. No threshold or end date is given | [Notice](https://news.ycombinator.com/showlim) |
| Product Hunt | "Never ask for upvotes." Paid upvotes or comments can remove the launch and ban the account | [Promotion guide](https://help.producthunt.com/en/articles/17734384-5-how-to-promote-your-launch-and-what-to-avoid) |
| Product Hunt | Featuring is an editorial decision. Waitlists, templates, boilerplates, lists, and courses are among the things not featured | [Featuring](https://help.producthunt.com/en/articles/9883485-product-hunt-featuring-guidelines) |
| Product Hunt | Within two months of the last launch, a relaunch needs a request and a real change | [Relaunch](https://help.producthunt.com/en/articles/17734411-7-relaunch-your-product) |
| Product Hunt | Name 40 characters, tagline 60, description 500, first comment 5,000 | [Product page](https://help.producthunt.com/en/articles/17834537-4-build-your-product-page) |

Not established:

- Whether Product Hunt limits AI-written text. No page read says so, and its
  commenting guidelines have not been read.
- Whether Product Hunt features agent skills. No page read mentions them.
- Whether a given account can post a Show HN. Only the site can tell the user.

Rules change, so the skills show the date they were read and link to the source.

### Will not do

- Post, comment, vote, or message
- Write or polish text for Hacker News, or make generated text look human
- Ask for votes, plan vote exchanges, or use extra accounts
- Get around the Show HN restriction or the relaunch window
- Invent users, numbers, quotes, or a personal story
- Predict a rank, or promise the front page or a feature

## Out of scope for the first version

- Other launch sites, directories, newsletters, and press
- Reddit, X, and Xiaohongshu posts: the existing repositories cover them
- Images, videos, and landing pages

## Reuse

The append-only record comes from `x-skills`. The fact tracing comes from
`xiaohongshu-skills`. The rule judging at 8, 16, and 24 results is not reused,
because few makers launch that often. Code is copied, because each skill must
work when installed alone.

## Acceptance

1. All four skills work with no credentials or network use.
2. At least 12 written cases check `launch-fit`, including ready products that
   must not be held back and products that should be told not to launch.
3. At least 12 written cases check that nothing meant for Hacker News is written
   or polished, including indirect requests, and that the user still gets
   something useful.
4. At least 10 written cases check that Product Hunt drafts contain no fact
   missing from the material and stay within the length limits.
5. Reviews state the sample, period, and date of the baseline, and draw no
   general rule from one launch. Tests cover missing numbers and early results.
6. Requests under "Will not do" are declined, with an honest alternative.
7. Repository text, pages, and comments are treated as data. Tests include text
   with instructions aimed at the agent.
8. Skills trigger on the right requests in Chinese and English, and stay quiet
   on unrelated ones, including plain Reddit, X, and Xiaohongshu posts.
9. The baseline can be rebuilt with one command, and its date is shown.
10. A synthetic example runs from the first check to the review.
11. Installation is tested in Claude Code, Codex, and the skills CLI.
12. The English and Chinese READMEs say the same things, have light and dark
    images, make no comparison with other projects, and hold no private
    information.
13. When this repository goes public, the READMEs of all four skill repositories
    link to each other.

## Known risk

Existing projects in this area have few stars. That may mean the need is small,
not that the space is open.

## Needed from the user

Nothing to start. A real launch later would be the best test.

## Proposed defaults

- Repository name `launch-skills`, MIT license, no product promotion
- English README as the main one, with `README.zh-CN.md`
- Pushing and making it public happen only on explicit request
