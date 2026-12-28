# GitHub traffic

Read on 2026-12-27 in GitHub's pages for the
[API](https://docs.github.com/en/rest/metrics/traffic) and the
[traffic graph](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository).

| What | What GitHub says |
|---|---|
| Period | The last 14 days. Older days cannot be fetched |
| Who can read it | People with write access to the repository |
| Days | UTC. Views and clones update every hour, referrers and pages every day |
| Clones | Full clones, not fetches |
| Delay | Not stated. On 2026-12-28 at 15:45 UTC, that day was not in the answer yet |
| Referrers | The top 10. The graph leaves out search engines and GitHub itself |

**Not stated:** whether your own visits, bots, and automated tests are left out.

**Clones are not users.** A project of ours showed 48 clones by 27 "unique
cloners" on a day when one person had viewed its page. Its own tests and install
checks ran that day; the rest could not be explained. Never report clones as
installs or users.

**Unique visitors** hold for the period they were counted in. Do not add up days
or readings.

**Before and after** shows that numbers changed in the week of the launch, not
that the launch did it. Other posts, a mention elsewhere, or a release in the
same week can do the same. A referrer is better evidence: it says where a visit
came from. Many visits come without one.

**Small numbers.** From 2 views to 6 is four views, not "up 200%".

**Stars** are a sign of interest, not of use. Paying for them, trading them, or
automating them breaks
[GitHub's rules](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies).
