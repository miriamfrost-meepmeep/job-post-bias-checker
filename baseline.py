"""Keyword baseline: the 'no AI' version, like a gender decoder word list.

It flags words wherever they appear. It can't tell a warehouse job from a desk job.

Run:  python baseline.py      (no API key needed)
Out:  results/baseline.json
"""
import json
import re
from pathlib import Path

DATA = Path(__file__).parent / "data"
OUT = Path(__file__).parent / "results"

RED = ["young", "recent grad", "recent college graduate", "college student", "graduates only", "guy",
       "woman", "women", "men ", "mom", "female", "male", "native english", "citizen", "passport",
       "lift", "stand for", "climb", "within the last"]
YELLOW = ["digital native", "energetic", "energy", "rockstar", "ninja", "dominate", "aggressive",
          "competitive", "salesman", "culture fit", "no gaps", "attractive", "no more than", "hear",
          "driver's license", "native", "21+", "25 or older", "retiree", "bilingual", "english"]


def check(post):
    text = post["text"].lower() + " "
    flags = []
    for tier, words in (("Red", RED), ("Yellow", YELLOW)):
        for w in words:
            if w in text and not any(w in f["phrase"] or f["phrase"] in w for f in flags):
                flags.append({"phrase": w.strip(), "tier": tier, "category": "", "why": "word list", "suggest": ""})
    tier = "Red" if any(f["tier"] == "Red" for f in flags) else ("Yellow" if flags else "Green")
    return {"id": post["id"], "tier": tier, "flags": flags, "unsure": ""}


def main():
    posts = json.loads((DATA / "posts.json").read_text())
    results = [check(p) for p in posts]
    OUT.mkdir(exist_ok=True)
    (OUT / "baseline.json").write_text(json.dumps({"model": "keyword baseline", "results": results}, indent=1))
    print(f"Saved {len(results)} results to results/baseline.json")


if __name__ == "__main__":
    main()
