#!/usr/bin/env python3
"""Measure how recent Show HN posts did. Maintainer tool; the skills never run it.

Reads the public Hacker News search API and writes
shared/references/show-hn-baseline.json. No titles or names are stored.

  python3 tools/build_baseline.py && python3 tools/sync.py
"""
import concurrent.futures as cf
import datetime as dt
import json
import statistics
import time
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "shared/references/show-hn-baseline.json"
MIN_AGE, MAX_AGE = 3, 31  # days
STEP = 6 * 3600           # keeps each request under the API's 1,000-result cap


def fetch(start):
    query = urllib.parse.urlencode({"tags": "show_hn", "hitsPerPage": 1000,
                                    "numericFilters": f"created_at_i>={start},created_at_i<{start + STEP}"})
    with urllib.request.urlopen(f"https://hn.algolia.com/api/v1/search_by_date?{query}", timeout=30) as r:
        data = json.load(r)
    if data["nbHits"] > len(data["hits"]):
        raise SystemExit("a time window holds too many posts; lower STEP")
    return data["hits"]


def summary(values):
    v = sorted(values)
    return {"median": statistics.median(v), "p90": v[int(0.9 * len(v))]}


if __name__ == "__main__":
    now = int(time.time())
    with cf.ThreadPoolExecutor(4) as pool:
        posts = {h["objectID"]: h for hits in pool.map(fetch, range(now - MAX_AGE * 86400, now - MIN_AGE * 86400, STEP)) for h in hits}
    points = [h.get("points") or 0 for h in posts.values()]
    comments = [h.get("num_comments") or 0 for h in posts.values()]
    skill = [h.get("points") or 0 for h in posts.values() if "skill" in h["title"].lower()]
    day = lambda age: dt.datetime.fromtimestamp(now - age * 86400, dt.timezone.utc).date().isoformat()
    share = lambda v, n: round(100 * sum(x >= n for x in v) / len(v), 1)
    result = {
        "source": "Hacker News search API, tag show_hn", "measured_on": day(0), "period": f"{day(MAX_AGE)} to {day(MIN_AGE)}",
        "posts": len(posts),
        "limits": "One period only. Posts that were removed may be missing. Points and comments are as read on the measuring date.",
        "points": {**summary(points), "percent_10_or_more": share(points, 10), "percent_50_or_more": share(points, 50),
                   "histogram": dict(sorted(Counter(points).items()))},
        "comments": {**summary(comments), "percent_none": round(100 - share(comments, 1), 1),
                     "histogram": dict(sorted(Counter(comments).items()))},
        "skill_in_title": {"posts": len(skill), "median_points": statistics.median(skill), "percent_10_or_more": share(skill, 10)},
    }
    OUT.write_text(json.dumps(result, separators=(",", ":")) + "\n", encoding="utf-8")
    print({k: v for k, v in result.items() if k not in ("points", "comments")})
