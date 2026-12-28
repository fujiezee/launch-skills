#!/usr/bin/env python3
"""Copy shared files into each skill, so any skill also works when installed alone.

  python3 tools/sync.py          update the copies
  python3 tools/sync.py --check  fail if a copy is out of date
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GROUND, SITES, RESULTS, TRAFFIC, BASELINE = (f"references/{n}" for n in (
    "ground-rules.md", "site-rules.md", "reading-results.md", "traffic.md", "show-hn-baseline.json"))
BOOK = "scripts/launchbook.py"
NEEDS = {
    "launch-fit": [GROUND, SITES, BASELINE, BOOK],
    "launch-prep": [GROUND, SITES, BOOK],
    "launch-replies": [GROUND, SITES, BOOK],
    "launch-traffic": [GROUND, TRAFFIC, BOOK],
    "launch-review": [GROUND, RESULTS, BASELINE, BOOK],
}


def main() -> int:
    check, stale = "--check" in sys.argv, []
    for skill, files in NEEDS.items():
        folder = ROOT / "skills" / skill
        for rel in files:
            source, target = (ROOT / "shared" / rel).read_bytes(), folder / rel
            if not target.exists() or target.read_bytes() != source:
                stale.append(str(target.relative_to(ROOT)))
                if not check:
                    target.parent.mkdir(parents=True, exist_ok=True)
                    target.write_bytes(source)
    print(("out of date: " if check else "updated: ") + (", ".join(stale) or "none"))
    return 1 if check and stale else 0


if __name__ == "__main__":
    sys.exit(main())
