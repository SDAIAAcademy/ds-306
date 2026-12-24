---
course: "Text and Unstructured Data for Data Science"
code: "DS-306"
version: "2027.5.1"
deck: "day2"
day: 2
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-306/slides/day2.html"
---

# Text and Unstructured Data for Data Science

## Day 2: From word lists to learned classifiers

A word list, a sparse and an embedding classifier, each scored by language on the same gold set and compared fairly

#### [day2#title] From word lists to learned classifiers

*SDAIA Academy · Text and Unstructured Data for Data Science*

Day 2: A word list, a sparse and an embedding classifier, each scored by language on the same gold set and compared fairly

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-306

#### [day2#agenda] From word lists to learned classifiers

*Today*

- **Session 1 · Counting with word lists**: A dictionary method measured like a classifier: precision and recall by language, and what defeats it
- **Session 2 · Sparse baselines**: Character n-grams and a linear model: the baseline every other classifier must beat
- **Session 3 · Embeddings as features**: Vectors from a hosted embedding model as features, within a budget of calls
- **Session 4 · Comparing classifiers fairly**: Two classifiers on the same 300 documents: a paired bootstrap by language and a decision with its cost

#### [day2#review-day1] What does the redaction miss rate tell the data protection officer?

*Review of Day 1*

**Question:** The redaction left 26 of 122 marked names readable in the audited sample, and no phone or identity number. What follows for the release of redacted text?

- A. Phone numbers are proven absent from the redacted corpus
- B. About one name in five survives: a name rule or a review is needed before release
- C. The overall miss rate of 7.7% is low enough to release
- D. The audited sample must be re-marked before anything is decided

### Session 1: Counting with word lists

#### [day2#s1] Counting with word lists

*Session 1*

- Write a word list for a category in formal Arabic, Gulf spellings and English
- Measure the list's precision and recall by language on a gold set
- Show how dialect spellings, second topics and negation defeat a list, and grow it from the training pool

Course map: Day 2 of 4, session 1 of 4

#### [day2#recall-gold] The gold set: 300 complaints with a label that people agreed on

*The reference for every score*

1. **Codebook** Eight categories
2. **Two coders** Kappa 0.829: agreement corrected for chance, 1 is perfect
3. **Adjudicated** Differences settled: 300 gold labels

| Item | Value |
| --- | --- |
| Gulf dialect | 120 |
| Formal Arabic | 114 |
| English | 66 |

Every score today is computed against the adjudicated label, by language variety. The gold set is a random sample, so small groups get wide intervals.

#### [day2#oldest-instrument] A word list is the oldest text classifier: a complaint with a listed word is counted

*Dictionary methods*

- **Readable**: anyone can print the list and audit it
- **Cheap**: no training data, no model call, no text leaves the computer
- **Untested** until someone scores it: a list that works on one kind of text can fail on another

- **The pre-work list.** It labelled 0.857 of the gold set right (its accuracy). Today you write a list for one category and measure it by variety.

> **Recap.** Precision: of the complaints flagged, the share that belong. Recall: of the complaints that belong, the share flagged.

#### [day2#three-vocabularies] One category needs three vocabularies: formal Arabic, Gulf and English

*Water and sewage, in words*

| Meaning | Formal Arabic | Gulf spelling | English |
| --- | --- | --- | --- |
| water | مياه | ماي، مويه | water |
| sewage | صرف صحي | مجاري | sewage |
| overflowing | طفح | طافحة | overflowing |
| pipe | أنبوب | ماسورة | pipe |
| leak | تسرب | تسريب | leak |

The starter list has only the formal Arabic and English words. Matching ignores the article and the one-letter prefixes in front of a word.

#### [day2#starter-scores] How many of the 64 water complaints does the starter list find?

*The starter list*

| Variety | Water complaints | Flagged | Precision | Recall |
| --- | --- | --- | --- | --- |
| Formal Arabic | 24 | 31 | 0.774 | 1.000 |
| Gulf dialect | 32 | 0 | none | 0.000 |
| English | 8 | 11 | 0.727 | 1.000 |
| All | 64 | 42 | 0.762 | 0.500 |

#### [day2#precision-recall-plain] Precision asks about the flagged complaints; recall asks about the water complaints

*Reading the two numbers*

- **Precision = 32 / 42 = 0.762.** The list flagged 42 complaints. The gold label says 32 of them are about water. One flag in four is a false alarm.
- **Recall = 32 / 64 = 0.500.** The gold set has 64 water complaints. The list flagged 32 of them. Half are missed.

The two errors pull a count in opposite directions: false alarms add complaints, misses remove them.

#### [day2#what-defeats] Where does the starter list go wrong?

*Reading the errors*

- **Missing words.** All 32 misses are Gulf complaints. Gulf words such as مجاري and طافحة are not on the list.
- **Other meanings.** 10 false alarms: 6 complaints about another problem with a second sentence about water, and 4 about the toilets of a park.
- **Negation.** Sentences that say the water is working again, then name another problem: 70 of 105 are flagged.

#### [day2#grow-from-pool] The data suggests new words, and a person decides which to keep

*Growing the list*

The training pool: 3,000 other complaints, each routed to a category by the intake team.

| Candidate | In water complaints | Elsewhere | Decision |
| --- | --- | --- | --- |
| طافحه (overflowing) | 147 | 20 | keep |
| مجاري (sewers) | 130 | 19 | keep |
| اسبوعين (two weeks) | 79 | 6 | leave out: one campaign |
| لا (no) | 80 | 14 | leave out: grammar |
| مويه (water) | 124 | 28 | keep |

Never take words from the gold set: it is the test. Ten words were kept, eight of them from the top 25.

#### [day2#grown-scores] Ten words added, most of them Gulf. Which rows of the table change?

*The grown list*

| Grown list | Precision | Recall |
| --- | --- | --- |
| Gulf dialect | 0.914 | 1.000 |
| Formal Arabic | 0.774 | 1.000 |
| English | 0.727 | 1.000 |
| All | 0.831 | 1.000 |

> **What goes wrong.** The grown list now flags all 105 negated sentences, the Gulf ones too. It finds more and still cannot read "but".

#### [day2#list-rate] The starter list puts District D-06 above District D-05. Does the grown list agree?

*From flags to a rate*

| Share flagged, gold set | Value |
| --- | --- |
| Gold label | 0.213 |
| Starter list | 0.140 |
| Grown list | 0.257 |

| Per 10,000 residents | Starter | Grown |
| --- | --- | --- |
| District D-05 | 23.1 | 61.7 |
| District D-09 | 19.9 | 51.5 |
| District D-06 | 26.7 | 32.5 |
| District D-08 | 25.7 | 30.0 |

A list that misses Gulf complaints ranks the districts by how people write. The grown list reverses the order, and over-counts.

#### [day2#check-wordlist] What must come before a list is used in a new place?

*Checkpoint*

**Question:** A sewage word list scores precision 0.90 and recall 0.95 on formal Arabic gold complaints. A manager wants to use it in two districts that write mostly in Gulf dialect. What comes first?

- A. Nothing: recall of 0.95 is high enough for any district
- B. Add the 25 words the pool ranks highest, then use it
- C. Measure its precision and recall on the Gulf complaints of the gold set
- D. Add Gulf words from the gold set until Gulf recall reaches 1.0

#### [day2#lab-2-1] Counting with word lists

Lab 2.1 · 25 min

Write a word list for water and sewage complaints, score it by language on the gold set, find what defeats it, grow it from the pool and compare the rate it gives.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D2_1_word_lists.ipynb)

- [ ] The gold set, as supplied (3 min)
- [ ] A starter list: precision and recall by language (7 min)
- [ ] What defeats a list (5 min)
- [ ] Grow the list from the training pool and measure again (6 min)
- [ ] The rate a list gives (4 min)
- [ ] ✱ Stretch: A negation rule: what does it fix, and what does it leave?

### Session 2: Sparse baselines

#### [day2#s2] Sparse baselines

*Session 2*

- Build character n-gram features for Arabic and English text
- Train a linear classifier on a noisy training pool
- Score it on the gold set with bootstrap intervals by language

Course map: Day 2 of 4, session 2 of 4

#### [day2#baseline-first] A baseline, the simplest trained model that works, sets the bar for all the others

*The first rung*

- **Cheap.** Trains and predicts in seconds on a laptop processor.
- **Local.** No text leaves the computer: no data classification question to settle.
- **Readable.** Each weight belongs to a piece of text you can print.

#### [day2#char-ngrams] Character n-grams, short runs of letters, let different forms of one word share evidence

*What the model reads*

`الحديقه` `حديق` `ديقه` `حديقتنا` `حديق` `ديقت`

- The article ال and suffixes such as نا change the word but keep most of its pieces
- `char_wb`: n-grams inside word boundaries, 2 to 5 characters
- Normalisation and the dialect map from Day 1 run first, so spelling variants collapse

#### [day2#tfidf] TF-IDF weights a piece by how often it appears here and how rare it is elsewhere

*Weights*

```python
# file: lab 2.2
vec = TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5),
                      min_df=2, sublinear_tf=True)
X_pool = vec.fit_transform(prep(pool.text))   # fit on the pool only
X_gold = vec.transform(prep(gold.text))
model = LogisticRegression(max_iter=2000, C=5).fit(X_pool, pool.routing_label)
```

8,388 features, most of them zero for any one text: a sparse model. Trained and scored in 6.4 seconds on a laptop.

#### [day2#noisy-pool] The pool's labels are the intake team's routing, fast and unchecked

*The training labels*

- 3,000 redacted complaints, each routed once by intake
- Some routing is wrong, and not at random: permits and staff conduct trade places, so do waste and parks
- A model trained on them learns the habits too

- **The rule.** Train on the noisy labels, score on the gold set. Never score on the labels you trained on.

#### [day2#sparse-results] How often is the character n-gram classifier right?

*The baseline's scores*

| Gold complaints | n | Accuracy | 95% interval |
| --- | --- | --- | --- |
| All | 300 | 0.930 | 0.900 to 0.957 |
| Formal Arabic | 114 | 0.921 | 0.868 to 0.965 |
| Gulf dialect | 120 | 0.942 | 0.900 to 0.983 |
| English | 66 | 0.924 | 0.848 to 0.985 |

Macro F1, which balances precision and recall and gives each of the eight categories the same weight: 0.917.

#### [day2#interval-width] The interval for English is more than twice as wide because it rests on 66 complaints

*Reading an interval*

- **Bootstrap**: resample the gold complaints with replacement, recompute the score, repeat 2,000 times. The middle 95% of the results is the interval
- Width shrinks with the square root of n: four times the complaints halves it

> **What goes wrong.** "English is 0.924 and Arabic 0.921, so they are equal." The intervals say the gold set cannot tell.

#### [day2#word-vs-char] Read whole words instead of characters: which variety loses most?

*Another choice of pieces*

| Accuracy | Characters | Words |
| --- | --- | --- |
| Formal Arabic | 0.921 | 0.886 |
| Gulf dialect | 0.942 | 0.925 |
| English | 0.924 | 0.955 |

Formal Arabic words carry prefixes and suffixes. But differences of this size sit inside the intervals: a direction to check, not a finding.

#### [day2#check-sparse] Where should the classifier be scored?

*Checkpoint*

**Question:** A colleague reports 0.97 accuracy for the n-gram classifier, measured on a random fifth of the 3,000 pool complaints held out from training. What is wrong with the number?

- A. It is scored against routing labels nobody checked, which share the model's own training habits
- B. 600 complaints are too few to score on
- C. The held-out complaints leaked into training
- D. Accuracy should have been macro F1

#### [day2#lab-2-2] A character n-gram classifier

Lab 2.2 · 25 min

Train a character n-gram classifier on the 3,000-document pool and score it on the 300-document gold set, with intervals by language.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D2_2_sparse.ipynb)

- [ ] Load the pool and the gold set (3 min)
- [ ] Character n-grams with TF-IDF (6 min)
- [ ] A logistic classifier (5 min)
- [ ] Macro F1 and accuracy on the gold set (5 min)
- [ ] Bootstrap intervals by language (6 min)
- [ ] ✱ Stretch: Word n-grams instead: which language loses most?

### Session 3: Embeddings as features

#### [day2#s3] Embeddings as features

*Session 3*

- Explain what an embedding vector keeps and loses
- Train a classifier on embeddings fetched within a call budget
- Report scores per language with the cost of the vectors

Course map: Day 2 of 4, session 3 of 4

#### [day2#what-a-vector-is] An embedding is a list of numbers that places texts with similar meanings close together

*Meaning as numbers*

- A model reads the text and returns its numbers, a vector of fixed length
- Close vectors: complaints about the same thing, even in different words or languages
- A simple classifier on top learns the categories from a few examples each

- **What it loses.** Which words carried the decision. A wrong label is harder to explain than with n-gram weights.

#### [day2#hosted-embeddings] A free hosted embedding model, within a budget of requests

*The tool slot*

| Setting | Value, read on 15 November 2026 |
| --- | --- |
| Default model | `nvidia/nemotron-3.5-embed-1b:free` on OpenRouter |
| Free requests | 20 a minute; 50 a day, or 1,000 a day after a one-time purchase of 10 credits |
| Texts per request | Up to 64 in the labs, cached on disk |
| Paid endpoint of this model | None listed |

Other examples for the same slot: sentence-transformers models served elsewhere, or a commercial embedding API.

#### [day2#call-budget] 25 requests of 64 texts: how many training complaints can you embed?

*The budget*

1. **Gold first** 300 complaints: 5 requests of 64
2. **The rest** 20 requests: 1,280 pool complaints
3. **Stratified** Sampled within each routing label, so every category is there

Every vector is cached: a rerun of the notebook costs no request.

#### [day2#standin-honesty] Without a working key, a stand-in plays the model, and the lab says so on every number

*When no key works*

- It turns character pieces into 384 numbers: it sees wording, like the sparse model, not meaning
- So it tests the lab's code, not an embedding model
- The course's own run used it: no key that worked was available

> **What goes wrong.** A stand-in score is quoted as "the embedding model". Every table from such a run carries the words "stand-in".

#### [day2#embed-results] Does the stand-in classifier come close to the baseline's 0.930?

*The scores (stand-in vectors)*

| Gold complaints | n | Accuracy | 95% interval |
| --- | --- | --- | --- |
| All | 300 | 0.893 | 0.860 to 0.927 |
| Formal Arabic | 114 | 0.877 | 0.816 to 0.930 |
| Gulf dialect | 120 | 0.917 | 0.867 to 0.967 |
| English | 66 | 0.879 | 0.788 to 0.955 |

Trained on 1,280 pool complaints, a little under half the sparse model's 3,000.

#### [day2#embed-cost] The endpoint is free. What do 1,000 complaints cost?

*The price of free*

| Per 1,000 complaints | Value |
| --- | --- |
| Requests | 15.8 |
| Money on the free endpoint | 0 |
| Days to embed all 20,000 at 50 requests a day | 6.2 |

> **And the data.** Each request sends redacted complaints to a third party. The classification of that text decides whether this lab is allowed at all with real data.

#### [day2#check-embeddings] What can you report from a stand-in run?

*Checkpoint*

**Question:** Your key failed and Lab 2.3 ran on the stand-in vectors, with 0.893 gold accuracy. The centre director asks whether embeddings beat the n-gram baseline. What do you answer?

- A. "No: embeddings reach 0.893 against 0.930"
- B. "Yes: embeddings usually beat n-grams"
- C. "Not measured yet: the code works, the comparison needs a run with the hosted model"
- D. "Embeddings cannot be used at the centre"

#### [day2#lab-2-3] An embedding classifier

Lab 2.3 · 25 min

Embed the pool and the gold set with a free hosted model within a call budget, train a classifier on the vectors and score it per language.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D2_3_embeddings.ipynb)

- [ ] Embed the pool and the gold set within the budget (7 min)
- [ ] A logistic head on the vectors (5 min)
- [ ] Scores per language with intervals (7 min)
- [ ] Calls, seconds and cost per thousand documents (6 min)
- [ ] ✱ Stretch: Join the sparse and the embedding features: does the union beat both?

### Session 4: Comparing classifiers fairly

#### [day2#s4] Comparing classifiers fairly

*Session 4*

- Explain why scores on the same documents are compared in pairs
- Compute a paired bootstrap interval for a difference in accuracy
- Decide between classifiers by language with cost in view

Course map: Day 2 of 4, session 4 of 4

#### [day2#recap-pairing] 0.930 against 0.893, and the intervals overlap. Is the first classifier better?

*Two scores, one gold set*

- **Read apart.** Sparse: 0.900 to 0.957. Stand-in embedding: 0.860 to 0.927. Two separate intervals cannot say: they ignore that both classifiers labelled the same 300 complaints.
- **Read together.** One paired difference for each complaint: right minus right, so −1, 0 or 1. 300 complaints, 300 differences.

More depth: AE-201.

#### [day2#two-by-two] Which of the 300 complaints decide the comparison?

*Who was right*

|  | Embedding right | Embedding wrong |
| --- | --- | --- |
| Sparse right | 258 | 21 |
| Sparse wrong | 10 | 11 |

Only 31. Where both are right or both wrong, the difference is zero; the 21 and the 10 are the evidence.

#### [day2#paired-bootstrap] A paired bootstrap resamples complaints, keeping each pair together

*An interval for the difference*

```python
# file: lab 2.4
diff = ok_sparse - ok_embed            # one value per complaint: -1, 0 or 1
means = [diff[rng.integers(0, 300, 300)].mean() for _ in range(2000)]
low, high = np.percentile(means, [2.5, 97.5])
```

**+0.037** sparse minus embedding, 95% interval 0.000 to +0.073

#### [day2#paired-by-language] Does the sparse model lead in every variety?

*The same, by variety*

| Variety | n | Sparse minus embedding | 95% interval |
| --- | --- | --- | --- |
| Formal Arabic | 114 | +0.044 | −0.018 to +0.105 |
| Gulf dialect | 120 | +0.025 | −0.025 to +0.083 |
| English | 66 | +0.045 | −0.030 to +0.121 |

The same direction in all three, but every interval crosses zero: in no variety can the gold set separate them.

#### [day2#paired-vs-unpaired] What happens to the interval if you forget that the complaints are the same?

*With and without the pairs*

| Item | Value |
| --- | --- |
| Unpaired | 0.090 wide |
| Paired | 0.073 wide |

Hard complaints are hard for both. Resampling the two columns independently counts this shared difficulty twice.

#### [day2#decision-cost] When the scores cannot separate two classifiers, cost and risk decide

*The decision*

|  | Character n-grams | Hosted embeddings |
| --- | --- | --- |
| Gold accuracy | 0.930 | 0.893 (stand-in) |
| Per 1,000 complaints | Seconds of laptop time | About 16 requests, a daily limit |
| Text leaves the centre | No | Yes, redacted |

> **The decision written in the lab.** Keep the n-gram classifier; rerun the comparison with the hosted model before it is final.

#### [day2#check-paired] How do you read +0.037 with an interval of 0.000 to +0.073?

*Checkpoint*

**Question:** The paired difference in gold accuracy, sparse minus embedding, is +0.037 with a 95% interval from 0.000 to +0.073. Which sentence belongs in the report?

- A. The two classifiers perform the same
- B. The sparse classifier is probably better by up to seven points, but a difference of zero cannot be ruled out
- C. The sparse classifier is 3.7 points better
- D. The embedding classifier may be the better one, since the interval reaches zero

#### [day2#lab-2-4] Compare classifiers fairly

Lab 2.4 · 25 min

Compare the sparse and embedding classifiers on the gold set with paired bootstrap intervals, overall and by language, and write the decision.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D2_4_paired_bootstrap.ipynb)

- [ ] Load both classifiers' predictions on the gold set (4 min)
- [ ] Paired differences per document (5 min)
- [ ] A paired bootstrap interval (7 min)
- [ ] The same, by language (5 min)
- [ ] The decision, with cost (4 min)
- [ ] ✱ Stretch: An unpaired bootstrap of the same difference: how much wider is it?

#### [day2#wrap-up] Three things to keep

*Day 2 · wrap-up*

- **A list is a classifier.** Score it like one: precision and recall by language, on gold, with words taken only from the pool.
- **Score on gold.** Train on the labels you have; score on the labels people checked, with intervals by language.
- **Pair the comparison.** Same documents, paired differences, an interval, then cost and risk.

#### [day2#next] Day 3: Language models as instruments

*Next*

Tomorrow the prompted labeller, a labelling prompt on an open-weight model, labels the gold set. Read data/prompts/label_p1.md and note one sentence you would change.
