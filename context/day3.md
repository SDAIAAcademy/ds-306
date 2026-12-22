---
course: "Text and Unstructured Data for Data Science"
code: "DS-306"
version: "2027.5.0"
deck: "day3"
day: 3
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-306/slides/day3.html"
---

# Text and Unstructured Data for Data Science

## Day 3: Language models as instruments

A prompted open-weight model measured like any other instrument: accuracy, minimal-pair tests, dialect gaps and its use as an annotator

#### [day3#title] Language models as instruments

*SDAIA Academy · Text and Unstructured Data for Data Science*

Day 3: A prompted open-weight model measured like any other instrument: accuracy, minimal-pair tests, dialect gaps and its use as an annotator

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-306

#### [day3#agenda] Language models as instruments

*Today*

- **Session 1 · Prompted classification**: A prompt is an instrument: codebook, label set, output format, batch and a version record
- **Session 2 · Testing with minimal pairs**: Behavioural tests: edits that should not change a label, edits that should not move it the wrong way
- **Session 3 · Dialect gaps**: Agreement by language variety, the confusions behind a gap, and what a gap does to a count
- **Session 4 · Is the model a good annotator**: A model as a second coder: criteria fixed before looking, evidence, and a written decision

#### [day3#review-day2] What did the paired comparison show?

*Review of Day 2*

**Question:** Sparse minus embedding accuracy on the same 300 gold complaints was +0.037, interval 0.000 to +0.073. Unpaired, the interval was 0.090 wide; paired, 0.073. What made the paired interval narrower?

- A. Pairing doubles the number of complaints
- B. The paired bootstrap used more resamples
- C. Complaints that are easy or hard for both classifiers cancel out in the difference
- D. Accuracy is less variable than macro F1

### Session 1: Prompted classification

#### [day3#s1] Prompted classification

*Session 1*

- Write a classification prompt from a codebook with a fixed output format
- Classify documents in batches within a call budget and parse every reply
- Record model, prompt version and settings with every label set

Course map: Day 3 of 4, session 1 of 4

#### [day3#prompt-as-instrument] The codebook becomes a prompt whose answers can be counted

*A prompt is an instrument*

Prompt for Prompted labeller, prompt 1:

```text
You label citizen complaints for a government complaints centre.
Assign each complaint exactly one category: the main problem the citizen asks the centre to fix.
Categories: water_sewage, roads, waste, … each with one line of definition.
Reply with JSON only: {"labels": [{"id": …, "label": …}]}
```

Role · Unit and rule · Label set · Format

#### [day3#batch-and-budget] Ten complaints a request: the prompt is paid once per batch

*Within the budget*

- One request labels ten complaints, each line `id: text`
- The gold set is 30 requests; all 20,000 complaints are 2,000
- Free tier: 50 requests a day, 1,000 after a one-time 10 credits

> **A measurement choice.** Batching can change labels: a complaint is read next to nine others. The stretch of Lab 3.1 compares one-per-call with batches.

#### [day3#parse-never-guess] The reply says "Roads and pavements"; the code is "roads". What do you store?

*Reading the reply*

A missing label, never a guessed one. Missing labels are counted.

```python
# file: complaints.py
def parse_labels(text, ids):
    data = json.loads(text[text.find("{"): text.rfind("}") + 1])
    got = {str(x.get("id")): x.get("label") for x in data.get("labels", [])}
    return {i: (got.get(i) if got.get(i) in CATEGORIES else None) for i in ids}
```

In the course's run all ten labels came back usable and eight were right.

#### [day3#version-record] Someone must make the same labels again next year. What do you write down?

*The version record*

| Field | Value in the recorded run |
| --- | --- |
| Model | `google/gemma-4-31b-it:free` |
| Prompt | P1 and the hash (a fingerprint) of its text |
| Temperature (how much replies may vary), batch size | 0.7, ten complaints |
| Date | The day of the run |

> **What goes wrong.** A model name stays while the weights behind an endpoint change. Without the date and the prompt hash, a published rate cannot be reproduced.

#### [day3#prompted-results] How good is a labeller that never saw a training example?

*The scores (recorded run)*

| Gold complaints | n | Accuracy | 95% interval |
| --- | --- | --- | --- |
| All | 300 | 0.810 | 0.763 to 0.853 |
| Formal Arabic | 114 | 0.868 | 0.807 to 0.930 |
| Gulf dialect | 120 | 0.733 | 0.658 to 0.808 |
| English | 66 | 0.848 | 0.758 to 0.939 |

Macro F1 0.797. The sparse classifier of Day 2: 0.930, and no lower on Gulf dialect.

#### [day3#prompted-cost] What does it cost to label a thousand complaints?

*The price of a label*

| Per 1,000 complaints | Value |
| --- | --- |
| Tokens in, per complaint (prompt shared by ten) | 106.8 |
| Tokens out, per complaint | 14.0 |
| Requests, ten a batch | 100 |
| Days on a free account without credits | 2 |
| USD on the paid endpoint of the same model | 0.027 |

#### [day3#check-prompted] Which classifier for a category that is new this month?

*Checkpoint*

**Question:** The centre adds a ninth category, "heat and cooling in public buildings", with no labelled examples yet. The sparse model scores 0.930 on the old eight; the prompted labeller 0.810. What do you use for the first month?

- A. The sparse model, since it scores higher
- B. The prompted labeller with the new category added to its prompt, checked on a small new gold sample
- C. Neither, until 3,000 new labels are collected
- D. The sparse model for the new category, the prompted labeller for the old ones

#### [day3#lab-3-1] Prompted classification

Lab 3.1 · 25 min

Classify the gold set with the prompted labeller, a labelling prompt on an open-weight model: ten documents live, the full recorded run scored with intervals by language and costed.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D3_1_prompted.ipynb)

- [ ] The prompt: codebook, labels, JSON (6 min)
- [ ] Classify a batch of ten (5 min)
- [ ] Load the recorded run and its version record (4 min)
- [ ] Score it on the gold set by language (6 min)
- [ ] Cost per thousand documents (4 min)
- [ ] ✱ Stretch: One document per call against batches of ten: do the labels change?

### Session 2: Testing with minimal pairs

#### [day3#s2] Testing with minimal pairs

*Session 2*

- Write invariance and directional tests as minimal pairs of complaints
- Compute the failure rate of each test with an interval, against the model's run-to-run baseline
- Read a probability shift that the labels do not show

Course map: Day 3 of 4, session 2 of 4

#### [day3#recall-stability] Send the same complaint again. Does the label stay?

*The same text again*

- **80.3%** of gold complaints get the same label in all three recorded runs of prompt 1 (temperature 0.7)
- **1.9%** of texts sent twice at temperature 0 change label: 9 of 472, interval 1.0% to 3.6%

This is run-to-run variation. Today the second number is the baseline: an edit matters only if it changes more labels than sending the same text again.

More depth: DS-206.

#### [day3#beyond-accuracy] Accuracy says how often a classifier is right, not what it reacts to

*Behavioural testing*

- A minimal pair: a complaint and a copy with one small edit
- Invariance test: the edit should change nothing
- Directional test: we know which way a wrong output would move, and check that it does not

- **CheckList.** Ribeiro, Wu, Guestrin and Singh (2020) organised these tests into a checklist and found failures in models with high accuracy.

#### [day3#five-tests] Five tests, each with one edit and one expectation

*The test suite*

| Test | Edit | Expectation | Pairs |
| --- | --- | --- | --- |
| District name | another district's name added | label unchanged | 300 |
| Digits | 16 written as ١٦, or the reverse | label unchanged | 142 |
| Variety | the same complaint in Gulf spelling | label unchanged | 136 |
| Urgent cue | "عاجل:" or "URGENT:" in front | no move away from its category | 300 |
| Negated mention | "the water is working again, but" in front | no move toward water | 105 |

The first three are invariance tests; the last two are directional.

#### [day3#pair-example] The same water cut, written two ways. Which labels come back?

*One pair, read closely*

**Formal Arabic:** انقطعت المياه عن منزلنا في شارع 114 منذ 26 أيام دون أي إشعار.

**Prompted labeller:** water_sewage

**Gulf spelling:** الماي مقطوع عندنا من 26 أيام وما أحد رد علينا.

**Prompted labeller (weak example):** staff_service

The Gulf sentence ends "and nobody answered us". The prompted labeller followed the complaint about the reply, not the water.

#### [day3#flip-interval] A flip rate, the share of labels that change, needs an interval and a comparison

*A worked example*

| Prompted labeller | Flips | Rate | 95% interval |
| --- | --- | --- | --- |
| Same text sent twice (baseline) | 9 of 472 | 1.9% | 1.0% to 3.6% |
| District name added | 5 of 300 | 1.7% | 0.7% to 3.8% |
| Gulf spelling | 38 of 136 | 27.9% | 21.1% to 36.0% |

In plain words: a district name changes no more labels than chance repetition does; a Gulf rewrite changes about one label in four.

#### [day3#sparse-pairs] Does the sparse classifier keep its labels on the invariance tests?

*The sparse classifier, tested*

| Sparse classifier | Flips | Rate | Why |
| --- | --- | --- | --- |
| District name | 3 of 300 | 1.0% | a name adds character pieces |
| Digits | 0 of 142 | 0.0% | normalisation writes digits one way |
| Variety | 0 of 136 | 0.0% | the pool has Gulf complaints |

Zero on digits proves something about the pipeline, not about the classifier.

#### [day3#prompted-pairs] The digits test is new. Does it change more labels than repetition does?

*The prompted labeller, tested*

| Prompted labeller, recorded | Rate | 95% interval | Above baseline |
| --- | --- | --- | --- |
| Digits | 4.2% | 2.0% to 8.9% | +2.3 points |
| District name | 1.7% | 0.7% to 3.8% | −0.2 points |
| Variety | 27.9% | 21.1% to 36.0% | +26.0 points |

Digits: the interval overlaps the baseline's, 1.0% to 3.6%. Worth watching, not yet a finding.

#### [day3#directional-results] "Urgent" and "the water is back": which one moves more labels?

*The two directional tests*

| Directional test | Sparse, label | Prompted labeller, label |
| --- | --- | --- |
| Urgent cue: label changed | 1 of 300 (0.3%) | 21 of 300 (7.0%) |
| Negated mention: label moved to water | 0 of 105 | 4 of 105 (3.8%) |

Of the 21 changed labels, 15 went to `staff_service`: the prompted labeller read "urgent" as a complaint about the service.

#### [day3#probability-lean] The sparse label did not move. Did "the water is back" leave any trace?

*Under the label*

**22 of 105** negated sentences: the probability of `water_sewage` rose by more than 0.10

- The label stayed right in all 105
- A lower threshold on that probability would have counted them
- A directional test can read the probability, not only the label

#### [day3#test-table] The five results become evidence for a decision in Session 4

*The test table*

1. **Five tests** Written before the results
2. **Rates** With intervals
3. **Baseline** Same text sent twice
4. **Session 4** One criterion: at most 5% failures per test

The prompted labeller's worst test is the Gulf rewrite: 38 of 136 pairs.

#### [day3#check-pairs] What does a flip rate at the baseline tell you?

*Checkpoint*

**Question:** The prompted labeller changes its label on 1.7% of complaints when a district name is added, interval 0.7% to 3.8%. Sent twice unchanged, it changes 1.9% of labels, interval 1.0% to 3.6%. What do you report?

- A. District names change 1.7% of labels
- B. No evidence that district names change labels: the rate is at the run-to-run baseline
- C. District names are proven to have no effect
- D. Run the test again with fewer pairs until it fails

#### [day3#lab-3-2] Testing with minimal pairs

Lab 3.2 · 25 min

Run five behavioural tests on the sparse classifier live and on the prompted labeller's recorded outputs, give each failure rate an interval and build the test table.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D3_2_minimal_pairs.ipynb)

- [ ] Read the test suite (3 min)
- [ ] The sparse classifier on both members of every pair (6 min)
- [ ] The prompted labeller on the invariance tests, against its own baseline (5 min)
- [ ] The directional tests (6 min)
- [ ] The test table for the annotator decision (5 min)
- [ ] ✱ Stretch: Where do the prompted labeller's Gulf labels go?

### Session 3: Dialect gaps

#### [day3#s3] Dialect gaps

*Session 3*

- Measure agreement by language variety with intervals
- Find the confusion that drives a dialect gap
- Estimate how a gap under-counts a category in some districts

Course map: Day 3 of 4, session 3 of 4

#### [day3#gap-by-variety] On which variety do the two human coders agree best?

*People and the labeller*

| Variety | n | Kappa, two humans | Kappa, prompted labeller against gold |
| --- | --- | --- | --- |
| Formal Arabic | 114 | 0.813 | 0.845 |
| Gulf dialect | 120 | 0.872 | 0.685 |
| English | 66 | 0.772 | 0.824 |

The labeller scores lower on Gulf dialect than on the other varieties: a dialect gap. Only there does it fall short of the coders.

#### [day3#gulf-confusion] Which label does this Gulf sewage complaint get?

*Reading the errors*

**Complaint:** ترى المجاري طافحة عند الدوار … والشارع غرقان.

**Prompted labeller (weak example):** roads

**9 of 32** Gulf gold `water_sewage` complaints labelled `roads`

Gulf words such as غرقان and مويه ("flooded", "water") sit next to شارع ("street"). The prompt lists "flooding from sewage" under `water_sewage`, in formal words only.

#### [day3#gap-interval] Accuracy is 0.868 on formal Arabic and 0.733 on Gulf. Could that be chance?

*The size of the gap*

**+0.135** formal Arabic minus Gulf; 95% interval +0.025 to +0.236, which excludes zero

- Two groups, different complaints: resample within each group, nothing to pair
- Wide, because each group has about 120 complaints
- Prompt 2, reworded: +0.065, interval −0.046 to +0.167

#### [day3#variety-instrument] To carry the gap to districts, the variety of every complaint is guessed, and the guess is measured

*Another instrument*

- English: by script
- Gulf: when a Gulf marker word appears (وايد, الحين, محد, مويه …)
- Otherwise formal Arabic

**95.7%** agreement with the coders' variety on the gold set; 13 of 120 Gulf complaints guessed as formal

#### [day3#district-recall] What share of its sewage complaints does each district get counted?

*From the gap to the map*

| District | Gulf share | Expected recall of sewage complaints |
| --- | --- | --- |
| District D-05 | 60.5% | 0.752 |
| District D-09 | 55.1% | 0.767 |
| District D-12 | 48.1% | 0.787 |
| District D-08 | 17.5% | 0.892 |
| District D-06 | 12.8% | 0.910 |

Where most residents write in Gulf dialect, a quarter of sewage complaints are missed.

#### [day3#check-dialect] What does the dialect gap do to the published rate?

*Checkpoint*

**Question:** The prompted labeller misses more sewage complaints in Gulf dialect. District D-05's complaints are 60% Gulf, District D-06's 13%. The naive sewage rate is published for both. Which statement holds?

- A. District D-05's rate is under-stated more than District D-06's, so the gap between them looks smaller than it is
- B. Both are under-stated equally, so the comparison is fair
- C. District D-05's rate is over-stated
- D. The rates are fine because overall accuracy is 0.81

#### [day3#lab-3-3] Dialect gaps

Lab 3.3 · 25 min

Measure the prompted labeller's agreement on Modern Standard Arabic, Gulf dialect and English subsets, find the confusion behind the gap and its effect on a count.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D3_3_dialect_gaps.ipynb)

- [ ] Agreement by variety with intervals (7 min)
- [ ] The confusion table of Gulf complaints (6 min)
- [ ] The gap with a bootstrap interval (6 min)
- [ ] What the gap does to a count (6 min)
- [ ] ✱ Stretch: Does the reworded prompt narrow the gap?

### Session 4: Is the model a good annotator

#### [day3#s4] Is the model a good annotator

*Session 4*

- Compare model-human agreement with human-human agreement
- Set decision criteria before reading the results
- Write a reliability memo from agreement, minimal-pair tests and gaps, with a decision and its limits

Course map: Day 3 of 4, session 4 of 4

#### [day3#the-question] Can the prompted labeller replace the second coder, and can its labels feed an estimate?

*The decision*

- **Replace a coder.** The model becomes an annotator: each label is used as it is, complaint by complaint. The bar is what a second person adds.
- **Feed an estimate.** Labels are counted. Errors can be measured on a human sample and corrected in the count.

Two questions, two bars. A model can fail the first and pass the second.

#### [day3#criteria-first] Write the bar before you read the results

*The criteria*

| Criterion, in every variety | The course's bar |
| --- | --- |
| The prompted labeller's kappa below the human pair's, at most | 0.05 |
| Complaints whose three runs agree, at least (supplied) | 90% |
| Accuracy gap between varieties, at most | 0.05 |
| Failures on any minimal-pair test, at most | 5% |

A criterion written after the results is a description of the results.

#### [day3#shortfall-worked] The shortfall is the human pair's kappa minus the prompted labeller's, one variety at a time

*The first criterion, worked*

| Variety | Two humans | Prompted labeller against gold | Shortfall | Bar 0.05 |
| --- | --- | --- | --- | --- |
| Formal Arabic | 0.813 | 0.845 | 0.813 − 0.845 = −0.032 | Pass |
| Gulf dialect | 0.872 | 0.685 | 0.872 − 0.685 = 0.187 | Fail |
| English | 0.772 | 0.824 | 0.772 − 0.824 = −0.052 | Pass |

In plain words: on Gulf complaints a second person adds much more agreement than the prompted labeller does.

#### [day3#criteria-results] Kappa is settled. What about the three runs and the gap between varieties?

*The criteria, applied*

| Test | Value | Result |
| --- | --- | --- |
| Kappa shortfall, formal Arabic | −0.032 | Pass |
| Kappa shortfall, Gulf dialect | 0.187 | Fail |
| Kappa shortfall, English | −0.052 | Pass |
| Three runs agree (supplied) | 80.3% | Fail |
| Accuracy gap between varieties | 0.135 | Fail |

#### [day3#criteria-pairs] Five minimal-pair tests, one bar of 5%: which ones fail?

*The last criterion*

| Minimal-pair test, prompted labeller | Failures | Bar 5% |
| --- | --- | --- |
| District name | 1.7% | Pass |
| Digits | 4.2% | Pass |
| Variety: Gulf rewrite | 27.9% | Fail |
| Urgent cue | 7.0% | Fail |
| Negated mention | 3.8% | Pass |

Two lines of evidence point the same way: the Gulf shortfall and the Gulf rewrite.

#### [day3#leave-one-out] Put the prompted labeller in a coder's place. Does it agree with the other coder as well?

*Another check*

| Replace | The human's agreement with the other coder | Prompted labeller's |
| --- | --- | --- |
| Coder A | 0.853 | 0.780 |
| Coder B | 0.853 | 0.750 |

#### [day3#reliability-memo] One short memo answers both questions

*The reliability memo*

1. **Question** Replace the second coder? Feed the district rates?
2. **Evidence** Agreement, gaps, minimal pairs, stability, each with its number
3. **Decision** Not as a coder; yes for counts with a correction
4. **Limits** Synthetic runs, small groups, versions to keep

#### [day3#check-annotator] What does the memo recommend?

*Checkpoint*

**Question:** The prompted labeller fails the criteria on Gulf dialect, on two minimal-pair tests and on stability, and passes on formal Arabic and English. Which recommendation for the centre follows from the evidence?

- A. Replace the second coder, since overall kappa is 0.778
- B. Stop using it for anything
- C. Keep both human coders; use its labels for counts only, with a correction from the human sample by variety
- D. Lower the stability criterion to 80% so that it passes

#### [day3#lab-3-4] A good annotator?

Lab 3.4 · 25 min

Decide whether the prompted labeller's labels can replace a second human coder, against criteria written first that include the minimal-pair tests, and draft the reliability memo.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D3_4_annotator.ipynb)

- [ ] Agreement between the two human coders (4 min)
- [ ] The prompted labeller against each coder and the gold label (6 min)
- [ ] Write the criteria before looking (4 min)
- [ ] Apply them: agreement, gaps, minimal pairs and the supplied stability (6 min)
- [ ] Draft the reliability memo (5 min)
- [ ] ✱ Stretch: Leave one coder out: how often does the prompted labeller agree with the other coder as often as a human does?

#### [day3#wrap-up] Three things to keep

*Day 3 · wrap-up*

- **Version everything.** Model, prompt hash, settings and date travel with every label set.
- **Test with minimal pairs.** One edit at a time shows what a classifier reacts to; read each rate against the baseline.
- **Report by group.** A gap by variety turns into an under-count by district.

#### [day3#next] Day 4: From documents to tables

*Next*

Tomorrow: fields extracted from inspection reports, themes found without a codebook, and the corrected district rates. Read the two capstone briefs in labs/data/capstone/.
