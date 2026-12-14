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
- Day 4 Session 3: DS-203 Exploratory Analysis and Visualisation is added as a prerequisite; k-means and choosing k
  are recalled from it on one slide, and the k sweep in Lab 4.3 is supplied, so the session's time goes to
  comparing clusters with the categories.
- Outcomes LO2 (word lists) and LO5 (agreement, minimal-pair tests, dialect gaps) reworded.
- Day 4 gains worked examples: the grounding rule, the deadline's precision, the date swap, the silhouette, the
  rectifier and the four counts of one district.
- Practice bank: 20 exam-style items added; 2 items on removed sessions removed.
- Sources: Grimmer and Stewart (2013) and Ribeiro, Wu, Guestrin and Singh (2020).
