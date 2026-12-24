# Changelog

## 2027.5.1 (2026-12-24)

No slide, lab, data, outcome or question changed.

- The audience line now opens with "Practitioners", the word the Academy uses for people who do, or are training to do, the hands-on work of a field. It said "Specialists". Who the course is for has not changed.

## 2027.5.0 (2026-12-22)

Slide ids, checkpoint keys and practice questions are unchanged.

- `dialect()` in `labs/complaints.py` cuts a letter repeated three times or more to one, and leaves digits alone. It also cut repeated digits, so 111 became 1.
- Lab 1.2: the vocabulary goes from 7,270 to 7,262 (it said 7,206). The count of the rule now covers letters only: 534 complaints, not 872. Changed on `dialect-spellings` (day 1), in the lab, its stored result and the answer key.
- Lab 2.2: the sparse model has 8,388 features (8,384). Its scores are the same. Changed on `tfidf` (day 2).
- Lab 3.2: "urgent" changes one label of 300 for the sparse classifier (none before). Changed on `directional-results` and in the title of `probability-lean` (day 3), in two stored results and in the answer key.
- All sixteen labs of the four days were run in full before and after, with an empty cache. Labs 2.3 and 4.3, which use the function too, give the same results, and so do all the others.

## 2027.4.0 (20 December 2026)

The course now promises only what it holds. Text only: no lab code, data, outcome, checkpoint key or practice question changed.

- Assessment: the supervised entry and exit checks are no longer promised, because the course holds no items for them. Their 20% is shared between the other two parts: the capstone counts for 75% and the live defence for 25%. Passing is 70% overall and at least 60% on the capstone rubric. Changed in the README and in two notes of the capstone deck. The time of the exit check goes to the defences and the review.
- Pre-work: the notebook stays. The README and the notebook pointed to an entry quiz on the practice page, which has no such quiz. They now name the five questions at the end of the notebook, a self-check without marks.

## 2027.3.1 (20 December 2026)

Corrections after a check of every figure and claim. Data, results, checkpoint keys and outcome tags are unchanged.

- Day 1, `dialect-spellings`: letters were stretched in 534 complaints, not 872; the 872 also counts repeated digits. Most
  of the drop from 7,270 to 7,206 distinct words comes from repeated digits, and slide, Lab 1.2 and answer key now say so.
- Day 1, notes of `blocking`: without blocking and the window the rule confirms 18,216 pairs. This replaces a claim about
  an old version of the lab that the data no longer show.
- Day 2: eight of the ten added words were in the top 25, and most of the ten, not all, are Gulf. Lab 2.1's second
  answer says the grown list over-counts; it has no misses that could balance its 13 false alarms.
- Day 3 and Day 4: the heading of `check-prompted` and the reason for one wrong option on `review-day3` are shorter, so
  that the answered checkpoint fits its slide. 36% of the inspection reports are in English, not 40%.
- Practice bank: May has 1,014 complaints by the course's own rule (copies and resubmissions removed), not 1,144; the
  question on the corrected rate's interval no longer gives the naive rate an interval; explanations corrected on the
  paired bootstrap, the cost per thousand, the missing deadline and the Personal Data Protection Law.
- Labs: the extraction prompt lists district codes only (4.1); one cluster holds the campaign's copies but is not made of
  them (4.3); the missing paid endpoint is dated (2.3); the data run to 15 October 2026 (README).

## 2027.3.0 (20 December 2026)

Revised to the pacing standard. Data, lab code, checkpoint keys and outcome tags are unchanged.

- Figures that were older than the data now match the labs: the threshold table, two variant shares, the alef layer, the
  lengths (web form), the candidate pairs, the two-by-two table and the app's Arabic share. The deadline's precision is
  explained by the 47 invented values alone.
- Every teaching slide shows its answer in steps, and the notes say what each press shows. Headings and kickers no
  longer give the answer before the question.
- Each technical term is defined once, where it is first used, and listed in `course.json` (`terms`).
- Day 1 opens with the course map and one slide on what the course assumes. Slides and labs no longer ask
  participants to remember another course; other courses are named only for more depth.
- Tables say "Formal Arabic" where they said "Modern Standard Arabic"; Day 1 gives both names.
- Day 3 defines the dialect gap as scoring lower on one variety than on another. Day 4 explains cosine distance and no
  longer calls the complaint nearest the campaign cluster's centre a campaign message.
- Labs 2.4 and 4.3: wording of one checkpoint question and of the k-means introduction. No code changed.
- The closing slide points to DS-309 instead of DS-311, which is a prerequisite of this course.

## 2027.2.1 (15 December 2026)

- Day 1, session 4: the notes of `miss-rate`, the first use of the Wilson interval, now say that DS-309 teaches it and why it suits a proportion (it stays inside 0 to 1 and keeps its coverage with small counts). The interval is used here as a tool; DS-309 is not a prerequisite.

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
- Review (15 December 2026): the twelve district names, some of them real districts, are now coded labels
  (District D-01 to D-12, Arabic «حي D-01» and so on) in the generator and every file; the English greeting is
  "Dear team,". The data were regenerated with the same seed. Figures that moved: Lab 1.2 vocabulary (14,166 raw,
  7,270 normalised, 7,206 after the dialect map; the digit layer removes 1,027), Lab 1.3 (102,421 candidate pairs,
  10,976 confirmed, 998 copies removed), Lab 2.2 (8,384 features), Lab 2.3 by variety (formal Arabic 0.877, Gulf 0.917),
  Lab 2.4 (paired interval 0.000 to +0.073; widths 0.090 unpaired and 0.073 paired), Lab 3.2 (142 digit pairs; the
  sparse classifier flips 3 of 300 on district names and 0 of 300 on the urgent cue; the prompted labeller 6 of 142
  on digits), Lab 4.3 silhouettes and adjusted Rand index 0.643. Lab 4.4's rates are unchanged. The recap slide of
  Day 1 now recalls FN-101 (encodings) and FN-104 (Arabic names as matching keys) and has the id
  `recap-encodings-keys`; kappa is recalled from AE-201; `q-embedding-budget` says 52 requests.
