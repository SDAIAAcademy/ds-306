---
course: "Text and Unstructured Data for Data Science"
code: "DS-306"
version: "2027.4.0"
deck: "day4"
day: 4
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-306/slides/day4.html"
---

# Text and Unstructured Data for Data Science

## Day 4: From documents to tables

Validated extraction, field-level scores, clusters, and estimates corrected with the human sample

#### [day4#title] From documents to tables

*SDAIA Academy · Text and Unstructured Data for Data Science*

Day 4: Validated extraction, field-level scores, clusters, and estimates corrected with the human sample

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-306

#### [day4#agenda] From documents to tables

*Today*

- **Session 1 · Schema-constrained extraction**: A schema the model must fill, validation of every reply, and nulls instead of invented values
- **Session 2 · Field-level validation**: Precision and recall per field, with nulls counted correctly, and the commonest errors
- **Session 3 · Structure in text**: Clusters of embeddings as a way to see a corpus, and why a cluster is not a category
- **Session 4 · Errors downstream**: A complaint rate from model labels, corrected with the human sample, with intervals

#### [day4#review-day3] What did the criteria decide?

*Review of Day 3*

**Question:** The prompted labeller failed the criteria on Gulf dialect (kappa 0.187 below the human pair), on the Gulf rewrite of the minimal pairs (27.9% of labels changed) and on stability (80.3% of complaints with three agreeing runs). What did the reliability memo recommend?

- A. Stop using its labels altogether
- B. Keep the second coder; use the prompted labeller's labels for counts, corrected with the gold set by variety
- C. Replace the coder with the majority of three runs
- D. Relax the stability criterion to 80%

### Session 1: Schema-constrained extraction

#### [day4#s1] Schema-constrained extraction

*Session 1*

- Define a schema with types, ranges and allowed values for six fields
- Request schema-constrained output and validate every reply
- Return a null for a field the text does not state

Course map: Day 4 of 4, session 1 of 4

#### [day4#report-to-row] One report, six fields, each with a type and a rule

*From report to row*

**IR-0005:** تاريخ الزيارة: 19 سبتمبر 2026. الحي: D-04. لاحظ المفتش طفح مياه الصرف … الخلل جسيم. يشكل خطرا على المارة. يجب الإصلاح خلال 10 أيام.

| Field | Value |
| --- | --- |
| district | `D-04` |
| inspection_date | `2026-09-19` |
| defect_type | `sewage_overflow` |
| severity | `high` |
| hazard_to_public | `true` |
| repair_deadline_days | `10` |

Three values are copied from the text. The other three are read, then fitted to a fixed list.

#### [day4#schema] A schema says what a valid answer is before any model answers

*The contract*

```python
# file: D4_1_extraction.ipynb
class Inspection(BaseModel):
    model_config = ConfigDict(extra="forbid")
    district: Optional[Literal[CODES]] = None
    inspection_date: Optional[date] = None      # and a 2026 check
    defect_type: Optional[Literal[DEFECTS]] = None
    severity: Optional[Literal["low", "medium", "high", "critical"]] = None
    hazard_to_public: Optional[bool] = None
    repair_deadline_days: Optional[int] = Field(None, ge=1, le=90)
```

Every field may be empty (`None`, or null in JSON): a report may not state it, and the schema must allow that answer.

#### [day4#validate-repair] JSON mode makes a reply readable by code; the schema decides whether it is accepted

*Ask, validate, repair*

1. **1 · Ask** Prompt and report, JSON mode
2. **2 · Validate** "Dist. D-04", "07/06/2026", "Minor": three errors
3. **3 · Repair once** Send the errors back; validate again

> **What goes wrong.** The repaired IR-0002 is valid and still wrong: no district, day and month swapped, a hazard the report denies.

#### [day4#null-not-invented] 177 of the 500 reports give no deadline. How many get one from the model?

*Empty fields*

**47 of 177** reports with no deadline got one in the recorded run (26.6%)

- The invented values match the severity table
- Yet the prompt says: never infer it from the severity
- A grounding rule accepts a value only if the text states it. It catches all 47

#### [day4#grounding-rule] What does the grounding rule do with each of these deadlines?

*One rule, two reports*

| Report says | Model gave | After the rule |
| --- | --- | --- |
| "Repair must be done within 10 days." (IR-0005, in Arabic) | 10 | 10: the days are in the text |
| "The repair date will be set later." | 14 | null: no days in the text |

In plain words: the model may read the number, but it may not supply one. In the recorded run, 14 was the commonest invented deadline.

#### [day4#check-extraction] What should come back for a field the report does not state?

*Checkpoint*

**Question:** A report reads "The repair date will be set later." The defect is serious. The schema allows `repair_deadline_days` from 1 to 90 or null. Which extraction is right?

- A. 7, the usual deadline for a serious defect
- B. 0, meaning no deadline
- C. "later"
- D. null

#### [day4#lab-4-1] Six fields, validated

Lab 4.1 · 25 min

Extract six fields from inspection reports into a validated schema, repair replies that fail and keep a null where the report states nothing.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D4_1_extraction.ipynb)

- [ ] The schema with Pydantic (6 min)
- [ ] The prompt and three reports (6 min)
- [ ] Validate and repair (6 min)
- [ ] A null, not an invented value (4 min)
- [ ] Twelve reports, saved with the version (3 min)
- [ ] ✱ Stretch: Add a seventh field, the street number, and measure it on the twelve reports

### Session 2: Field-level validation

#### [day4#s2] Field-level validation

*Session 2*

- Define precision and recall for a field that may be empty
- Compute them per field over 500 reports
- List the commonest errors per field and the rule that would catch each

Course map: Day 4 of 4, session 2 of 4

#### [day4#outcomes] A field that may be empty has five outcomes, not two

*Scoring one field*

| Outcome | Reference | Extracted | Counts against |
| --- | --- | --- | --- |
| Right | a value | the same value | neither |
| Wrong | a value | another value | precision and recall |
| Missed | a value | empty | recall |
| Invented | empty | a value | precision |
| Correctly empty | empty | empty | neither |

Precision: right, out of every value the model gave. Recall: right, out of every value the reports state.

#### [day4#field-scores] 94% of all values are right. Which field would you trust least?

*Six fields, scored (recorded run)*

| Field | Precision | Recall |
| --- | --- | --- |
| district | 1.000 | 0.942 |
| inspection_date | 0.966 | 0.966 |
| defect_type | 0.968 | 0.968 |
| severity | 0.968 | 0.968 |
| hazard_to_public | 0.908 | 0.908 |
| repair_deadline_days | 0.870 | 0.972 |

#### [day4#deadline-worked] 47 invented deadlines in 177 empty fields: what do they do to the scores?

*A worked example*

- **Empty kept empty: 130 / 177 = 0.734.** 177 reports give no deadline. In 130 the model left the field empty. In 47 it wrote a number.
- **Precision 0.870.** The 47 invented deadlines are the only wrong values: 314 / 361. Recall stays high, 0.972, because invention adds answers.

In plain words: about one report in four without a deadline gets one anyway, and the schedule cannot tell which.

#### [day4#error-patterns] What is the commonest error in each field, and where does it happen?

*Reading the errors*

| Field | Commonest error | n | Where |
| --- | --- | --- | --- |
| district | left empty for a spelling variant | 29 | Arabic 8% |
| inspection_date | day and month swapped | 17 | dd/mm/yyyy 15% |
| defect_type | damaged pavement read as pothole | 9 | English 4% |
| severity | medium read as low | 16 | Arabic 5% |
| hazard_to_public | "no risk" read as a risk | 46 | Arabic 9% |
| repair_deadline_days | empty filled with 14 | 18 | Arabic 12% |

#### [day4#date-swap] "07/06/2026" and "19/09/2026": which one can be misread?

*One error, explained*

**Report:** 07/06/2026

**Day first:** 7 June 2026

**Month first (weak example):** 6 July 2026

- "19/09/2026" has one reading: there is no month 19
- So a date can be swapped only when its day is 12 or less
- All 17 swaps are in the dd/mm/yyyy style, 15% of those dates
- Dates in words, such as "19 September 2026", are never swapped

#### [day4#rules-in-code] Most fixes are rules in code, not a better prompt

*What to fix, and where*

- Deadline: keep it only when written in the text
- Dates with slashes: parse in code, day first
- District: a list of spelling variants kept with the schema
- Hazard: check the negated phrase, override to false

- **The validation report.** One line per field: precision, recall, the commonest error and the rule that catches it. It goes to the head of field inspections with the table.

#### [day4#check-field] Which number tells the inspections head whether to trust the deadlines?

*Checkpoint*

**Question:** The head of field inspections will schedule repairs from `repair_deadline_days`. A wrong deadline sends a crew on the wrong day; a missing one is checked by phone. Which measure answers his question?

- A. The deadline field's precision, with the share of empty deadlines that stayed empty
- B. The accuracy pooled over all six fields
- C. The deadline field's recall
- D. The share of replies that passed the schema

#### [day4#lab-4-2] Field-level validation

Lab 4.2 · 25 min

Compute per-field precision and recall of the recorded extraction run over 500 reports, list the commonest errors and write the validation report.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D4_2_field_validation.ipynb)

- [ ] Load the run and the reference (3 min)
- [ ] Matching rules per field (5 min)
- [ ] Precision and recall per field (7 min)
- [ ] The commonest errors per field (6 min)
- [ ] The validation report (4 min)
- [ ] ✱ Stretch: An interval for the precision of the deadline field

### Session 3: Structure in text

#### [day4#s3] Structure in text

*Session 3*

- Run k-means on complaint vectors and read the silhouette for several k
- Name clusters from their terms and examples
- Compare clusters with codebook categories and say what each shows

Course map: Day 4 of 4, session 3 of 4

#### [day4#recall-kmeans] K-means splits the complaints into k groups, each around its own centre

*Groups without a codebook*

- Each group is a cluster; here, 1,000 complaint vectors, compared by cosine distance (based on the angle between them)
- Near 1: well inside its cluster. Near 0: on the border
- Today's question: does a cluster match a codebook category, or something else?

**(b − a) / max(a, b)** the silhouette of one complaint: a is its distance to its own cluster, b to the nearest other cluster

More depth: DS-203.

#### [day4#choosing-k] Which number of clusters does the silhouette choose?

*Choosing k (supplied)*

| Item | Value |
| --- | --- |
| k = 3 | 0.101 |
| k = 5 | 0.101 |
| k = 8 | 0.095 |
| k = 10 | 0.110 |
| k = 12 | 0.094 |

Mean silhouette, 1,000 complaints

It barely moves: complaints have no sharp borders. The silhouette advises; the number of clusters a person can read decides. The course takes five.

#### [day4#what-clusters-see] Do the five clusters follow the topic or the language?

*Five clusters, two explanations*

| Agreement of the clusters with | Adjusted Rand index |
| --- | --- |
| Routing labels (topic) | 0.005 |
| Guessed variety | 0.643 |

- 0 is chance agreement, 1 the same groups
- One cluster is all English, one all formal Arabic
- Three are mostly Gulf dialect
- Wording-based vectors see wording

> **What goes wrong.** A team names the clusters "topics" and publishes their sizes. They were counting languages.

#### [day4#campaign-cluster] The sample holds 27 messages of the Day 1 campaign. Where do they land?

*The campaign again*

**27 of 27** campaign messages in the sample fall in one Gulf sewage cluster, a quarter of it

**Cluster 3, nearest the centre:** يا جماعة ترى المجاري طافحة عند مدخل الحي والريحة وايد قوية. الشارع غرقان مويه …

#### [day4#check-clusters] Can a cluster's size be published as a topic count?

*Checkpoint*

**Question:** A colleague proposes a new quarterly figure: the share of complaints in each of the five clusters, named from their top terms. What is the main problem?

- A. Five is the wrong number of clusters
- B. The silhouette is too low; a higher one would make the figure valid
- C. A cluster has no definition or measured error, and here it tracks language and a campaign more than topic
- D. The sample of 1,000 is too small

#### [day4#lab-4-3] Structure in text

Lab 4.3 · 25 min

Cluster complaint embeddings, name five clusters from their terms and examples, and compare them with the codebook categories.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D4_3_clusters.ipynb)

- [ ] Vectors for a sample of complaints (5 min)
- [ ] k-means for several k (supplied) (4 min)
- [ ] Five clusters: terms and examples (7 min)
- [ ] Name them and compare with the categories (9 min)
- [ ] ✱ Stretch: Find the campaign: which cluster is it, and what would it do to a topic count?

### Session 4: Errors downstream

#### [day4#s4] Errors downstream

*Session 4*

- Compute a naive district rate from model labels
- Correct it with the gold set, stratified by language
- Report naive and corrected rates with intervals and a version record

Course map: Day 4 of 4, session 4 of 4

#### [day4#rectifier] A rectifier is the model's share minus the true share, measured on the gold set

*Measuring the error of a share*

| Guessed variety | Gold n | Model's share | True share | Rectifier |
| --- | --- | --- | --- | --- |
| Formal Arabic | 127 | 0.197 | 0.205 | −0.008 |
| Gulf dialect | 107 | 0.187 | 0.280 | −0.093 |
| English | 66 | 0.152 | 0.121 | +0.030 |

Corrected count = model's count − complaints × rectifier, summed over varieties.

#### [day4#correction-worked] How many complaints does the Gulf rectifier add for every 1,000?

*A worked example*

**Model's share** 0.187 of Gulf gold complaints → **True share** 0.280 by the gold label → **Rectifier** −0.093

Corrected count = model's count − complaints × rectifier. For 1,000 Gulf complaints: model's count + 1,000 × 0.093 = model's count + 93.

A district with many Gulf complaints gains most.

#### [day4#corrected-rates] The naive rate uses the model's count as it is. What does the correction change?

*Before and after*

| Per 10,000 residents | Gulf share | Naive | Corrected | 95% interval |
| --- | --- | --- | --- | --- |
| District D-05 | 56% | 46.5 | 56.4 | 49.6 to 63.7 |
| District D-09 | 55% | 38.5 | 47.9 | 41.4 to 54.9 |
| District D-12 | 48% | 39.0 | 47.2 | 41.1 to 53.7 |
| District D-08 | 18% | 21.5 | 22.7 | 17.2 to 27.0 |
| District D-06 | 13% | 23.8 | 23.8 | 18.2 to 28.1 |

#### [day4#against-truth] Is the corrected map closer to the truth?

*Only in a course: the truth*

**22.7 → 32.6** District D-05 minus District D-06, naive then corrected; the true gap is 31.9

- Average error per district: naive 2.6, corrected 2.6
- All 12 intervals contain the true rate
- The correction trades a hidden error for a visible uncertainty

#### [day4#campaign-rate] What would District D-05's rate be with every campaign message counted?

*One choice from Day 1*

| District D-05, per 10,000 | Naive | Corrected |
| --- | --- | --- |
| Campaign counted as one issue | 46.5 | 56.4 |
| Campaign's 582 messages counted | 98.6 | 113.2 |

Every choice from Day 1 reaches the published number: copies, the campaign rule, redaction, the variety guess.

#### [day4#four-counts] Four instruments counted the same complaints. Which one would you publish?

*The week in one table*

| Per 10,000 residents | District D-05 | District D-06 |
| --- | --- | --- |
| Starter word list (Day 2) | 23.1 | 26.7 |
| Grown word list (Day 2) | 61.7 | 32.5 |
| Prompted labeller's labels, naive | 46.5 | 23.8 |
| Prompted labeller's labels, corrected | 56.4 (49.6 to 63.7) | 23.8 (18.2 to 28.1) |

Only in a course do we know the truth: District D-05's true rate is 55.0. And only the last row says how far off it may be.

#### [day4#check-corrected] Why stratify the correction by variety?

*Checkpoint*

**Question:** One rectifier for all complaints (−0.030) raises every district's rate by about the same amount, 5.4 to 5.8 per 10,000. The stratified rectifiers raise District D-05 by 9.9 and District D-06 by 0.0. Which reason justifies stratifying?

- A. It always gives narrower intervals
- B. It uses more gold complaints
- C. It makes all districts' rates rise equally
- D. The model's error differs by variety and districts differ in their variety mix

#### [day4#capstone-choice] Choose the corpus you will defend

*Your capstone corpus*

- **Public libraries network.** Facilities feedback per branch, corrected, for the renovation budget. Six branches, 2,575 documents.
- **Social support office.** Late-payment enquiries per region and month, with intervals: national or regional?

Each has personal data to redact, a 200-document gold set with two coders, recorded runs and a brief. A public corpus needs the trainer's approval.

#### [day4#lab-4-4] Corrected rates

Lab 4.4 · 25 min

Correct model-label complaint rates with the human sample, compare naive and corrected rates by district with intervals, and choose the capstone corpus.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D4_4_corrected_rates.ipynb)

- [ ] Naive rates per district from model labels (5 min)
- [ ] The correction from the gold set, by language (6 min)
- [ ] Corrected rates per district (6 min)
- [ ] Bootstrap intervals (5 min)
- [ ] Choose the capstone corpus (3 min)
- [ ] ✱ Stretch: What does the campaign do to District D-05's rate, with and without it?

#### [day4#wrap-up] Three things to keep

*Day 4 · wrap-up*

- **Valid is not right.** A schema checks form; field-level precision and recall check truth.
- **A cluster is a lens.** It shows what the vectors see, here language and a campaign, not a category.
- **Correct, then compare.** A human sample turns a biased count into an estimate with an interval.

#### [day4#next] Capstone: a text measurement defended live

*Next*

Eight minutes to defend your pipeline, ten documents re-labelled live, then questions. Bring the corrected estimate, its interval and its version record.
