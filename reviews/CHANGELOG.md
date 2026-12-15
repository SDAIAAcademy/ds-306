# Changelog

## 2027.2.0 (14 December 2026)

Alignment with the Data Science track: each concept has one owning course, and this course recalls the others.

- Prerequisites: AE-201 Machine Learning Foundations and Model Evaluation replaces DS-204; DS-311 Data Quality,
  Labelling and Pipelines for Analysis and DS-206 Analysis with AI Assistants: Delegate, Verify, Reproduce are added.
- Day 2 is now "From word lists to learned classifiers". Session 1 "Gold sets and agreement" (owned by DS-311) is
  replaced by "Counting with word lists": a dictionary method scored by language on the gold set, what defeats it,
  growing it from the training pool, and the rate it gives. New Lab 2.1 (`D2_1_word_lists.ipynb`) replaces
  `D2_1_agreement.ipynb`. The gold set and its kappa are recalled on one slide.
- Day 3 Session 2 "Ask it twice" (owned by DS-206) is replaced by "Testing with minimal pairs": invariance and
  directional tests on the sparse classifier (live) and on recorded temperature-0 outputs, failure rates with Wilson
  intervals against the run-to-run baseline. New Lab 3.2 (`D3_2_minimal_pairs.ipynb`) replaces
  `D3_2_stability.ipynb`; the generator writes `data/minimal_pairs.csv` from new seeded streams, and every other data
  file is unchanged.
- Day 3 Session 4 and Lab 3.4: the criteria include the minimal-pair tests; the recorded runs' stability enters as a
  supplied fact.
- Recalls of DS-204 now point to AE-201 by topic.
- Case names: the case organisation, its prompted labeller and the two capstone organisations are described instead
  of named. The helper module is now `labs/complaints.py` and its settings start with `COMPLAINTS_` (for example
  `COMPLAINTS_QUICK`); the prompt files are `data/prompts/label_p1.md` and `label_p2.md`; the capstone corpora are in
  `data/capstone/libraries/` and `data/capstone/social_support/`, regenerated with new document ids. The English
  greeting in the complaints ("Dear Site team,") names no organisation. All other results are unchanged except three
  that depend on the characters of the greeting: 102,222 candidate pairs in Lab 1.3 (was 102,089), 8,564 features in
  Lab 2.2 (was 8,566) and the stand-in silhouettes of Lab 4.3 (on the slide, k = 3, 5 and 8 now read 0.101, 0.102 and
  0.103).
- Day 4 Session 3: DS-203 Exploratory Analysis and Visualisation is added as a prerequisite; k-means and choosing k
  are recalled from it on one slide, and the k sweep in Lab 4.3 is supplied, so the session's time goes to
  comparing clusters with the categories.
- Outcomes LO2 (word lists) and LO5 (agreement, minimal-pair tests, dialect gaps) reworded.
- Day 4 gains worked examples: the grounding rule, the deadline's precision, the date swap, the silhouette, the
  rectifier and the four counts of one district.
- Practice bank: 20 exam-style items added; 2 items on removed sessions removed.
- Sources: Grimmer and Stewart (2013) and Ribeiro, Wu, Guestrin and Singh (2020).
