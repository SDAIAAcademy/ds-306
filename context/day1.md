---
course: "Text and Unstructured Data for Data Science"
code: "DS-306"
version: "2027.5.1"
deck: "day1"
day: 1
language: "en"
view: "trainee"
source: "https://sdaiaacademy.github.io/ds-306/slides/day1.html"
---

# Text and Unstructured Data for Data Science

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
