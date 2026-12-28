#!/usr/bin/env python3
"""The core's test_unit.py with this app, or a part of its stories: for GitHub, where several PCs share them.

  python carplay-core/build.py --app . && python carplay-core/build.py --app . --fake30 && python tests/unit.py [2/6]"""
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEST = os.path.join(ROOT, "carplay-core", "tests", "test_unit.py")
at, of = map(int, (sys.argv[1] if len(sys.argv) > 1 else "1/1").split("/"))
if not 1 <= at <= of: sys.exit("a part is like 2/6")
names = {}
exec(re.search(r"^STORIES = .*?(?=^if )", open(TEST, encoding="utf-8").read(), re.S | re.M).group(0), names)      # the list alone, without running the rest
stories = names["STORIES"][at - 1::of]


def run(story):
    return subprocess.run([sys.executable, TEST, story], env=dict(os.environ, APP_PKG=os.path.join(ROOT, "build", "pkg")), text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)


with ThreadPoolExecutor(os.cpu_count() or 1) as pool: done = list(pool.map(run, stories))
print("".join(d.stdout for d in done), end="")
bad = [s for s, d in zip(stories, done) if d.returncode]
print("%d stories, %s" % (len(stories), "FAILED: " + ", ".join(bad) if bad else "all as they should be"))
sys.exit(bool(bad) or not stories)
