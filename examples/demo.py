#!/usr/bin/env python3
"""From the first facts to the review of one made-up launch, with a simulated clock.

The product and its results are synthetic. The Show HN baseline is real.

  python3 examples/demo.py
"""
import contextlib
import datetime as dt
import io
import json
import os
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "shared" / "scripts"))
import launchbook  # noqa: E402

clock = dt.datetime(2026, 12, 28, 14, tzinfo=launchbook.UTC)
launchbook.now = lambda: clock


def run(*args, stdin=""):
    out, sys.stdin = io.StringIO(), io.StringIO(stdin)
    with contextlib.redirect_stdout(out):
        if launchbook.main([str(a) for a in args]):
            raise SystemExit("demo failed")
    return json.loads(out.getvalue())


with tempfile.TemporaryDirectory() as folder:
    os.environ["LAUNCH_SKILLS_HOME"] = folder
    sys.stdout.reconfigure(encoding="utf-8")
    print("SYNTHETIC PRODUCT AND RESULTS, REAL BASELINE\n")
    for text, source in (("Finds duplicate photos on your own computer", "README"),
                         ("Built after collecting 60,000 photos from 3 old phones", "maker"),
                         ("Cannot compare videos yet", "maker")):
        print(f"Fact {run('fact-add', '-', '--source', source, stdin=text)['id']}   {text} ({source})")
    listing = {"name": "Dupes", "tagline": "Find duplicate photos on your own computer",
               "description": "Finds copies among 60,000 photos. Trusted by 5,000 people."}
    r = run("listing-check", "-", stdin=json.dumps(listing))
    size = r["lengths"]["tagline"]
    print(f"\nTagline   {size['characters']} of {size['limit']} characters")
    print(f"Cut       {', '.join(r['numbers_not_in_facts'])} people: not in the facts\n")
    p = run("plan", "--site", "hn", "--goal", "people outside my circle try it", "--metric", "installs in 7 days",
            "--target", "20", "--change-if", "under 5 installs: talk to 5 people with old phones before building more")
    print(f"Plan {p['id']}   {p['target']:.0f} {p['metric']}, recorded before launch")
    run("launched", "L1")
    clock += dt.timedelta(hours=5)
    early = run("result", "L1", "--points", "3", "--comments", "0")
    print(f"5 hours   3 points: {early['show_hn_note']}")
    clock += dt.timedelta(days=7)
    done = run("result", "L1", "--points", "4", "--comments", "2", "--value", "23")
    b, points = done["show_hn"]["baseline"], done["show_hn"]["points"]
    print(f"7 days    4 points: more than {points['percent_of_posts_lower']:.0f}% of {b['posts']:,} Show HN posts, median {points['median']}")
    print(f"          measured {b['measured_on']}, posts from {b['period']}")
    print(f"Goal      23 installs: {'met' if done['goal_met'] else 'missed'}")
    print(f"\n{run('review')['note']}")
