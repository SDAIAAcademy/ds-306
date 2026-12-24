---
course: "Text and Unstructured Data for Data Science"
code: "DS-306"
version: "2027.5.1"
scope: "course"
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-306/"
---

# Text and Unstructured Data for Data Science

Turn Arabic and English text into measurements you can defend: clean and redact a corpus, score word lists, sparse, embedding and prompted classifiers on one gold set, test a language model with minimal pairs and as an annotator, and correct the estimates its labels feed

Participants turn text into measurements they can defend. For a fictional government complaints centre (the case organisation) receiving complaints in Arabic and English, they normalise Arabic script and dialect spellings, redact personal data, count with word lists, build sparse and embedding-based classifiers, classify and extract fields with a prompted open-weight language model, and treat every model-made label as a measurement: agreement with a human gold set, behaviour on minimal pairs, gaps between dialects and the bias it carries into estimates. Gold sets, labelling guidelines and agreement are built in DS-311; run-to-run variation of a model is measured in DS-206.

- **Audience:** Practitioners. Analysts and data scientists who have completed the level 200 set or can show equivalent work: an analysis or model they built, validated and can explain.
- **Prerequisites:** DS-202 Data Acquisition, Preparation and Quality; DS-203 Exploratory Analysis and Visualisation; AE-201 Machine Learning Foundations and Model Evaluation; DS-311 Data Quality, Labelling and Pipelines for Analysis; DS-206 Analysis with AI Assistants: Delegate, Verify, Reproduce; Calls a web API from Python and parses JSON
- **Case study:** A fictional government complaints centre: The case organisation receives complaints about municipal services in Modern Standard Arabic, Gulf dialect and English. Participants work on 20,000 synthetic complaints from 12 districts, a 300-document gold set coded by two people, 500 inspection reports and the recorded runs of the prompted labeller, the centre's labelling instruction on an open-weight model: they clean and redact the corpus, compare three classifiers, measure the prompted labeller as an instrument and correct the district complaint rates its labels produce. All data are synthetic and written with a fixed seed; the recorded model runs are synthetic too.

## Outcomes

- LO1 (Applied): Prepare a bilingual corpus by normalising script, removing near-duplicates and redacting personal data, given 20,000 raw complaints with mixed scripts and embedded phone numbers
- LO2 (Applied): Implement word-list, sparse, embedding-based and prompted classifiers and score them by language on one held-out gold set, given a training pool and a fixed budget of model calls
- LO3 (Applied): Implement schema-constrained field extraction and measure field-level precision and recall, given 500 synthetic inspection reports with reference extractions
- LO4 (Applied): Compute a district complaint rate from model labels corrected with a human-labelled sample and compare it with the uncorrected rate, given model labels for all complaints and a 300-document human gold set with measured agreement
- LO5 (Performance): Evaluate a language model as an annotator from its agreement with people, minimal-pair tests and dialect gaps, and decide whether its labels can feed a downstream estimate, given recorded labels over the gold set and over perturbed texts
- LO6 (Performance): Design a text-measurement pipeline for a stakeholder question and defend each measurement choice, given a supplied corpus and a written brief

## Day 1: Text into clean data

Profile, normalise, deduplicate and redact 20,000 complaints before any model reads them

#### [day1#title] Text into clean data

*SDAIA Academy · Text and Unstructured Data for Data Science*

Day 1: Profile, normalise, deduplicate and redact 20,000 complaints before any model reads them

Data Science Track · 4 teaching days + capstone day · 4 sessions · 4 labs · DS-306

#### [day1#agenda] Text into clean data

*Today*

- **Session 1 · Text as a data source**: Who writes to the centre, through which channel and in which language: a profile before any model
- **Session 2 · Preparing Arabic text**: Script variants, marks, digits and dialect spellings, and what each normalisation rule costs
- **Session 3 · Near-duplicates**: Shingles, Jaccard similarity and MinHash, and a keep rule that the count can defend
- **Session 4 · Redacting personal data**: Personal data in free text: patterns, cue words and a miss rate measured on an audited sample

#### [day1#course-map] The course at a glance

*Text and Unstructured Data for Data Science*

#### [day1#course-assumes] Four ideas this course uses from the first day

*Refresher*

- A codebook is the written rules that say which category a text belongs to.
- A classifier gives each text one category. Training examples teach it; a separate test set scores it.
- An open-weight model is a language model that anyone can download and run.
- An interval is the range of values the data allow. A small sample gives a wide one.

More depth: DS-311, AE-201, DS-201.

#### [day1#the-case] A fictional government complaints centre wants numbers it can defend

*The case for the week*

- **20,000 complaints**, the corpus (the texts we measure): 12 districts, formal Arabic (Modern Standard Arabic), Gulf dialect and English
- **The prompted labeller**: the centre's labelling prompt on an open-weight model
- **500 inspection reports**, turned into a table
- By Day 4: sewage complaints per 10,000 residents, by district

- **The people.** The centre director; the head of complaint intake, who owns the codebook; the data protection officer. You are the junior data scientist.

> **All synthetic.** Every complaint, name, number and recorded model run is generated with a fixed seed.

### Session 1: Text as a data source

#### [day1#s1] Text as a data source

*Session 1*

- Describe how a complaint corpus samples the people affected
- Profile a corpus by language, length and channel
- Measure the exact duplicate rate and say what it does to a count

Course map: Day 1 of 4, session 1 of 4

#### [day1#who-writes] Whose voice is in 20,000 complaints?

*A corpus is a sample*

- **Who writes.** Residents with the app, time and confidence. A street with older residents may suffer more and write less.
- **How they write.** The channel shapes the text: a call-centre transcript, a form field, a social post, an email pasted from a PDF.
- **What it can answer.** "What do complaints say?" directly. "Where are services worst?" only with a check against something else, such as inspections.

> **What goes wrong.** A rate of complaints is read as a rate of problems. It is a rate of people who wrote.

#### [day1#three-units] Message, complaint and issue are three different units

*What is one row?*

| Unit | What it is | Counted when you ask |
| --- | --- | --- |
| **Message** | One row as stored, copies included | How much work arrived at intake? |
| **Complaint** | One citizen's report of one problem, copies removed | How many residents complained? |
| **Issue** | One problem in the world, however many reported it | How many problems need a crew? |

Residents send 600 messages about one overflowing sewer. That is 600 messages, about 600 complaints and one issue.

#### [day1#channels] Five channels deliver the corpus, and each leaves its mark on the text

*Channels*

| Item | Value |
| --- | --- |
| Web form | 30.9% |
| App | 27.1% |
| Call centre | 23.5% |
| Social media | 9.7% |
| Email | 8.8% |

Call-centre transcripts carry more Gulf dialect; app text arrives with a Persian keyboard layout; emails carry letters pasted from PDF files.

#### [day1#form-field] The form records a language for every complaint. How often does the text disagree?

*The language field*

**8.8%** of complaints: the form field contradicts the script of the text

| Channel | Field contradicts the text |
| --- | --- |
| App | 25.1% |
| Social media | 4.8% |
| Web form | 2.7% |
| Call centre | 2.0% |
| Email | 1.8% |

> **What goes wrong.** A dashboard counts "English complaints" from the field, and more than half of the app's are Arabic. The field is metadata: data about the text, with errors of its own.

#### [day1#profile-first] Start with a profile: one table that describes the corpus

*Before any model*

1. **Count** Rows, dates, channels, districts
2. **Language** From the text, compared with the fields
3. **Length** By language and channel
4. **Copies** Exact first, near next

The profile is saved as a file and opens the cleaning report: anyone who reruns the script can compare their numbers with it.

#### [day1#lengths] How long is a complaint?

*Length*

| Script, web form | Median characters | Median words |
| --- | --- | --- |
| Arabic | 127 | 22 |
| English | 164 | 29 |
| Mixed | 99 | 14 |

- Length differs by language, hardly by channel
- Models count tokens, pieces of words, and split Arabic into more of them per word. Day 3's cost depends on that

#### [day1#exact-copies] How many messages arrive twice, word for word?

*Exact copies*

**3.2%** one message in thirty: 639 exact copies after whitespace is collapsed

- Most copies arrive through the app (4.7%) and the web form (4.0%): a second press of "send"
- Copies inflate every count by district
- A copy in the training data and its twin in the test data flatter every score

#### [day1#check-form-field] Which split of the corpus by language can you defend?

*Checkpoint*

**Question:** The head of complaint intake needs the complaints split into Arabic and English for two review teams. The form records a language for every complaint. What do you use?

- A. The form's language field, since every row has one
- B. The channel, since the call centre serves Arabic speakers
- C. The script of the text itself, checked against the form field on a sample
- D. A person reading every complaint and tagging it

#### [day1#lab-1-1] Profile the corpus

Lab 1.1 · 25 min

Profile the corpus by language, length, channel and duplicate rate, and test the form's language field against the text itself.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D1_1_profile.ipynb)

- [ ] Load the complaints and count what arrived (4 min)
- [ ] Language from the script against the form field (6 min)
- [ ] Length by language and channel (5 min)
- [ ] The exact duplicate rate (5 min)
- [ ] The profile table, saved for the report (5 min)
- [ ] ✱ Stretch: Complaints per week and channel: find the week that does not look like the others

### Session 2: Preparing Arabic text

#### [day1#s2] Preparing Arabic text

*Session 2*

- Identify the script variants in an Arabic corpus
- Write a normalisation function in named layers
- Measure the vocabulary change of each layer and name what it merges

Course map: Day 1 of 4, session 2 of 4

#### [day1#recap-encodings-keys] People and tools write the same Arabic word in different ways

*One word, two spellings*

- **The problem.** To a program, الحديقة and الحديقه are two words. The vocabulary, the list of distinct words in the corpus, grows with every variant.
- **The step.** Normalisation rewrites all the variants in one agreed form, by written rules, before anything is counted.

> **Recap.** Repair text decoded with the wrong character table first, and keep the raw text beside the result.

More depth: FN-101, FN-104.

#### [day1#same-word-many-codes] "ﺕحﻱة" came from a PDF. Why does a search for "تحية" miss it?

*What a computer sees*

```python
# file: lab 1.2
"تحية"  →  U+062A U+062D U+064A U+0629
"ﺕحﻱة"  →  U+FE95 U+062D U+FEF1 U+0629
```

- To a classifier, they are two unrelated words
- Presentation forms are the letter shapes a PDF stores. NFKC, a standard Unicode rule, folds them back into letters

```python
# file: lab 1.2
unicodedata.normalize("NFKC", "ﺕحﻱة") == "تحية"   # True
```

#### [day1#variants-found] Every Arabic complaint carries at least one spelling choice

*Variants in the corpus*

| Variant | Arabic complaints with it | Where it comes from |
| --- | --- | --- |
| Teh marbuta (ة) | 89.8% | Spelling, written either ة or ه |
| Hamza on alef (أ إ آ) | 69.3% | Spelling, often typed without hamza |
| Alef maqsura (ى) | 43.8% | Spelling, often confused with ي |
| Arabic-Indic digits (٢٣) | 29.2% | Keyboard |
| Diacritics (مِياه) | 14.8% | Emphasis or habit |
| Tatweel (ـ) | 9.8% | Stretching a word for emphasis |
| Persian yeh or kaf | 6.5% | Keyboard layout, mostly the app |
| Presentation forms | 2.8% | Pasted from PDF files, the email channel |

#### [day1#layers] Write normalisation as layers you can switch on and measure one by one

*One function, named layers*

| Layer | Rule |
| --- | --- |
| `unicode` | NFKC: presentation forms to letters |
| `persian` | ی to ي, ک to ك |
| `marks` | Remove diacritics and tatweel |
| `alef` | أ إ آ ٱ to ا |
| `yeh_teh` | ى to ي, ة to ه |
| `digits` | Arabic-Indic and Persian digits to 0 to 9 |

CAMeL Tools has functions for several of these. The course uses its own rules: version 1.6 installs a deep learning framework that these labs do not need.

#### [day1#vocab-drop] Which layer removes the most distinct words?

*Vocabulary, layer by layer*

| Item | Value |
| --- | --- |
| unicode | −2,935 |
| persian | −346 |
| marks | −2,488 |
| alef | −32 |
| yeh_teh | −68 |
| digits | −1,027 |

Three layers do almost all the work. Distinct words in the Arabic complaints: 14,166 raw, 7,270 after all six.

#### [day1#rules-cost] A rule removes noise and, sometimes, a difference that mattered

*Every rule is a decision*

- **ة to ه** merges مرة ("once") with مره, Gulf for "very"
- 53 normalised words in this corpus came from both a final ة and a final ه
- **Digits** merge ٢٣ and 23, which is right for counting streets
- **Marks** remove emphasis the writer chose

- **The habit.** Keep the raw text in its own column. Name each layer. Rerun with a layer off when a result surprises you.

> **What goes wrong.** Normalised text overwrites the raw text, and a wrong rule cannot be undone.

#### [day1#dialect-spellings] Dialect spellings are normalised as spellings, not translated into formal Arabic

*Gulf dialect*

| Written | Normalised to | Meaning |
| --- | --- | --- |
| اللحين, الحينه | الحين | now |
| ماحد | محد | nobody |
| شنو, ويش | وش | what |
| واااايد | وايد | a lot (letters repeated three times or more) |

Letters were stretched in 534 complaints. The lab's code took the vocabulary only from 7,270 to 7,262. It leaves digits alone, because 111 is a number.

> **Why not translate?** وايد is not an error. Turning Gulf text into formal Arabic hides the variety that Day 3 measures.

#### [day1#check-normalise] Which normalisation choice keeps the evidence?

*Checkpoint*

**Question:** A colleague's script applies NFKC, removes marks, maps ة to ه and writes the result over the `text` column. A reviewer asks how many complaints had presentation forms. What should the script have done?

- A. Written the normalised text to a new column and kept the raw text
- B. Applied NFKC only and skipped the other rules
- C. Logged the rules it applied in a comment
- D. Applied the rules in the reverse order

#### [day1#lab-1-2] Normalise Arabic text

Lab 1.2 · 25 min

Normalise letter variants and diacritics in named layers, measure the vocabulary change of each, and apply the course's Gulf spelling rules.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D1_2_normalise.ipynb)

- [ ] Find the variants: forms, marks, letters, digits (5 min)
- [ ] Write normalise() in layers (8 min)
- [ ] The vocabulary change of each layer (7 min)
- [ ] Gulf spellings from the supplied map (5 min)
- [ ] ✱ Stretch: Find two different words that one rule merges into one

### Session 3: Near-duplicates

#### [day1#s3] Near-duplicates

*Session 3*

- Compute the Jaccard similarity of two texts from character shingles
- Find near-duplicate candidates with MinHash and banding
- Write a keep rule that separates resubmissions from a campaign

Course map: Day 1 of 4, session 3 of 4

#### [day1#three-kinds] Near-duplicates, texts that differ by a few words, come in different kinds

*Almost the same text*

- **Exact copy.** The same text twice within days. One citizen pressed send twice. **Keep the first.**
- **Resubmission.** The same complaint with a sentence added: "this is my second report". **One citizen, one complaint: keep the first, note the repeat.**
- **Campaign.** Many residents paste one message and change a few words. **Many complaints, one issue: keep all, flag them.**

#### [day1#shingles] Shingles turn a text into a set of overlapping five-character pieces

*Comparing texts*

`المجا` `لمجار` `مجاري` `جاري ` `اري ط` `ري طا` `ي طاف` ` طافح`

- Normalise first, so spelling variants share shingles
- Mask long numbers: two copies with different phone numbers should still match
- Keep short numbers: Street 12 and Street 46 are different places

#### [day1#jaccard] Jaccard similarity is the shared shingles over all the shingles of the two texts

*One number for overlap*

**|A ∩ B| / |A ∪ B|** 1 for identical sets, 0 for nothing shared

- Two campaign messages in different words: **0.21**
- Two unrelated complaints: **0.03**
- A resubmission and its original: usually above **0.7**

> **Same issue, different words.** Jaccard finds copied wording, not the same problem described twice. The campaign is found as several groups, not as one.

#### [day1#minhash] MinHash finds likely pairs without comparing every pair

*Fast candidates*

All pairs of 20,000 complaints: about 200 million comparisons.

1. **Signature** 64 numbers computed from each complaint's shingles
2. **Agreement** The share of equal positions estimates Jaccard
3. **Bands** 16 bands of 4: equal in one band makes a candidate
4. **Confirm** The true Jaccard on candidates only

The bands leave about 579,000 candidates.

#### [day1#blocking] Two complaints say "The street lights on Street 12 are off". Is one a copy?

*Two messages, one sentence*

- Text alone cannot say: many residents write this independently
- **Blocking**: only complaints from the same district can pair
- **Window**: confirm a pair only within 21 days
- **Threshold**: Jaccard of 0.7 or more

| Step | Pairs |
| --- | --- |
| Candidates from the bands, same district | 102,421 |
| Confirmed | 10,976 |

#### [day1#keep-rule] Confirmed pairs chain into groups, and the size of the group decides

*The keep rule*

| Group | Rule | Messages |
| --- | --- | --- |
| Fewer than 20 members | Keep the earliest; the others are copies | 998 removed |
| 20 members or more | Keep all, flag `campaign` | 582 flagged |

All 582 are from District D-05, sent in ten days of June, about one sewer on Street 12.

#### [day1#threshold-tradeoff] What changes when the threshold goes from 0.6 to 0.8?

*The threshold, tested*

| Jaccard threshold | Messages removed | Of them, true copies | True copies found |
| --- | --- | --- | --- |
| 0.6 | 1,256 | 839 | 91% |
| 0.7 | 998 | 810 | 88% |
| 0.8 | 796 | 627 | 68% |

A higher threshold drops fewer real complaints and misses more copies. Synthetic data has an answer key (924 true copies); real data has a sample you read.

#### [day1#check-near-dups] What do you do with 582 near-identical messages?

*Checkpoint*

**Question:** The keep rule finds 582 near-identical messages from one district in ten days, all about one sewer. The centre director asks for the number of sewage complaints per district. What does the cleaning script do with them?

- A. Keep the earliest message and drop the other 581
- B. Drop all 582 as an organised campaign
- C. Keep all 582 with no flag, since they are complaints
- D. Keep all 582, flag them, and report the count with and without the campaign

#### [day1#lab-1-3] Find near-duplicates

Lab 1.3 · 25 min

Find near-duplicate complaints with character shingles and MinHash, group them, and decide which to keep and which to flag as a campaign.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D1_3_near_duplicates.ipynb)

- [ ] Shingles and Jaccard on two complaints (5 min)
- [ ] MinHash signatures for the corpus (7 min)
- [ ] Bands: candidate pairs, then the true similarity (6 min)
- [ ] Groups and the keep rule (7 min)
- [ ] ✱ Stretch: Count the campaign as one issue: which district's count changes most?

### Session 4: Redacting personal data

#### [day1#s4] Redacting personal data

*Session 4*

- Explain why identifiers are removed before text reaches a hosted model
- Write patterns for phone and identity numbers in both digit systems
- Measure a redaction miss rate by type and language on an audited sample

Course map: Day 1 of 4, session 4 of 4

#### [day1#redact-before] Redaction: personal details are masked before text goes to a model

*Before any model*

- The Data Classification Policy has four levels: Top Secret, Secret, Restricted, Public
- The Generative AI Guideline for Government asks employees not to enter data classified Restricted or higher into these tools, and limits their use to data classified Public
- Complaints with names and numbers are not Public

- **At the complaints centre.** The data protection officer classifies redacted text again. Text that stays above Public goes to a locally served model (llama.cpp, Ollama), never to a free hosted one.

#### [day1#what-is-there] A person marked 339 personal values in 500 complaints

*The audited sample*

| Item | Value |
| --- | --- |
| Phone numbers | 160 |
| Names | 122 |
| Identity numbers | 38 |
| Emails | 19 |

The marking is the reference. Without it, a redaction can only report what it found, never what it missed.

#### [day1#naive-pattern] How many phone numbers does "05 and eight digits" miss?

*A first pattern*

A pattern (a regular expression) describes the shape of a text: `05\d{8}`

**80.6%** of marked phone numbers missed

- ٠٥٥ ٩٥٠ ٨٤١٤: Arabic-Indic digits, with spaces
- `+966 59 158 0751`: international form
- `059-386-9528`: dashes

#### [day1#one-pattern] One pattern covers both digit systems, the country code and the separators

*A better pattern*

```python
# file: redact.py
D = "[0-9٠-٩]"
PHONE = rf"(?:\+?(?:966|٩٦٦)[\s\-]?|[0٠])?[5٥]{D}(?:[\s\-]?{D}){{7}}(?!{D})"
ID    = rf"(?<!{D})[12١٢]{D}{{9}}(?!{D})"
EMAIL = r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"
```

- The digit class keeps the citizen's text as written: no translation before masking
- Phones first, then emails, then identity numbers

#### [day1#names-cues] A name has no fixed shape. How can a pattern find one?

*Names*

| Cue word | Example after masking |
| --- | --- |
| اسمي | اسمي [NAME]، جوالي [PHONE] |
| معك, انا | معك [NAME]. |
| My name is, Regards, | My name is [NAME]. Call me on [PHONE]. |
| *No cue* | *Fulanv Al-Fulansi, phone [PHONE]* |

> **What goes wrong.** A name written with no cue word passes untouched. Patterns reach their limit here.

#### [day1#miss-rate] The miss rate is the share of marked values that are still readable

*What is left*

| Type | Missed |
| --- | --- |
| Phone numbers | 0 of 160 |
| Identity numbers | 0 of 38 |
| Emails | 0 of 19 |
| Names | 26 of 122 (21.3%) |

- All types together: 7.7% missed
- Arabic-script complaints 5.7%, English 15.1%
- The interval on 26 of 122 runs from about 15% to 29%

#### [day1#zero-matches] Zero matches is a statement about the pattern, not about the text

*The rule of the session*

1. **Sample** Draw complaints at random
2. **Mark** A person marks every personal value
3. **Redact** Run the script on the sample
4. **Count misses** By type and language, with an interval

The profile report carries the miss rate next to the profile.

#### [day1#check-redaction] What does the data protection officer need to approve the redaction?

*Checkpoint*

**Question:** Your script masked 7,400 values in the corpus. The data protection officer must decide whether the redacted text may leave the centre's servers. Which number answers her?

- A. The 7,400 values the script masked
- B. The share of values a person marked in a random sample that the script left readable
- C. The time the script takes on the whole corpus
- D. The six test numbers that all passed

#### [day1#lab-1-4] Redact and measure misses

Lab 1.4 · 25 min

Mask phone numbers, identity numbers, emails and names, measure the misses on 500 audited complaints, and write the profile report.

[Open in Colab](https://colab.research.google.com/github/SDAIAAcademy/ds-306/blob/main/labs/D1_4_redaction.ipynb)

- [ ] Read what leaks in the audited sample (4 min)
- [ ] Phone numbers in every format (7 min)
- [ ] Identity numbers and emails (4 min)
- [ ] Names after cue words (5 min)
- [ ] The miss rate and the profile report (5 min)
- [ ] ✱ Stretch: Names with no cue word: how many are there, and what would catch them?

#### [day1#wrap-up] Three things to keep

*Day 1 · wrap-up*

- **Profile first.** Language from the text, not the form; copies counted; the profile saved as a file.
- **Rules are decisions.** Each normalisation layer and each keep rule has a name, a number and a reason. The raw text stays.
- **Measure misses.** A redaction is reported with its miss rate on a human-marked sample, by type and language.

#### [day1#next] Day 2: From word lists to learned classifiers

*Next*

Read the codebook in labs/data/codebook.md tonight. Write five words you would use to find water and sewage complaints, in Arabic and in English.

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

## Capstone: Capstone: a text measurement defended live

Each participant defends a text-measurement pipeline in eight minutes, then re-labels ten documents chosen by the assessor and answers questions

#### [capstone#title] Capstone: a text measurement defended live

*SDAIA Academy · Text and Unstructured Data for Data Science*

Capstone: Each participant defends a text-measurement pipeline in eight minutes, then re-labels ten documents chosen by the assessor and answers questions

Data Science Track · 4 teaching days + capstone day · 8 min talk and demo · 7 min Q&A · DS-306

#### [capstone#agenda] How the defences run

*Capstone*

- **Expectations and final prep**: the rubric, what full marks look like, a last rehearsal
- **Defences**: eight minutes each, then seven minutes of live labelling and questions
- **Review and closing**: peer feedback, the trainer's review, what next

#### [capstone#the-task] One question, one corpus, one corrected number you can defend

*The task*

- The director's question from your brief, in one sentence
- The corpus prepared and redacted, with its miss rate
- A gold set with agreement, and a model scored on it
- Fields extracted and validated per field
- The corrected estimate with its interval
- The reliability memo and the version record

- **Corpora.** A public libraries network or a social support office (synthetic, in `labs/data/capstone/`), or a public corpus the trainer approved. Extraction uses the course's 500 inspection reports unless your corpus has its own fields.

#### [capstone#rubric] The rubric

*How the project is scored*

| Item | Value |
| --- | --- |
| Preparation and redaction | 25 |
| Gold set and agreement | 20 |
| Models and extraction | 20 |
| Reliability memo | 25 |
| Reproducibility | 10 |

> **Every claim carries a number from a run.** A claim without one is a plan, not a result.

#### [capstone#full-marks] Each criterion has one thing that separates a pass from full marks

*What full marks look like*

| Criterion | Full marks |
| --- | --- |
| Preparation and redaction | A near-duplicate rule justified by a threshold table; a redaction miss rate with its interval |
| Gold set and agreement | Kappa by group, and the disagreements read and explained |
| Models and extraction | Two methods compared on the same gold set, paired; precision and recall per field |
| Reliability memo | Criteria set before the results; separate answers for per-document and aggregate use |
| Reproducibility | Lock file, prompts, saved outputs and a version record for every label set |

#### [capstone#format] Eight minutes to defend, seven to label live and answer

*Format*

- **1 · The question.** Who asked, what decision it feeds. One slide.
- **2 · The pipeline.** Each measurement choice with the number that justified it.
- **3 · The estimate.** Naive and corrected, the interval, the limits, the memo's decision.

> **Then live.** The assessor picks ten documents; you label them from your codebook and explain any disagreement with your gold set.

#### [capstone#live-labelling] The ten documents test the codebook, not your memory

*The seven minutes after the talk*

1. **1 · Ten documents** The assessor picks them from your corpus, some from your gold set
2. **2 · Label** From your codebook, aloud, about two minutes
3. **3 · Explain** Where you differ from your gold label, say why

> **Assessor.** Pick at least two documents with two problems and one in each language variety.

#### [capstone#running-order] Who defends when

*Running order*

| # | Participant | Corpus and question |
| --- | --- | --- |
| 1 |  |  |
| 2 |  |  |
| 3 |  |  |
| 4 |  |  |
| 5 |  |  |
| 6 |  |  |
| 7 |  |  |
| 8 |  |  |

#### [capstone#final-prep] Final prep · 20 minutes

*Before the first defence*

Rehearse once against the clock, check the repository link opens, keep your codebook at hand.

#### [capstone#now-presenting] Defence

*Now defending*

##### Ten documents and questions

#### [capstone#review] What the defences showed

*Trainer review*

- **Strongest patterns.** What several projects got right.
- **Common gaps.** What most projects would fix next.
- **One surprise.** Something nobody expected.

#### [capstone#what-next] Keep going

*After the course*

- **The follow-up task:** audit one labelling process, at your own organisation or in a published source, with the course's checks, due in four weeks (labs/followup/)
- **Your project stays yours:** keep it reproducible and add the next improvement you named today
- **Next Academy course:** DS-309, privacy, fairness and documentation: what to do about a model that serves one group less well

#### [capstone#thanks] Thank you

*SDAIA Academy*

Text and Unstructured Data for Data Science
