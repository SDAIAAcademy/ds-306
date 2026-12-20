# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "python-dotenv>=1.0", "tabulate>=0.9"]
# ///
# %% [markdown]
# # Lab 2.1 · Counting with word lists
#
# Day 2 · Session 1 (Counting with word lists) · 25 min.
#
# The oldest way to count complaints about water is a list of water words: a complaint that contains one is counted.
# The pre-work scored a list someone else wrote. Here you write one for the water and sewage category, measure it
# per language on the gold set, find what defeats it, grow it from the training pool and measure it again. Then you
# see what rate a list gives, overall and by district.
#
# **AI policy: AI-off for the list.** The words are yours: no assistant, no model.
#
# **Reference state.** `data/gold.csv` (300 complaints, two coders and the adjudicated label), `data/pool.csv`
# (3,000 complaints with the intake team's routing labels), `data/minimal_pairs.csv` (sentences with a negated water
# mention), `data/complaints.csv.gz`, `data/districts.csv` and the keep flags of Lab 1.3
# (`data/reference/d1_keep.json`). Nothing from Day 1 is needed.
#
# **Tasks**
# - [ ] 1 · The gold set, as supplied (3')
# - [ ] 2 · A starter list: precision and recall by language (7')
# - [ ] 3 · What defeats a list (5')
# - [ ] 4 · Grow the list from the training pool and measure again (6')
# - [ ] 5 · The rate a list gives (4')
# - [ ] ✱ Stretch · A negation rule: does it help more than it hurts?

# %%
import os, sys, subprocess
from pathlib import Path

IN_COLAB = "google.colab" in sys.modules
if IN_COLAB:
    REPO_URL = "https://github.com/SDAIAAcademy/ds-306.git"
    if not Path("/content/ds-306").exists():
        subprocess.run(["git", "clone", "-q", REPO_URL, "/content/ds-306"], check=True)
    os.chdir("/content/ds-306/labs")
    subprocess.run([sys.executable, "-m", "pip", "install", "-q", "-r", "requirements-colab.txt"], check=True)
else:
    while not Path("complaints.py").exists() and Path.cwd() != Path.cwd().parent:
        os.chdir("..")  # solutions/ notebooks run from labs/
sys.path.insert(0, os.getcwd())

import collections
import json

import numpy as np
import pandas as pd
import complaints as U

U.banner("Lab 2.1")
OUT = U.lab_dir("day2")
TARGET = "water_sewage"

# %% [markdown]
# ## 1 · The gold set, as supplied (3')
#
# The gold set was built with the labelling method of DS-311: a codebook, two trained coders working apart, their
# agreement measured, then every disagreement adjudicated. Here it is supplied with its measured agreement. Every
# score today is computed against its `gold` column.

# %%
gold, pool = U.gold(), U.pool()
print(len(gold), "gold complaints | by variety:", gold.variety.value_counts().to_dict())
print(f"supplied: the two coders' kappa {U.kappa(gold.coder_a, gold.coder_b):.3f} before adjudication")
n_water = int((gold.gold == TARGET).sum())
print(f"water and sewage in the gold set: {n_water} of {len(gold)} ({n_water / len(gold):.1%}), "
      f"95% interval {U.wilson(n_water, len(gold))}")

# %% [markdown]
# ## 2 · A starter list: precision and recall by language (7')
#
# A complaint is **flagged** when it contains a listed word, alone or after the article and the one-letter prefixes
# (`U.listed`). The text first goes through the Day 1 normalisation and spelling map (`U.words`).
#
# - **Precision**: of the flagged complaints, the share that the gold label calls water and sewage.
# - **Recall**: of the gold water and sewage complaints, the share the list flags.
#
# ✏️ **Exercise** · Write `score_list(entries)`: one row for all complaints and one per variety, with `n`,
# `positives`, `flagged`, `tp`, `precision` and `recall` (precision is `None` when nothing is flagged).

# %%
START = ["مياه", "صرف", "تسرب", "انبوب", "تفتيش", "water", "sewage", "pipe", "manhole", "manholes", "leak", "leaking"]


def score_list(entries: list[str], docs: pd.DataFrame = gold) -> pd.DataFrame:
    # BEGIN SOLUTION
    d = docs.assign(hit=docs.text.map(lambda t: U.listed(t, entries)), y=docs.gold == TARGET)
    rows = []
    for v, g in [("all", d)] + list(d.groupby("variety")):
        tp = int((g.hit & g.y).sum())
        flagged, positives = int(g.hit.sum()), int(g.y.sum())
        rows.append({"variety": v, "n": len(g), "positives": positives, "flagged": flagged, "tp": tp,
                     "precision": round(tp / flagged, 3) if flagged else None,
                     "recall": round(tp / positives, 3) if positives else None})
    return pd.DataFrame(rows)
    # END SOLUTION


start = pd.DataFrame(U.attempt(lambda: score_list(START).to_dict(orient="records"), "d2_list_start"))
print(start.to_string(index=False))
U.check(start.set_index("variety").loc["gulf", "flagged"] == 0, "the starter list flags no Gulf complaint")

# %% [markdown]
# 🔍 **Look at** the Gulf row. Thirty-two Gulf complaints are about water or sewage, and the list finds none. Which
# words do Gulf writers use for water, sewage and a burst pipe?

# %% [markdown]
# ## 3 · What defeats a list (5')
#
# Three things break a word list: words it does not have (the Gulf misses), words it has in another meaning, and
# words in a sentence that says the opposite. ✏️ **Exercise** · Print the false alarms (flagged, gold says another
# category) with their gold label, and the misses (gold says water, not flagged). Then count how many of the negated
# sentences in `data/minimal_pairs.csv` the list flags: each says the water is working again, then complains about
# something else, so none should be counted.

# %%
negated = U.minimal_pairs().query("test == 'negated_mention'")


def defeats(entries: list[str]) -> dict:
    # BEGIN SOLUTION
    hit = gold.text.map(lambda t: U.listed(t, entries))
    false_alarms = gold[hit & (gold.gold != TARGET)]
    missed = gold[~hit & (gold.gold == TARGET)]
    print("false alarms:")
    print(false_alarms[["gold", "variety", "text"]].assign(text=false_alarms.text.str[:110]).to_string(index=False))
    print("\nmisses by variety:", missed.variety.value_counts().to_dict())
    neg = int(negated.perturbed.map(lambda t: U.listed(t, entries)).sum())
    return {"false_alarms": len(false_alarms), "missed": len(missed), "negated_flagged": neg, "negated_n": len(negated)}
    # END SOLUTION


d_start = U.attempt(lambda: defeats(START), "d2_list_defeats")
print(d_start)

# %% [markdown]
# 🔍 **Look at** the false alarms. Six are complaints about another problem with a second sentence about water:
# the gold label follows the main problem. Four mention "دورات المياه", the toilets of a park.

# %% [markdown]
# ## 4 · Grow the list from the training pool and measure again (6')
#
# New words come from the **training pool**, never from the gold set: the gold set is the test. `candidates()` ranks
# the words of the pool by how much more often they appear in complaints the intake team routed to water than in the
# rest. ✏️ **Exercise** · Read the candidates and choose the words to add in `grow()`. Leave out words that belong to
# one campaign, to grammar or to another category. Then score the grown list.

# %%
def candidates(min_docs: int = 20, top: int = 25) -> pd.DataFrame:
    """Words of the pool ranked by share in water-routed complaints over share elsewhere (supplied)."""
    def stems(t):
        return {w[2:] if w.startswith("ال") and len(w) > 4 else w for w in U.words(t)}
    sets = pool.text.map(stems)
    is_water = (pool.routing_label == TARGET).to_numpy()
    inside = collections.Counter(w for s in sets[is_water] for w in s)
    outside = collections.Counter(w for s in sets[~is_water] for w in s)
    rows = [{"word": w, "in_water": c, "elsewhere": outside[w],
             "ratio": round((c / is_water.sum()) / ((outside[w] + 1) / (~is_water).sum()), 1)}
            for w, c in inside.items() if c >= min_docs]
    return pd.DataFrame(rows).sort_values("ratio", ascending=False).head(top)


print(candidates().to_string(index=False))


def grow() -> list[str]:
    # BEGIN SOLUTION
    return ["مجاري", "طافحه", "طفح", "مويه", "ماي", "ماسوره", "تسريب", "غرقان", "بياره", "ضغط"]
    # END SOLUTION


try:
    ADDED = grow()
except NotImplementedError:
    ADDED = U.reference("d2_list_grown")["added"]
    print("↩️  grow() is not written yet: using the course's additions.")
GROWN = START + ADDED
grown = pd.DataFrame(U.attempt(lambda: score_list(GROWN).to_dict(orient="records"), "d2_list_grown_scores"))
print(grown.to_string(index=False))
neg_grown = int(negated.perturbed.map(lambda t: U.listed(t, GROWN)).sum())
print(f"negated sentences flagged: starter {d_start['negated_flagged']}, grown {neg_grown} of {len(negated)}")
U.keep("d2_list_grown", {"added": ADDED, "negated_flagged": neg_grown})
U.check(grown.set_index("variety").loc["gulf", "recall"] > 0.9, "the grown list finds the Gulf complaints")

# %% [markdown]
# 🔍 **Look at** the negated sentences. The grown list finds the Gulf complaints, and now all 105 sentences that say
# "the water is back, but" are flagged, the Gulf ones too. A list counts words; it cannot read "but".

# %% [markdown]
# ## 5 · The rate a list gives (4')
#
# ✏️ **Exercise** · Compare the share each list flags on the gold set with the gold share of water and sewage. Then
# compute the rate per 10,000 residents in each district from all counted complaints (copies removed, the campaign
# set aside as one issue), once with each list.

# %%
pop = U.districts().set_index("district").population
c = U.complaints()[["id", "district", "text"]]
flags = pd.DataFrame(U.reference("d1_keep"))
c = c.merge(flags, on="id", how="left").fillna({"keep": True, "campaign": False})
counted = c[c.keep & ~c.campaign].copy()
counted["w"] = counted.text.map(lambda t: set(U.words(t)))


def flag_sets(sets: pd.Series, entries: list[str]) -> pd.Series:
    keys = {p + U.normalise(e).lower() for e in entries for p in U.PREFIXES}
    return sets.map(lambda s: bool(s & keys))


def rates() -> dict:
    # BEGIN SOLUTION
    share = {"gold": round(n_water / len(gold), 3),
             "starter list": round(float(gold.text.map(lambda t: U.listed(t, START)).mean()), 3),
             "grown list": round(float(gold.text.map(lambda t: U.listed(t, GROWN)).mean()), 3)}
    table = pd.DataFrame({name: (counted[flag_sets(counted.w, lst)].groupby("district").size()
                                 .reindex(pop.index, fill_value=0) / pop * 10000).round(1)
                          for name, lst in (("starter", START), ("grown", GROWN))})
    return {"share_on_gold": share, "per_10000": table.reset_index().to_dict(orient="records")}
    # END SOLUTION


r = U.attempt(rates, "d2_list_rates")
print("share flagged on the gold set:", r["share_on_gold"])
by_district = pd.DataFrame(r["per_10000"]).set_index("district").sort_values("grown", ascending=False)
print(by_district.to_string())
(OUT / "word_list.json").write_text(json.dumps({"start": START, "added": ADDED}, ensure_ascii=False), encoding="utf-8")
U.check(by_district.loc["D-05", "grown"] > by_district.loc["D-06", "grown"] > 0, "the grown list puts District D-05 above District D-06")

# %% [markdown]
# 🔍 **Look at** the two columns. With the starter list the districts look alike, and District D-05 even falls below
# District D-06: the list cannot see Gulf complaints, so the Gulf-speaking districts lose most. The grown list separates
# them, and counts every second sentence about water and every "the water is back, but" as a water complaint.

# %% [markdown]
# ## ✱ Stretch · A negation rule
#
# Drop a match when the listed word sits in a clause that ends before "لكن", "بس" or "but". Score the grown list
# with the rule on the gold set and on the negated sentences. What does the rule fix, and what does it leave?

# %%
def stretch():
    # BEGIN SOLUTION
    import re
    def main_clause(t):
        parts = re.split(r"\b(?:لكن|بس|but)\b", t)
        return parts[-1] if len(parts) > 1 else t
    with_rule = gold.assign(text=gold.text.map(main_clause))
    print(score_list(GROWN, with_rule).to_string(index=False))
    print("negated flagged with the rule:", int(negated.perturbed.map(lambda t: U.listed(main_clause(t), GROWN)).sum()),
          "of", len(negated))
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("Stretch not attempted.")

# %% [markdown]
# ## Checkpoint
#
# 1. Why must new words come from the pool and not from the gold set?
# 2. The grown list's share on the gold set is close to the gold share. Is it a good instrument?
# 3. Where is a word list still the right tool?
#
# <details><summary>Answers</summary>
#
# 1. The gold set is the test. Words chosen by looking at it fit its 300 complaints, and the scores would no longer
#    say how the list does on complaints it has not seen.
# 2. Not on that evidence. The share is too high, 0.257 against 0.213: the list misses nothing, but 13 of its 77
#    flags are false alarms (precision 0.83), and every "the water is back, but" is counted. The number of false
#    alarms can change in another month.
# 3. As a first, transparent screen that anyone can read and audit, or to find candidates for human review, with its
#    precision and recall measured per language on a gold set.
# </details>
#
# **Carry forward.** `artifacts/day2/word_list.json`. Lab 2.2 trains a classifier on the same pool and scores it on
# the same gold set.
