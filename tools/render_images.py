#!/usr/bin/env python3
"""Draw the README images in English and Chinese. Needs Google Chrome.

Numbers come from the baseline file and examples/demo-output.txt.

  python3 tools/render_images.py [--chrome <path>]
"""
import argparse
import concurrent.futures as cf
import json
import re
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = json.loads((ROOT / "shared/references/show-hn-baseline.json").read_text(encoding="utf-8"))
DEMO = (ROOT / "examples/demo-output.txt").read_text(encoding="utf-8")
BINS = (("0-1", 0, 1), ("2", 2, 2), ("3", 3, 3), ("4-5", 4, 5), ("6-9", 6, 9), ("10-49", 10, 49), ("50+", 50, 10**9))
COUNTS = [sum(n for p, n in BASE["points"]["histogram"].items() if lo <= int(p) <= hi) for _, lo, hi in BINS]
POSTS, MEDIAN = BASE["posts"], BASE["points"]["median"]
FEW, NONE = BASE["points"]["percent_10_or_more"], BASE["comments"]["percent_none"]
TARGET = re.search(r"^Plan L1\s+(\d+)", DEMO, re.M)[1]
GOT = re.search(r"^Goal\s+(\d+) installs: met", DEMO, re.M)[1]
assert sum(COUNTS) == POSTS
THEMES = {
    "light": dict(bg="#F4F7F5", ink="#14201B", soft="#5C6B64", line="#D3DDD8", hit="#0B6E4F", bar="#A9BDB3"),
    "dark": dict(bg="#0F1512", ink="#EDF4F0", soft="#98A8A0", line="#2C3833", hit="#4FD1A1", bar="#43574E"),
}
WORDS = {
    "en": dict(
        head=("Is it ready?", "Find out before", "you launch."), sub=("Agent skills for Show HN", "and Product Hunt."),
        chart=f"Points on {POSTS:,} Show HN posts", median=f"half got {MEDIAN} or fewer",
        result=f"{FEW}% got 10 or more", none=f"{NONE:.0f}% got no comments", source=f"Hacker News search API, posts from {BASE['period']}",
        steps=(("Decide", "Yes / no", "for each site", "with the rule behind it"),
               ("Prepare", "Facts", "gaps stay visible", "you write for Hacker News"),
               ("Launch", "You", "post it yourself", "the skills never post"),
               ("Review", f"{GOT}/{TARGET}", "installs, goal met", "one launch, no rule")),
        back="fix what is missing, then ask again", synthetic="Synthetic demo result"),
    "zh": dict(
        head=("产品准备好了吗？", "先弄清楚，", "再去首发。"), sub=("Agent Skills：帮你准备 Show HN", "和 Product Hunt 首发"),
        chart=f"{POSTS:,} 条 Show HN 的得分", median=f"一半不超过 {MEDIAN} 分",
        result=f"{FEW}% 达到 10 分", none=f"{NONE:.0f}% 没有评论", source=f"Hacker News 搜索接口，{BASE['period'].replace(' to ', ' 至 ')} 的帖子",
        steps=(("判断", "发 / 不发", "每个网站分开看", "给出对应的规则"), ("准备", "事实", "缺的地方留空", "HN 的正文由你写"),
               ("首发", "你", "自己发布", "skill 不会代发"), ("复盘", f"{GOT}/{TARGET}", "安装数对比目标", "一次不算规律")),
        back="补上缺的，再判断一次", synthetic="模拟结果"),
}


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    space = -size * 0.03 if size > 40 and s.isascii() else 0
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" text-anchor="{anchor}" '
            f'font-family="Helvetica Neue, Arial, PingFang SC, Noto Sans CJK SC, sans-serif" letter-spacing="{space:.2f}" {extra}>{s}</text>')


def hero(c, w):
    left, right = 640, 1216
    out = [text(64, 104, "launch-skills", 26, c["soft"], 700)]
    for i, line in enumerate(w["head"]):
        out.append(text(64, 236 + i * 74, line, 62, c["hit"] if i == 2 else c["ink"], 700))
    out += [text(64, 460 + i * 34, line, 25, c["soft"]) for i, line in enumerate(w["sub"])]
    out += [text(left, 104, w["chart"], 26, c["ink"], 700), text(right, 104, w["median"], 20, c["soft"], anchor="end")]
    top, bottom, step = 160, 446, (right - left) / len(BINS)
    for i, ((label, lo, _), n) in enumerate(zip(BINS, COUNTS)):
        x, h = left + i * step, n / max(COUNTS) * (bottom - top)
        color = c["hit"] if lo >= 10 else c["bar"]
        out += [f'<rect x="{x + 5:.1f}" y="{bottom - h:.1f}" width="{step - 10:.1f}" height="{h:.1f}" fill="{color}"/>',
                text(f"{x + step / 2:.1f}", f"{bottom - h - 10:.1f}", f"{n:,}", 18, c["hit"] if lo >= 10 else c["soft"], 700, "middle"),
                text(f"{x + step / 2:.1f}", bottom + 28, label, 18, c["soft"], anchor="middle")]
    out += [f'<line x1="{left}" x2="{right}" y1="{bottom}" y2="{bottom}" stroke="{c["line"]}" stroke-width="2"/>',
            text(left, 540, w["result"], 24, c["hit"], 700), text(right, 540, w["none"], 24, c["ink"], 700, "end"),
            text(right, 604, w["source"], 16, c["soft"], anchor="end")]
    return 1280, 640, "".join(out)


def loop(c, w):
    out = []
    for i, (name, big, note, when) in enumerate(w["steps"]):
        x = 64 + i * 310
        out += [f'<circle cx="{x + 8}" cy="64" r="8" fill="{c["hit"]}"/>', text(x, 114, name, 26, c["ink"], 700),
                text(x, 196, big, 62, c["hit"] if i == 3 else c["ink"], 700),
                text(x, 238, note, 22, c["ink"]), text(x, 270, when, 20, c["soft"])]
        if i < 3:
            out.append(f'<path d="M{x + 28} 64 H{x + 296}" stroke="{c["line"]}" stroke-width="3"/>'
                       f'<path d="M{x + 286} 56 l10 8 l-10 8" fill="none" stroke="{c["soft"]}" stroke-width="3"/>')
    out.append(f'<path d="M1190 300 V322 Q1190 340 1172 340 H90 Q72 340 72 322 V304" fill="none" stroke="{c["line"]}" stroke-width="3"/>'
               f'<path d="M64 312 l8 -10 l8 10" fill="none" stroke="{c["soft"]}" stroke-width="3"/>'
               f'<rect x="441" y="322" width="380" height="36" fill="{c["bg"]}"/>')
    out += [text(631, 347, w["back"], 20, c["soft"], anchor="middle"), text(1216, 384, w["synthetic"], 16, c["soft"], anchor="end")]
    return 1280, 408, "".join(out)


def render(chrome, name, drawing, c, scale=2):
    w, h, body = drawing
    page = (f'<!DOCTYPE html><meta charset="utf-8"><style>*{{margin:0}}svg{{display:block}}</style>'
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}"><rect width="{w}" height="{h}" fill="{c["bg"]}"/>{body}</svg>')
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "page.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run([chrome, "--headless", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp}/profile",
                        f"--force-device-scale-factor={scale}", f"--window-size={w},{h}",
                        f"--screenshot={ROOT / 'assets' / name}", src.as_uri()],
                       check=True, capture_output=True, timeout=60)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--chrome", default="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
    chrome = ap.parse_args().chrome
    (ROOT / "assets").mkdir(exist_ok=True)
    jobs = [("social-preview.png", hero(THEMES["dark"], WORDS["en"]), THEMES["dark"], 1)]
    for theme, colors in THEMES.items():
        for lang, words in WORDS.items():
            suffix = f"{theme}.png" if lang == "en" else f"zh-{theme}.png"
            jobs += [(f"hero-{suffix}", hero(colors, words), colors, 2), (f"loop-{suffix}", loop(colors, words), colors, 2)]
    with cf.ThreadPoolExecutor(3) as pool:
        list(pool.map(lambda j: render(chrome, *j), jobs))
