# Answer key for trainers

The numbers the solution notebooks print on the full data with the stand-in (no model key), as quoted in the
decks. Quick mode (`COMPLAINTS_QUICK=1`) samples and prints different numbers. With a working key, Labs 2.3, 3.1 (task
2), 4.1 and 4.3 call a model and their numbers will differ; every other lab reads recorded files and reproduces
exactly.

## Planted problems

What the data were built to contain, so that each lab has something to find. All of it is synthetic
(`prepare_data.py`, seed 306); `truth/complaints_truth.csv.gz` holds the hidden category, variety and kind of every
complaint.

| Where | Planted problem | Found in |
|---|---|---|
| complaints | The form's language field contradicts the text on 8.8% of complaints, 25.1% of app complaints | Lab 1.1 |
| complaints | Persian letter forms, diacritics, tatweel, Arabic-Indic digits, repeated letters, Gulf spellings | Lab 1.2 |
| complaints | 555 exact copies, 369 resubmissions with small edits, and a campaign of 600 near-identical sewage messages in District D-05, 3 to 12 June 2026 | Lab 1.3 |
| complaints | Phone and identity numbers in both digit systems, with spaces and dashes; names written in running text | Lab 1.4 |
| gold set | A quarter of complaints are ambiguous (two problems): a second sentence about water makes a word list raise a false alarm | Lab 2.1 |
| pool | 12% of routing labels are wrong, most of them to a neighbouring category | Lab 2.2 |
| recorded runs | The prompted labeller is less accurate on Gulf dialect, varies between runs, and moves with the wording of the prompt | Labs 3.1, 3.3, 3.4 |
| minimal pairs | The prompted labeller changes its label when a formal complaint is rewritten in Gulf spelling and, towards staff service, when "urgent" is added; district names and digits stay near its run-to-run baseline | Lab 3.2 |
| recorded runs | Gulf sewage complaints about a flooded street read as roads | Lab 3.3 |
| extraction run | Invented deadlines (27% of reports without one), day and month swapped in dd/mm dates, "no risk" read as a risk, pothole and pavement confused, medium read as low in Arabic, district left empty for some spellings | Labs 4.1, 4.2 |
| all complaints | Sewage under-counted where Gulf dialect is common; the campaign inflates District D-05 | Lab 4.4 |

## Expected numbers

**Day 1**
- Lab 1.1: channels web 30.9%, app 27.1%, call centre 23.5%, social 9.7%, email 8.8%; language field wrong on
  1,752 complaints (8.8%); median length Arabic 126 characters, English 164.
- Lab 1.2: distinct tokens 14,166 raw, 7,270 normalised, 7,206 after `U.dialect()`. The function also
  collapses repeated digits (111 becomes 1); with digits left alone the count is 7,262. Of the 872 complaints with a
  character repeated three times or more, 534 have a stretched letter.
- Lab 1.3: exact copies 639 (more than the 555 planted: short template complaints sometimes coincide); 102,421 candidate pairs, 10,976 confirmed at Jaccard 0.7; 998 messages removed, 582
  kept and flagged as the campaign. Threshold table (21-day window, 924 true copies): 0.6 removes 1,256 (839 true),
  0.7 removes 998 (810), 0.8 removes 796 (627).
- Lab 1.4: 339 marked values in the audit sample; the naive pattern misses 80.6% of phone numbers; after redaction
  7.7% of values are missed, all names (26 of 122, about 15% to 29%).

**Day 2**
- Lab 2.1: gold water share 64 of 300 (21.3%, 0.171 to 0.263); gold coders kappa 0.829 (supplied). Starter list
  precision 0.762, recall 0.500 (formal Arabic 0.774 and 1.000, English 0.727 and 1.000, Gulf 0 of 32 flagged);
  10 false alarms (6 with a second sentence about water, 4 with "دورات المياه"), 32 misses, all Gulf; 70 of 105
  negated sentences flagged. Grown list (10 words added from the pool) precision 0.831, recall 1.000, Gulf 0.914 and
  1.000; 105 of 105 negated sentences flagged. Share flagged on gold: starter 0.140, grown 0.257. Per 10,000
  residents: District D-05 23.1 starter, 61.7 grown; District D-06 26.7 and 32.5. Stretch: the negation rule leaves 2 of 105.
- Lab 2.2: accuracy 0.930 [0.900, 0.957], macro F1 0.917.
- Lab 2.3 (stand-in vectors): accuracy 0.893 [0.860, 0.927], 25 requests.
- Lab 2.4: paired difference +0.037 [0.000, +0.073]; interval width unpaired 0.090, paired 0.073.

**Day 3**
- Lab 3.1: accuracy 0.810 [0.763, 0.853]; formal Arabic 0.868, Gulf 0.733, English 0.848; USD 0.027 per 1,000 on
  the paid endpoint.
- Lab 3.2: the prompted labeller's baseline (same text twice, temperature 0) 9 of 472, 1.9% [1.0%, 3.6%]. Sparse invariance:
  district name 3 of 300 (1.0%), digits 0 of 142, variety pair 0 of 136. Invariance of the prompted labeller: district name 5 of 300
  (1.7%), digits 6 of 142 (4.2%), variety pair 38 of 136 (27.9% [21.1%, 36.0%]). Directional: negated mention,
  sparse label 0 of 105 but water probability up by more than 0.10 in 22 (21.0%), the prompted labeller 4 of 105 (3.8%) moved to
  water; urgent cue, sparse 0 of 300, the prompted labeller 21 of 300 (7.0%), 15 of them to staff service.
- Lab 3.3: gap +0.135 [+0.025, +0.236]; 9 of 32 Gulf sewage complaints labelled roads; variety guess agrees on 95.7%;
  expected sewage recall from 0.752 (District D-05) to 0.910 (District D-06).
- Lab 3.4: the prompted labeller fails on Gulf (shortfall 0.187), on the gap (0.135), on two minimal-pair tests (variety pair
  0.279, urgent cue 0.070) and on the supplied stability (80.3% of complaints with three agreeing runs).

**Day 4**
- Lab 4.1: 47 of 177 reports without a deadline got one (26.6%); the grounding rule catches all 47; all six fields
  right in 8 of the 12 reports.
- Lab 4.2: pooled 94.0%; deadline precision 0.870 [0.834, 0.903], recall 0.972; hazard 0.908; district recall
  0.942; 17 swapped dates, all in dd/mm/yyyy.
- Lab 4.3 (stand-in vectors): silhouette about 0.10 for every k (best k = 10, 0.110); adjusted Rand 0.005 with the
  routing labels and 0.643 with the variety; all 27 campaign messages of the sample in one cluster.
- Lab 4.4: rectifiers formal Arabic −0.008, Gulf −0.093, English +0.030; District D-05 46.5 naive, 56.4 corrected
  [49.6, 63.7], 55.0 true; District D-05 minus District D-06 22.7 naive, 32.6 corrected, 31.9 true; all 12 intervals cover
  the true rate; with the campaign counted, District D-05's naive rate is 98.6.

**Pre-work**: the keyword list scores 0.857 on the gold set, macro F1 0.827. It was written after reading the
templates of a synthetic corpus, so it is a strong baseline here; say so if participants ask why it beats the prompted labeller.
