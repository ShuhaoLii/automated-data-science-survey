# Selection and coding protocol

This file describes how the records in `data/` were selected and coded. Section numbers refer to the survey.

## Scope

The review covers three kinds of literature (Section 2.3):

| Layer | Role in `papers.csv` | What it contains |
| --- | --- | --- |
| A | `method`, `survey` | Studies that automate substantive decisions in data analysis, model or pipeline construction, or data-driven experimentation, and surveys of such automation |
| B | `background` | Work that defines the estimation targets and validation requirements of each problem family |
| C | `resource` | Evaluation research that supplies benchmarks, platforms, and protocols |

The scope emphasizes tabular, temporal, and spatio-temporal data, together with general-purpose automation evaluated across modalities. Coverage of method studies starts in 2013 for classical AutoML, in 2015 for automated analysis and visualization, and in 2023 for language-model agents. Earlier landmark work is cited as background or recorded as an excluded candidate with code E8. Related versions of one study count as one record. The literature cutoff is October 2026.

## Updates after the cutoff

The survey reflects the records with `added = survey`, frozen in the release tagged for the paper. The repository keeps adding relevant work after the cutoff under the same coding rules. Such records carry the date they were added, are marked on the website, and do not change any count or claim in the survey.

## Screening of method candidates

Each layer A candidate receives a decision and, when excluded, one exclusion code.

| Code | Reason |
| --- | --- |
| E1 | No automation or insufficient automation |
| E2 | No explicit data science task |
| E3 | System demonstration without a method contribution |
| E4 | Duplicate version of the same study |
| E5 | Full text unavailable |
| E6 | Adjacent field excluded by scope |
| E7 | Preprint below the quality threshold |
| E8 | Earlier than the coverage start of its line |
| E9 | Contribution specific to vision or natural language modeling |

Excluded candidates stay in `papers.csv` with `status = excluded` and the code in `exclusion`.

## Coding of records

**Problem family.** Families are defined by the nature of the estimation target θ (Section 3.1). A record is assigned to the family of its primary output target; further evaluated targets are listed as secondary families. Supervision and pipeline stage do not define a family. Boundary cases follow Section 3.9: for example, filling specified positions of observed data is completion even when the model is generative, and entity resolution over existing records is structure discovery while matching unseen pairs is prediction.

**Line.** `classical` for classical task-specific automation (Section 4), `agent` for agent-based automation (Section 5), and `hybrid` for language models used inside a classical optimization loop (Section 8.1). The line describes how the system searches, not the family it serves.

**Mechanism.** One primary mechanism per method paper, using the ten mechanisms of Sections 4.1 to 4.5 and 5.1 to 5.5. Many systems combine several mechanisms; the primary mechanism is the one that carries the main contribution. Search strategies such as greedy, tree, or evolutionary search are not mechanisms on their own, and human involvement is a cross-cutting property, not an eleventh mechanism.

**Task attributes.** The seven attributes of Section 3.1 are coded per task and evaluation setting, not per family or per paper. This release gives the mechanism-level reading of Table 5 in `data/vocab/mechanisms.csv` (`R` means the attribute must be favorable, `H` means the mechanism is designed to handle it when unfavorable).

**Modality.** The data modality of the primary evaluation.

**Summary.** One sentence that states what the method automates and how, written from the coded record.

## Result records

`data/results.csv` holds the comparisons discussed in Section 6.2. They follow the comparison protocol of Section 6.1:

- The unit is a method result on a concrete task, recorded with method, comparator, source, and location in the source.
- Metrics keep their definitions, units, direction, and aggregation. Absolute scores, relative gains, ranks, counts, and operating points are distinct result types (`result_type`).
- Execution success, task quality, and research outputs are separate evaluation levels (`evaluation_level`).
- The budget limit and the reported consumption are kept in their original units; a missing comparator value is never imputed.
- A result without costs can support a quality comparison but not an efficiency claim. Results are not pooled or ranked across rows.

## Field reference

`data/papers.csv`

| Field | Meaning |
| --- | --- |
| `citekey` | Key in the survey bibliography |
| `role` | `method`, `survey`, `resource`, or `background` |
| `status` | `included` or `excluded` |
| `exclusion` | Exclusion code for excluded candidates |
| `name` | Short system or study name |
| `title`, `authors`, `year`, `venue` | Bibliographic metadata; authors are separated by semicolons |
| `doi`, `arxiv`, `url` | Identifiers; links use the DOI first, then the publisher or proceedings page in `url`, then arXiv |
| `code` | Official code or data repository, when the source names one |
| `line` | `classical`, `agent`, or `hybrid` (methods only) |
| `mechanism` | Section id of the primary mechanism, for example `4.3` (methods only) |
| `family` | Primary problem family |
| `family_secondary` | Further families, separated by semicolons |
| `modality` | Data modality of the primary evaluation |
| `summary` | One-sentence description |
| `in_paper` | Whether the survey cites the record |
| `paper_sections` | Sections that cite the record |
| `added` | `survey` for records in the survey corpus; the date a record was added for work added after the cutoff |

`data/results.csv`

| Field | Meaning |
| --- | --- |
| `result_id` | Stable identifier |
| `family` | Problem family of the evaluated target |
| `source` | Citekey of the paper that reports the result |
| `method`, `method_value` | Evaluated method and its reported value |
| `comparator`, `comparator_value` | Comparator and its value, empty when the source reports none |
| `metric`, `direction` | Metric as defined in the source and whether higher or lower is better |
| `setting` | Datasets, splits, and conditions |
| `budget`, `cost_usd` | Budget limit and reported monetary cost |
| `evaluation_level` | Level of the claim, as in Table 4 |
| `cross_line` | Whether the comparison is between the classical and agent lines |
| `result_type` | `absolute`, `relative`, `rank`, `count`, or `operating point` |
| `paper_location` | Where the survey reports the result |
| `note` | Qualifications from the source |

## Use of AI assistance

Records were coded by the authors with the help of language-model tools for full-text reading and field extraction, and the English summaries in this release were drafted with such tools from the coded records. Every included record and summary was checked by the authors. (To be confirmed by the authors before release.)

## Known limitations

- Years and venues come from the survey bibliography and may refer to a preprint where a later formal version exists.
- Identifiers were collected from the survey bibliography and from publisher, proceedings, and arXiv pages. A record without a link is not necessarily unavailable.
- Mechanism assignment records one primary mechanism and does not list every mechanism a system uses.
- Counts describe the reviewed corpus and do not measure the size of each research area.
