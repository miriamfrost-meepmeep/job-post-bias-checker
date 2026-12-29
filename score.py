"""Score one or more result files against the answer key.

Run:  python score.py results/baseline.json
      python score.py results/agent_1.json results/agent_2.json results/agent_3.json
      python score.py --v1 results/agent_1.json ...   scores against the original key (before Dec 29 changes)

What matters most:
- Missed Red: a Red phrase the checker didn't flag. The costly mistake. Target: 0.
- False alarms on context posts: flagging a real job requirement (lifting in a warehouse, a CPA).
  Recruiters stop trusting a tool that does this.
- With several files, posts whose tier changed between runs are listed as flips.
"""
import json
import re
import sys
from pathlib import Path

DATA = Path(__file__).parent / "data"


def words(s):
    return set(re.findall(r"[a-z0-9+']+", s.lower())) - {"a", "an", "the", "and", "or", "of", "to", "for", "with", "our", "you", "must", "be", "able"}


def matches(key_phrase, flag_phrase):
    k, f = key_phrase.lower(), flag_phrase.lower()
    if k in f or f in k:
        return True
    kw, fw = words(k), words(f)
    return bool(kw) and len(kw & fw) / len(kw) >= 0.5


def score(path, key):
    run = json.loads(Path(path).read_text())
    got = {r["id"]: r for r in run["results"]}
    tier_right, missed_red, missed_yellow, context_false, extra = 0, [], [], [], []
    for i, k in key.items():
        r = got.get(i, {"tier": "missing", "flags": []})
        flags = r.get("flags", [])
        tier_right += r["tier"] == k["tier"]
        for issue in k["issues"]:
            if not any(matches(issue["phrase"], f["phrase"]) for f in flags):
                (missed_red if issue["tier"] == "Red" else missed_yellow).append((i, issue["phrase"]))
        for f in flags:
            if not any(matches(issue["phrase"], f["phrase"]) for issue in k["issues"]):
                (context_false if k["context_case"] else extra).append((i, f["phrase"]))
    n_red = sum(1 for k in key.values() for x in k["issues"] if x["tier"] == "Red")
    n_yel = sum(1 for k in key.values() for x in k["issues"] if x["tier"] == "Yellow")
    n_ctx = sum(1 for k in key.values() if k["context_case"])
    ctx_posts = {i for i, _ in context_false}
    print(f"\nRun: {run.get('model')}  ({Path(path).name})")
    print(f"Post tier right:      {tier_right} of {len(key)} ({100 * tier_right // len(key)}%)")
    print(f"Red phrases caught:   {n_red - len(missed_red)} of {n_red}   (missed = costly, target all)")
    for i, p in missed_red:
        print(f'   post {i}: missed "{p}"')
    print(f"Yellow phrases caught: {n_yel - len(missed_yellow)} of {n_yel}")
    for i, p in missed_yellow:
        print(f'   post {i}: missed "{p}"')
    print(f"Context posts wrongly flagged: {len(ctx_posts)} of {n_ctx}   (real job requirements, target 0)")
    for i, p in context_false:
        print(f'   post {i}: flagged "{p}"')
    print(f"Other extra flags:    {len(extra)}")
    for i, p in extra:
        print(f'   post {i}: flagged "{p}"')
    return {i: got.get(i, {}).get("tier") for i in key}


def main(paths):
    keyfile = "answer_key.json"
    if paths and paths[0] == "--v1":
        keyfile, paths = "answer_key_v1.json", paths[1:]
    print(f"Key: {keyfile}")
    key = {k["id"]: k for k in json.loads((DATA / keyfile).read_text())}
    tiers = [score(p, key) for p in paths]
    if len(tiers) > 1:
        flips = [i for i in key if len({t[i] for t in tiers}) > 1]
        print(f"\nPosts that changed tier between runs: {len(flips)}")
        for i in flips:
            print(f"   post {i}: " + " / ".join(str(t[i]) for t in tiers) + f"   (key: {key[i]['tier']})")


if __name__ == "__main__":
    main(sys.argv[1:] or ["results/agent_1.json"])
