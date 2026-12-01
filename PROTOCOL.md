# Selection and coding protocol

This file describes how the records in `data/` were selected and coded. Section numbers refer to the survey.

## Scope

The review covers three kinds of literature (Section 2.3):

| Layer | Role in `papers.csv` | What it contains |
| --- | --- | --- |
| A | `method`, `survey` | Studies that automate substantive decisions in data analysis, model or pipeline construction, or data-driven experimentation, and surveys of such automation |
| B | `background` | Work that defines the analysis targets and validation requirements of each problem family |
| C | `resource` | Evaluation research that supplies benchmarks, platforms, and protocols |

The scope emphasizes tabular, temporal, and spatio-temporal data, together with general-purpose automation evaluated across modalities. Coverage of method studies starts in 2013 for algorithmic AutoML, in 2015 for automated analysis and visualization, and in 2023 for language-model agents. Earlier landmark work is cited as background or recorded as an excluded candidate with code E8. Related versions of one study count as one record. The literature cutoff is October 2026.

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

**Problem family.** Families are defined by the analysis target θ, that is, what the task must produce (Section 3.1). A record is assigned to the family of its primary output target; further evaluated targets are listed as secondary families. Supervision and pipeline stage do not define a family. Boundary cases follow Section 3.9: for example, filling specified positions of observed data is completion even when the model is generative, and entity resolution over existing records is structure discovery while matching unseen pairs is prediction.

**Line.** The line records what produces the decisions at run time (Section 2.2). `algorithmic`: a procedure fixed before execution produces the decisions within a candidate space fixed in advance (Section 4). `agentic`: a large language model produces the decisions, choosing or writing the executed actions, even when an algorithm such as tree search organizes the exploration (Section 5). `hybrid`: a language model only replaces a component of an algorithmic procedure over a fixed candidate space, as the surrogate model of Bayesian optimization in LLAMBO. The line describes what produces the decisions, not the family a system serves or how many decisions it takes over.

**Decision component.** Both lines are reviewed by the same five decision components: candidate space, search policy, budget allocation, selection feedback, and experience reuse. Each method paper is coded with one primary component, using the subsection that reviews it: 4.1 to 4.5 for algorithmic and hybrid systems, 5.1 to 5.5 for agentic systems. Every system has all five components; the primary one is where its main contribution lies, and for papers discussed in Sections 4 and 5 it is the subsection that discusses them. Human involvement is a cross-cutting property, not a component.

**Task attributes.** The seven attributes of Section 3.1 are coded per task and evaluation setting, not per family or per paper; definitions are in `data/vocab/attributes.csv`. The survey reads the evidence through two of them, objective verifiability and search-space closedness; the other five moderate them.

**Modality.** The data modality of the primary evaluation.

**Summary.** One sentence that states what the method automates and how, written from the coded record.

## Evidence records

`data/evidence.csv` mirrors the evidence table of Section 6. It arranges representative results by scenario, so that a reader can start from a task and see which methods have evidence for it. The coding follows the comparison protocol of Section 6.1:

- The unit is a method result on a concrete task, coded with its task, comparator, metric, budget limit, resources consumed, backbone model, and number of runs.
- Each result is read within the study that reports it. Numbers are not compared across studies, because studies differ in data, splits, metrics, information access, and budgets.
- A scenario row states the feedback that checks results and the candidate space. Each method row gives the advantage shown against its comparator, its reported cost, and its main caveat.
- Six checks are reported separately rather than aggregated into a score (`data/vocab/checks.csv`). Comparison: X, the comparator belongs to the other line; M, a common time, compute, or evaluation budget was set (M*, a common training budget that excludes inference). Reporting: C, cost was reported; R, the result averages three or more independent runs. Measurement: N, the data and references are real rather than masked, simulated, or produced by an internal criterion; Q, the result measures final task quality rather than executability, a ranking, or a composite score. The `unmet_checks` column lists the checks a study does not meet.
- Budget limits and reported consumption keep their original units, a missing comparator value is never imputed, and USD amounts are language-model API costs only. A result without costs can support a quality comparison but not an efficiency claim.

`data/operating_points.csv` holds quality and cost pairs from the same study (Section 6.3). Each configuration is an operating point, not a position in a ranking.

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
| `line` | `algorithmic`, `agentic`, or `hybrid` (methods only) |
| `component` | Section id of the primary decision component, for example `4.5` for experience reuse in algorithmic automation (methods only) |
| `family` | Primary problem family |
| `family_secondary` | Further families, separated by semicolons |
| `modality` | Data modality of the primary evaluation |
| `summary` | One-sentence description |
| `in_paper` | Whether the survey cites the record |
| `paper_sections` | Sections, tables, and figures of the survey that cite the record |
| `added` | `survey` for records in the survey corpus; the date a record was added for work added after the cutoff |

`data/evidence.csv`

| Field | Meaning |
| --- | --- |
| `scenario_id` | Scenario identifier in table order |
| `family` | Problem family of the scenario |
| `scenario` | Task the scenario describes |
| `feedback_and_space` | Feedback that checks results, and the candidate space |
| `method` | Method or configuration as named in the table |
| `source` | Citekey of the study that reports the result |
| `line` | `algorithmic`, `agentic`, or `hybrid` |
| `shown_advantage` | Advantage the method has shown against its comparator |
| `cost` | Reported cost per task, dataset, competition, or run |
| `main_caveat` | Main qualification of the result |
| `unmet_checks` | Checks the study does not meet, separated by semicolons |

`data/operating_points.csv`

| Field | Meaning |
| --- | --- |
| `source` | Citekey of the study |
| `system` | System and configuration |
| `time_limit` | Time limit per task |
| `medal_rate` | Reported quality |
| `api_cost_usd` | Mean language-model API cost per task |
| `setting` | Benchmark, backbone, and number of runs |
| `note` | Qualifications from the source |

## Use of AI assistance

Records were coded by the authors with the help of language-model tools for full-text reading and field extraction, and the English summaries in this release were drafted with such tools from the coded records. Every included record and summary was checked by the authors. (To be confirmed by the authors before release.)

## Known limitations

- Years and venues come from the survey bibliography and may refer to a preprint where a later formal version exists.
- Identifiers were collected from the survey bibliography and from publisher, proceedings, and arXiv pages. A record without a link is not necessarily unavailable.
- Component assignment records one primary decision component and does not list every component a system uses.
- The survey cites representative systems. Included records with `in_paper = no` belong to the coded corpus but are not cited in the text.
- Counts describe the reviewed corpus and do not measure the size of each research area.
