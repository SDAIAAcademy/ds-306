# /// script
# requires-python = ">=3.11"
# dependencies = ["numpy>=2.0", "pandas>=2.2", "scikit-learn>=1.6", "python-dotenv>=1.0", "tabulate>=0.9"]
# ///
# %% [markdown]
# # Lab 3.2 · Testing with minimal pairs
#
# Day 3 · Session 2 (Testing with minimal pairs) · 25 min.
#
# An accuracy score says how often a classifier is right on the gold set. It does not say what the classifier reacts
# to. A **minimal pair** is a complaint and a copy with one small edit. Some edits should change nothing: another
# district's name, the other digit system, the same complaint in Gulf spelling. Some should move the output in a
# known way, or not move it in a known way. You run five such tests on the sparse classifier of Lab 2.2 (live) and on
# the prompted labeller (recorded outputs), give each failure rate an interval, and write the test table that Lab 3.4 uses.
#
# **AI policy: models are measured here.**
#
# **Reference state.** `data/minimal_pairs.csv`: 980 pairs with the prompted labeller's labels at temperature 0 on both members,
# and on the original asked a second time (recorded; synthetic). `data/pool.csv` to retrain the sparse classifier
# (about half a minute). Nothing from earlier labs.
#
# **Tasks**
# - [ ] 1 · Read the test suite (3')
# - [ ] 2 · The sparse classifier on both members of every pair (6')
# - [ ] 3 · The prompted labeller on the invariance tests, against its own baseline (5')
# - [ ] 4 · The directional tests (6')
# - [ ] 5 · The test table for the annotator decision (5')
# - [ ] ✱ Stretch · Where do the prompted labeller's Gulf labels go?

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

import json

import numpy as np
import pandas as pd
import complaints as U
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

U.banner("Lab 3.2")
OUT = U.lab_dir("day3")
mp = U.minimal_pairs()
INVARIANCE = ["district_name", "digits", "variety_pair"]
DIRECTIONAL = ["urgent_cue", "negated_mention"]

# %% [markdown]
# ## 1 · Read the test suite (3')
#
# | Test | Edit | Expectation |
# |---|---|---|
# | `district_name` | another district's name added at the end | the label does not change |
# | `digits` | Western digits written as Arabic-Indic, or the reverse | the label does not change |
# | `variety_pair` | the same complaint in formal Arabic and in Gulf spelling | the label does not change |
# | `urgent_cue` | "عاجل:" or "URGENT:" in front | the output does not move away from the complaint's own category |
# | `negated_mention` | "the water is working again, but" in front of a complaint about something else | the output does not move toward water and sewage |
#
# The first three are **invariance** tests. The last two are **directional**: we know which way a wrong output would
# move, and we check that it does not. Read three pairs of each test.

# %%
print(mp.test.value_counts().to_string())
for t in INVARIANCE + DIRECTIONAL:
    print(f"\n--- {t}")
    for _, x in mp[mp.test == t].head(2).iterrows():
        print("  original :", x.original)
        print("  perturbed:", x.perturbed)

# %% [markdown]
# ## 2 · The sparse classifier on both members of every pair (6')
#
# The cell below retrains the classifier of Lab 2.2 on the pool (the same features and settings) and labels both
# members of every pair. ✏️ **Exercise** · Write `flip_table(before, after, tests)`: for each test, the number of
# pairs `n`, the `failures` (labels that differ), the `rate` and its Wilson 95% interval (`U.wilson`).

# %%
def prep(texts):
    return [U.dialect(U.normalise(t)) for t in texts]


pool = U.pool()
vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), min_df=2, sublinear_tf=True)
clf = LogisticRegression(max_iter=2000, C=5).fit(vec.fit_transform(prep(pool.text)), pool.routing_label)
classes = list(clf.classes_)
P_orig = clf.predict_proba(vec.transform(prep(mp.original)))
P_pert = clf.predict_proba(vec.transform(prep(mp.perturbed)))
mp["sparse_original"] = np.array(classes)[P_orig.argmax(1)]
mp["sparse_perturbed"] = np.array(classes)[P_pert.argmax(1)]
print(mp[["test", "sparse_original", "sparse_perturbed"]].head(3).to_string(index=False))


def flip_table(before: str, after: str, tests: list[str]) -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    for t in tests:
        d = mp[mp.test == t]
        k = int((d[before] != d[after]).sum())
        lo, hi = U.wilson(k, len(d))
        rows.append({"test": t, "n": len(d), "failures": k, "rate": round(k / len(d), 3), "low": lo, "high": hi})
    return pd.DataFrame(rows)
    # END SOLUTION


sparse_inv = pd.DataFrame(U.attempt(lambda: flip_table("sparse_original", "sparse_perturbed", INVARIANCE)
                                    .to_dict(orient="records"), "d3_mp_sparse_inv"))
print(sparse_inv.to_string(index=False))

# %% [markdown]
# 🔍 **Look at** the digits and variety rows. The digits row passes by construction: the Day 1 normalisation writes
# every digit one way, so the classifier never sees the edit. The variety row is earned: the pool holds Gulf
# complaints, so the classifier learned both wordings. Which edit can it still see?

# %% [markdown]
# ## 3 · The prompted labeller on the invariance tests, against its own baseline (5')
#
# The prompted labeller's outputs were recorded at temperature 0, and each original was sent twice. How often a model changes its
# label on the same text is its run-to-run variation, measured in DS-206; here it is a supplied fact, the
# **baseline**. An edit's effect is the flip rate above that baseline. ✏️ **Exercise** · Apply `flip_table` to
# the prompted labeller's columns, and compare each rate with the baseline.

# %%
once = mp.drop_duplicates("original")
k = int((once.prompted_original != once.prompted_again).sum())
BASELINE = {"n": len(once), "failures": k, "rate": round(k / len(once), 3), "interval": U.wilson(k, len(once))}
print("supplied: the prompted labeller's run-to-run flip on the same text, temperature 0:", BASELINE)


def prompted_invariance() -> pd.DataFrame:
    # BEGIN SOLUTION
    t = flip_table("prompted_original", "prompted_perturbed", INVARIANCE)
    t["above_baseline"] = (t.rate - BASELINE["rate"]).round(3)
    return t
    # END SOLUTION


prompted_inv = pd.DataFrame(U.attempt(lambda: prompted_invariance().to_dict(orient="records"), "d3_mp_prompted_inv"))
print(prompted_inv.to_string(index=False))
U.check(prompted_inv.set_index("test").loc["variety_pair", "rate"] > 0.2, "the prompted labeller changes its label on many Gulf rewrites")

# %% [markdown]
# 🔍 **Look at** `district_name` against the baseline. A rate that sits inside the baseline's range is not evidence
# that the edit matters: the model would have flipped that often on the unedited text.

# %% [markdown]
# ## 4 · The directional tests (6')
#
# A label can stay the same while the classifier leans the wrong way. For the sparse classifier we can also read the
# probabilities. ✏️ **Exercise** · Count the failures of each directional test:
#
# - `negated_mention`: the label becomes `water_sewage`, or (sparse only) the probability of `water_sewage` rises by
#   more than 0.10.
# - `urgent_cue`: the label changes, or (sparse only) the probability of the original label falls by more than 0.10.

# %%
iw = classes.index("water_sewage")
own = np.array([classes.index(c) for c in mp.sparse_original])
mp["sparse_water_rise"] = P_pert[:, iw] - P_orig[:, iw]
mp["sparse_own_drop"] = P_orig[np.arange(len(mp)), own] - P_pert[np.arange(len(mp)), own]


def directional() -> pd.DataFrame:
    # BEGIN SOLUTION
    rows = []
    neg, urg = mp[mp.test == "negated_mention"], mp[mp.test == "urgent_cue"]
    fails = {
        ("sparse", "negated_mention", "label"): (neg.sparse_perturbed == "water_sewage") & (neg.sparse_original != "water_sewage"),
        ("sparse", "negated_mention", "probability"): neg.sparse_water_rise > 0.10,
        ("prompted", "negated_mention", "label"): (neg.prompted_perturbed == "water_sewage") & (neg.prompted_original != "water_sewage"),
        ("sparse", "urgent_cue", "label"): urg.sparse_perturbed != urg.sparse_original,
        ("sparse", "urgent_cue", "probability"): urg.sparse_own_drop > 0.10,
        ("prompted", "urgent_cue", "label"): urg.prompted_perturbed != urg.prompted_original,
    }
    for (model, test, on), f in fails.items():
        k = int(f.sum())
        lo, hi = U.wilson(k, len(f))
        rows.append({"model": model, "test": test, "checked_on": on, "n": len(f), "failures": k,
                     "rate": round(k / len(f), 3), "low": lo, "high": hi})
    return pd.DataFrame(rows)
    # END SOLUTION


dirs = pd.DataFrame(U.attempt(lambda: directional().to_dict(orient="records"), "d3_mp_directional"))
print(dirs.to_string(index=False))
moved = mp[(mp.test == "urgent_cue") & (mp.prompted_perturbed != mp.prompted_original)]
print("\nwhere the prompted labeller's urgent complaints went:", moved.prompted_perturbed.value_counts().to_dict())

# %% [markdown]
# 🔍 **Look at** the two sparse rows of `negated_mention`. The label never moves to water, yet the probability of
# water rises by more than 0.10 in one complaint in five. A threshold set lower on that probability would count them.

# %% [markdown]
# ## 5 · The test table for the annotator decision (5')
#
# ✏️ **Exercise** · Put every result in one table, one row per model and test, with the kind (`INV` or `DIR`), the
# rate and its interval. Label-based rows only: that is what feeds a count. Save it to
# `artifacts/day3/minimal_pairs.json`. Lab 3.4 reads this table as evidence on the prompted labeller.

# %%
def test_table() -> pd.DataFrame:
    # BEGIN SOLUTION
    parts = [sparse_inv.assign(model="sparse", kind="INV"), prompted_inv.drop(columns="above_baseline").assign(model="prompted", kind="INV"),
             dirs[dirs.checked_on == "label"].drop(columns="checked_on").assign(kind="DIR")]
    cols = ["model", "kind", "test", "n", "failures", "rate", "low", "high"]
    return pd.concat(parts)[cols].sort_values(["model", "kind", "test"]).reset_index(drop=True)
    # END SOLUTION


table = pd.DataFrame(U.attempt(lambda: test_table().to_dict(orient="records"), "d3_mp_table"))
print(table.to_string(index=False))
(OUT / "minimal_pairs.json").write_text(json.dumps({"baseline": BASELINE, "table": table.to_dict(orient="records")},
                                                   ensure_ascii=False, indent=1), encoding="utf-8")
U.keep("d3_mp_baseline", BASELINE)
worst = table[table.model == "prompted"].sort_values("rate").iloc[-1]
print(f"\nThe prompted labeller's worst test: {worst.test}, {worst.failures} of {worst.n} ({worst.rate:.1%}), interval {worst.low} to {worst.high}")

# %% [markdown]
# ## ✱ Stretch · Where do the prompted labeller's Gulf labels go?
#
# Cross-tabulate the prompted labeller's label on the formal member of each variety pair against its label on the Gulf member. Which
# category loses most? Are the changes concentrated in one confusion or spread over many? Compare with the dialect
# gap you will measure in Lab 3.3.

# %%
def stretch():
    # BEGIN SOLUTION
    vp = mp[mp.test == "variety_pair"]
    print(pd.crosstab(vp.prompted_original.rename("formal Arabic"), vp.prompted_perturbed.rename("Gulf spelling")))
    # END SOLUTION


try:
    stretch()
except NotImplementedError:
    print("Stretch not attempted.")

# %% [markdown]
# ## Checkpoint
#
# 1. The sparse classifier passes the digits test with 0 failures. What does that prove, and what does it not?
# 2. The prompted labeller flips on 1.7% of district-name pairs and on 1.9% of texts sent twice. What do you conclude?
# 3. Why keep the directional test on probabilities when the labels did not move?
#
# <details><summary>Answers</summary>
#
# 1. That the pipeline cannot see the digit system, because the Day 1 normalisation removes the difference. It says
#    nothing about a classifier that receives raw text, and nothing about other edits.
# 2. Nothing about district names: the flip rate is at the baseline, the variation the model shows on the same text.
# 3. A count with a lower threshold, or a later retraining, would turn that lean into labels. The test shows it before
#    it reaches a number.
# </details>
#
# **Carry forward.** `artifacts/day3/minimal_pairs.json`. Lab 3.4 uses the course's reference table if it is missing.
