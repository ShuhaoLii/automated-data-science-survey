# Which Automation Fits Which Data Science Problem?

Resources for the survey *Which Automation Fits Which Data Science Problem? A Unified Survey of Automated Data Science*.

📄 Paper (link to be added) · 🌐 [Website](https://shuhaolii.github.io/automated-data-science-survey/) · 🗂️ [Data](data/) · 📋 [Protocol](PROTOCOL.md) · 📝 [Citation](#-citation)

Data version 0.1.0 (2026-10-24). The survey covers literature through October 2026. The repository keeps adding work after the cutoff; such records carry their date in the `added` column and are marked below.

## 🧭 Overview

The survey organizes automated data science by **what a task estimates**. Seven problem families are defined by the estimation target θ. Two methodological lines are compared through a shared formalization of candidate space, search policy, and budget: classical task-specific automation (five mechanisms, Section 4) and agent-based automation (five mechanisms, Section 5). The central hypothesis is that the relative value of the two lines depends on objective verifiability and search-space closedness, with five further task attributes as moderators.

This repository holds the coded records behind the survey: **143** method papers, **23** surveys, **24** evaluation resources, and **108** background references, together with the result records discussed in Section 6. The [website](https://shuhaolii.github.io/automated-data-science-survey/) offers the same data with filters.

### Method papers by problem family and mechanism

| Family | 4.1 | 4.2 | 4.3 | 4.4 | 4.5 | 5.1 | 5.2 | 5.3 | 5.4 | 5.5 | Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Completion | 1 | · | 3 | · | · | · | 1 | 1 | 1 | · | 7 |
| Prediction | 6 | 10 | 8 | 12 | 18 | 11 | 1 | 4 | 4 | 3 | 77 |
| Deviation detection | 4 | · | 4 | 1 | 1 | · | 1 | 2 | · | · | 13 |
| Structure discovery | 2 | 2 | 7 | · | · | · | · | · | · | · | 11 |
| Causality and attribution | 6 | · | · | · | · | 1 | 3 | · | · | 1 | 11 |
| Description and insight | 3 | 3 | · | · | · | 3 | 3 | 1 | · | 2 | 17 |
| Generation | 3 | · | 1 | · | · | · | · | 2 | 1 | · | 7 |

Columns: 4.1 Algorithm selection and HPO; 4.2 Pipeline search; 4.3 Meta-learning and transfer; 4.4 Surrogates and multi-fidelity; 4.5 Neural architecture search; 5.1 Planning and search; 5.2 Tools and program synthesis; 5.3 Feedback and iterative repair; 5.4 Memory and experience reuse; 5.5 Learning and self-evolution. Counts use the primary family of each paper. Totals include papers without an assigned mechanism.

## 🧩 Problem families

| Family | Estimation target θ | Evaluation basis | Section |
|---|---|---|---|
| [Completion](#completion) | The value at a missing or erroneous position of observed data | Masked observed values or curated repair references | 3.2 |
| [Prediction](#prediction) | The target variable of an unobserved sample | Held-out targets under a specified generalization protocol | 3.3 |
| [Deviation detection](#deviation-detection) | How observations or distributions depart from a specified or learned reference pattern | Reference labels when available; proxies during label-free selection | 3.4 |
| [Structure discovery](#structure-discovery) | A grouping, a low-dimensional representation, or a frequent pattern | Internal criteria, auxiliary labels, or explicit pattern constraints | 3.5 |
| [Causality and attribution](#causality-and-attribution) | A causal effect, an influence relation, or a decomposition of contributions to an outcome | Experimental or stipulated effects, incident annotations, or a defined attribution target | 3.6 |
| [Description and insight](#description-and-insight) | A human-readable characterization of the data | Numerical checks, reference findings, task proxies, and human judgments | 3.7 |
| [Generation](#generation) | A new sample that corresponds to no observed position | Statistical comparisons, downstream task tests, and privacy assessments | 3.8 |

## ⚙️ Mechanisms

| Classical task-specific automation | Agent-based automation |
|---|---|
| 4.1 Algorithm selection and hyperparameter optimization | 5.1 Planning and search strategies |
| 4.2 Pipeline and structured search | 5.2 Tool augmentation and program synthesis |
| 4.3 Meta-learning and experience transfer | 5.3 Feedback, validation, and iterative improvement |
| 4.4 Surrogate modeling, early stopping, and multi-fidelity evaluation | 5.4 Memory, retrieval, and experience reuse |
| 4.5 Neural architecture search | 5.5 Learning and self-evolution |

## 📚 Methods

Papers are listed under their primary problem family, then by line and mechanism. Excluded candidates and their exclusion codes are kept in [data/papers.csv](data/papers.csv).

### Completion

θ is the value at a missing or erroneous position of observed data. Selection feedback: masked observed values.

**Classical task-specific automation**

*4.1 Algorithm selection and hyperparameter optimization*

- **HyperImpute**, *HyperImpute: Generalized iterative imputation with automatic model selection*, ICML 2022. [[paper]](https://proceedings.mlr.press/v162/jarrett22a.html)

*4.3 Meta-learning and experience transfer*

- **Baran**, *Baran: Effective Error Correction via a Unified Context Representation and Transfer Learning*, PVLDB 2020. [[paper]](https://doi.org/10.14778/3407790.3407801)
- **Vessel imputation recommender**, *Meta-learning for vessel time series data imputation method recommendation*, Expert Systems with Applications 2024. [[paper]](https://www.sciencedirect.com/science/article/pii/S0957417424008820)
- **A-DARTS**, *A-DARTS: Stable Model Selection for Data Repair in Time Series*, ICDE 2025. [[paper]](https://www.unifr.ch/datanetwork/en/assets/public/documents/publications/Cudre-Mauroux_A-Darts_Stable%20Model%20Selection%20for%20Data%20Repair%20in%20Time%20Series.pdf) [[code]](https://github.com/eXascaleInfolab/recimpute)

**Agent-based automation**

*5.2 Tool augmentation and program synthesis*

- **AutoDCWorkflow**, *AutoDCWorkflow: LLM-based Data Cleaning Workflow Auto-Generation and Benchmark*, Findings of EMNLP 2025. [[paper]](https://aclanthology.org/2025.findings-emnlp.410/)

*5.3 Feedback, validation, and iterative improvement*

- **GIDCL**, *GIDCL: A Graph-Enhanced Interpretable Data Cleaning Framework with Large Language Models*, SIGMOD 2024. [[paper]](https://doi.org/10.1145/3698811)

*5.4 Memory, retrieval, and experience reuse*

- **UniDM**, *UniDM: A Unified Framework for Data Manipulation with Large Language Models*, MLSys 2024. [[paper]](https://proceedings.mlsys.org/paper_files/paper/2024/hash/dcb38c6ad7911842ab31081be9540b89-Abstract-Conference.html)

### Prediction

θ is the target variable of an unobserved sample. Selection feedback: validation targets.

**Classical task-specific automation**

*4.1 Algorithm selection and hyperparameter optimization*

- **Auto-WEKA**, *Auto-WEKA: Combined selection and hyperparameter optimization of classification algorithms*, KDD 2013. [[paper]](https://arxiv.org/abs/1208.3719)
- **Hyperopt-Sklearn**, *Hyperopt-Sklearn: Automatic Hyperparameter Configuration for Scikit-Learn*, SciPy 2014. [[paper]](https://proceedings.scipy.org/articles/Majora-14bd3278-006)
- **auto-sklearn**, *Efficient and robust automated machine learning*, NeurIPS 2015. [[paper]](https://papers.nips.cc/paper/5872-efficient-and-robust-automated-machine-learning)
- **Auto-WEKA 2.0**, *Auto-WEKA 2.0: Automatic model selection and hyperparameter optimization in WEKA*, JMLR 2017. [[paper]](https://jmlr.org/papers/v18/16-261.html)
- **AutoGluon-Tabular**, *AutoGluon-Tabular: Robust and Accurate AutoML for Structured Data*, arXiv 2020. [[paper]](https://arxiv.org/abs/2003.06505)

*4.2 Pipeline and structured search*

- **TPOT**, *Evaluation of a tree-based pipeline optimization tool for automating data science*, GECCO 2016. [[paper]](https://doi.org/10.1145/2908812.2908918)
- **TPOT v0.3**, *TPOT: A tree-based pipeline optimization tool for automating machine learning*, Workshop on Automatic Machine Learning 2016. [[paper]](https://proceedings.mlr.press/v64/olson_tpot_2016.html)
- **RECIPE**, *RECIPE: a grammar-based framework for automatically evolving classification pipelines*, European Conference on Genetic Programming 2017. [[paper]](https://gpbib.cs.ucl.ac.uk/gp-html/deSa_2017_EuroGP.html)
- **ML-Plan**, *ML-Plan: Automated machine learning via hierarchical planning*, Machine Learning 2018. [[paper]](https://mlanthology.org/mlj/2018/mohr2018mlj-mlplan/)
- **ADMM-based AutoML**, *An ADMM-based framework for AutoML pipeline configuration*, AAAI 2020. [[paper]](https://doi.org/10.1609/aaai.v34i04.5926)
- **AlphaD3M**, *AlphaD3M: Machine learning pipeline synthesis*, arXiv 2021. [[paper]](https://arxiv.org/abs/2111.02508)
- **Incremental search space construction**, *Incremental search space construction for machine learning pipeline synthesis*, IDA 2021. [[paper]](https://arxiv.org/abs/2101.10951)
- **VolcanoML**, *VolcanoML: speeding up end-to-end AutoML via scalable search space decomposition*, PVLDB 2021. [[paper]](https://doi.org/10.14778/3476249.3476270)
- **SapientML**, *SapientML: synthesizing machine learning pipelines by learning from human-writen solutions*, ICSE 2022. [[paper]](https://arxiv.org/abs/2202.10451)
- **TPOT2**, *TPOT2: A new graph-based implementation of the tree-based pipeline optimization tool for automated machine learning*, Genetic programming theory and practice XX 2024. [[paper]](https://doi.org/10.1007/978-981-99-8413-8_1)

*4.3 Meta-learning and experience transfer*

- **Meta-learned BO initialization**, *Initializing bayesian hyperparameter optimization via meta-learning*, AAAI 2015. [[paper]](https://ojs.aaai.org/index.php/AAAI/article/view/9354)
- **PRESISTANT**, *PRESISTANT: data pre-processing assistant*, International Conference on Advanced Information Systems Engineering 2018. [[paper]](https://upcommons.upc.edu/entities/publication/602e84e2-ccca-407b-ba15-eef34ac5aa5a/full)
- **Probabilistic matrix factorization**, *Probabilistic matrix factorization for automated machine learning*, NeurIPS 2018. [[paper]](https://papers.neurips.cc/paper_files/paper/2018/hash/b59a51a3c0bf9c5228fde841714f523a-Abstract.html)
- **OBOE**, *OBOE: Collaborative filtering for AutoML model selection*, KDD 2019. [[paper]](https://arxiv.org/abs/1808.03233)
- **FFORMA**, *FFORMA: Feature-based Forecast Model Averaging*, International Journal of Forecasting 2020. [[paper]](https://doi.org/10.1016/j.ijforecast.2019.02.011)
- **Auto-sklearn 2.0**, *Auto-sklearn 2.0: Hands-free AutoML via meta-learning*, JMLR 2022. [[paper]](https://jmlr.org/papers/v23/21-0992.html)
- **MetaLIRS**, *MetaLIRS: Meta-learning for Imputation and Regression Selection*, IDEAL 2024. [[paper]](https://doi.org/10.1007/978-3-031-77731-8_15)
- **TabPFN**, *Accurate Predictions on Small Data with a Tabular Foundation Model*, Nature 2025. [[paper]](https://doi.org/10.1038/s41586-024-08328-6)

*4.4 Surrogate modeling, early stopping, and multi-fidelity evaluation*

- **Freeze-Thaw BO**, *Freeze-thaw Bayesian optimization*, arXiv 2014. [[paper]](https://arxiv.org/abs/1406.3896)
- **Learning-curve extrapolation**, *Speeding up automatic hyperparameter optimization of deep neural networks by extrapolation of learning curves*, IJCAI 2015. [[paper]](https://www.ijcai.org/Abstract/15/487)
- **FABOLAS**, *Fast bayesian optimization of machine learning hyperparameters on large datasets*, AISTATS 2017. [[paper]](https://proceedings.mlr.press/v54/klein17a.html)
- **BOHB**, *BOHB: Robust and efficient hyperparameter optimization at scale*, ICML 2018. [[paper]](https://proceedings.mlr.press/v80/falkner18a.html)
- **Hyperband**, *Hyperband: A novel bandit-based approach to hyperparameter optimization*, JMLR 2018. [[paper]](https://jmlr.org/papers/v18/16-558.html)
- **Layered TPOT**, *Layered TPOT: Speeding up tree-based pipeline optimization*, arXiv 2018. [[paper]](https://arxiv.org/abs/1801.06007)
- **TPOT-SH**, *TPOT-SH: A faster optimization algorithm to solve the AutoML problem on large datasets*, ICTAI 2019. [[paper]](https://gpbib.cs.ucl.ac.uk/gp-html/Parmentier_2019_ICTAI.html)
- **ASHA**, *A system for massively parallel hyperparameter tuning*, MLSys 2020. [[paper]](https://proceedings.mlsys.org/paper_files/paper/2020/hash/a06f20b349c6cf09a6b171c71b88bbfc-Abstract.html)
- **AVATAR**, *Avatar-machine learning pipeline evaluation using surrogate model*, IDA 2020. [[paper]](https://arxiv.org/abs/2001.11158)
- **DEHB**, *DEHB: Evolutionary Hyperband for scalable, robust and efficient hyperparameter optimization*, IJCAI 2021. [[paper]](https://arxiv.org/abs/2105.09821)
- **LCCV**, *Towards model selection using learning curve cross-validation*, ICML AutoML Workshop 2021. [[paper]](https://icml.cc/virtual/2021/11331)
- **Pipeline runtime prediction**, *Predicting machine learning pipeline runtimes in the context of automated machine learning*, IEEE TPAMI 2021. [[paper]](https://ris.uni-paderborn.de/record/21092)

*4.5 Neural architecture search*

- **NAS-RL**, *Neural architecture search with reinforcement learning*, arXiv 2016. [[paper]](https://arxiv.org/abs/1611.01578)
- **DARTS**, *DARTS: Differentiable architecture search*, arXiv 2018. [[paper]](https://arxiv.org/abs/1806.09055)
- **NASNet**, *Learning transferable architectures for scalable image recognition*, CVPR 2018. [[paper]](https://openaccess.thecvf.com/content_cvpr_2018/papers/Zoph_Learning_Transferable_Architectures_CVPR_2018_paper.pdf)
- **Auto-Keras**, *Auto-Keras: An efficient neural architecture search system*, KDD 2019. [[paper]](https://arxiv.org/abs/1806.10282)
- **AutoST**, *AutoST: Efficient Neural Architecture Search for Spatio-Temporal Prediction*, KDD 2020. [[paper]](https://doi.org/10.1145/3394486.3403122)
- **Auto-PyTorch Tabular**, *Auto-pytorch: Multi-fidelity metalearning for efficient and robust autodl*, IEEE TPAMI 2021. [[paper]](https://arxiv.org/abs/2006.13799)
- **AutoSTG**, *AutoSTG: Neural Architecture Search for Predictions of Spatio-Temporal Graph*, The Web Conference 2021. [[paper]](https://doi.org/10.1145/3442381.3449816)
- **AutoCTS**, *AutoCTS: Automated Correlated Time Series Forecasting*, PVLDB 2022. [[paper]](https://doi.org/10.14778/3503585.3503604)
- **TabNAS**, *TabNAS: rejection sampling for neural architecture search on tabular datasets*, NeurIPS 2022. [[paper]](https://proceedings.neurips.cc/paper_files/paper/2022/hash/4e392aa9bc70ed731d3c9c32810f92fb-Abstract.html)
- **AutoCTS+**, *AutoCTS+: Joint Neural Architecture and Hyperparameter Search for Correlated Time Series Forecasting*, SIGMOD 2023. [[paper]](https://doi.org/10.1145/3588951)
- **AutoSTG+**, *AutoSTG+: An Automatic Framework to Discover the Optimal Network for Spatio-Temporal Graph Prediction*, Artificial Intelligence 2023. [[paper]](https://doi.org/10.1016/j.artint.2023.103899)
- **AutoSTL**, *AutoSTL: Automated Spatio-Temporal Multi-Task Learning*, AAAI 2023. [[paper]](https://doi.org/10.1609/aaai.v37i4.25616)
- **AutoCTS++**, *AutoCTS++: Zero-Shot Joint Neural Architecture and Hyperparameter Search for Correlated Time Series Forecasting*, VLDB Journal 2024. [[paper]](https://doi.org/10.1007/s00778-024-00872-x)
- **Bi-level one-shot search**, *Bi-Level One-Shot Architecture Search for Probabilistic Time Series Forecasting*, AutoML Conference 2024. [[paper]](https://proceedings.mlr.press/v256/seng24a.html)
- **Evolutionary NAS for MTS**, *Evolutionary neural architecture search for multivariate time series forecasting*, Asian Conference on Machine Learning 2024. [[paper]](https://proceedings.mlr.press/v222/liang24a.html)
- **FACTS**, *Fully Automated Correlated Time Series Forecasting in Minutes*, PVLDB 2024. [[paper]](https://doi.org/10.14778/3705829.3705835)
- **AutoSTF**, *AutoSTF: Decoupled Neural Architecture Search for Cost-Effective Automated Spatio-Temporal Forecasting*, KDD 2025. [[paper]](https://doi.org/10.1145/3690624.3709323)
- **STrans**, *STrans: Spontaneous Architecture Evolution for Adaptive Time Series Forecasting*, AAAI 2026. [[paper]](https://ojs.aaai.org/index.php/AAAI/article/view/39380)

**Hybrid**

*4.1 Algorithm selection and hyperparameter optimization*

- **LLAMBO**, *Large language models to enhance bayesian optimization*, ICLR 2024. [[paper]](https://proceedings.iclr.cc/paper_files/paper/2024/hash/84b8d9fcb4e262fcd429544697e1e720-Abstract-Conference.html)

**Agent-based automation**

*5.1 Planning and search strategies*

- **SELA**, *SELA: Tree-Search Enhanced LLM Agents for Automated Machine Learning*, arXiv 2024. [[paper]](https://arxiv.org/abs/2410.17238)
- **AI Scientist-v2**, *The AI Scientist-v2: Workshop-level automated scientific discovery via agentic tree search*, arXiv 2025. [[paper]](https://arxiv.org/abs/2504.08066)
- **AIDE**, *AIDE: AI-driven exploration in the space of code*, arXiv 2025. [[paper]](https://arxiv.org/abs/2502.13138)
- **AutoML-Agent**, *AutoML-Agent: A multi-agent LLM framework for full-pipeline AutoML*, ICML 2025. [[paper]](https://arxiv.org/abs/2410.02958)
- **FM Agent**, *The fm agent*, arXiv 2025. [[paper]](https://arxiv.org/abs/2510.26144)
- **LoongFlow**, *LoongFlow: Directed evolutionary search via a cognitive plan-execute-summarize paradigm*, arXiv 2025. [[paper]](https://arxiv.org/abs/2512.24077)
- **TimeSeriesScientist**, *TimeSeriesScientist: A General-Purpose AI Agent for Time Series Analysis*, arXiv 2025. [[paper]](https://arxiv.org/abs/2510.01538)
- **AIRA-dojo**, *AI research agents for machine learning: Search, exploration, and generalization in MLE-bench*, NeurIPS 2026. [[paper]](https://proceedings.neurips.cc/paper_files/paper/2025/hash/328b81881da145412f2bc56c998dfb6a-Abstract-Conference.html)
- **LLM versus classical HPO**, *Can LLMs Beat Classical Hyperparameter Optimization Algorithms? A Study on autoresearch*, arXiv 2026. [[paper]](https://arxiv.org/abs/2603.24647)
- **MARS**, *MARS: Modular agent with reflective search for automated AI research*, arXiv 2026. [[paper]](https://arxiv.org/abs/2602.02660)
- **ST-LEGO**, *ST-LEGO: Large Language Models as Modular Architects for Traffic Prediction*, The Web Conference 2026. [[paper]](https://doi.org/10.1145/3774904.3792132)

*5.2 Tool augmentation and program synthesis*

- **CAAFE**, *Large Language Models for Automated Data Science: Introducing CAAFE for Context-Aware Automated Feature Engineering*, NeurIPS 2023. [[paper]](https://arxiv.org/abs/2305.03403)

*5.3 Feedback, validation, and iterative improvement*

- **AutoKaggle**, *AutoKaggle: A Multi-Agent Framework for Autonomous Data Science Competitions*, arXiv 2024. [[paper]](https://arxiv.org/abs/2410.20424)
- **Forecasting with LLM agents**, *Empowering time series forecasting with LLM-agents*, IEEE BigData 2025. [[paper]](https://arxiv.org/abs/2508.04231)
- **R&D-Agent**, *R&D-Agent: An LLM-agent framework towards autonomous data science*, arXiv 2025. [[paper]](https://arxiv.org/abs/2505.14738)
- **MLE-STAR**, *MLE-STAR: Machine learning engineering agent via search and targeted refinement*, NeurIPS 2026. [[paper]](https://papers.neurips.cc/paper_files/paper/2025/hash/a9619dd0f0d54a5cf7734add1dc38cd1-Abstract-Conference.html)

*5.4 Memory, retrieval, and experience reuse*

- **DS-Agent**, *DS-Agent: Automated data science by empowering large language models with case-based reasoning*, ICML 2024. [[paper]](https://arxiv.org/abs/2402.17453)
- **ML-Master**, *ML-Master: Towards AI-for-AI via integration of exploration and reasoning*, arXiv 2025. [[paper]](https://arxiv.org/abs/2506.16499)
- **MLZero**, *MLZero: A Multi-Agent System for End-to-end Machine Learning Automation*, arXiv 2025. [[paper]](https://arxiv.org/abs/2505.13941)
- **HASTE**, *Why Solve It Twice? Hierarchical Accumulation of Skills for Transfer-Efficient ML Engineering*, arXiv 2026. [[paper]](https://arxiv.org/abs/2606.30911)

*5.5 Learning and self-evolution*

- **Agent K**, *Agent K: Kolb-Based Experiential Learning for Generalist Agents with Human-Level Kaggle Data Science Performance*, arXiv 2024. [[paper]](https://arxiv.org/abs/2411.03562)
- **Cast-R1**, *Cast-R1: Learning tool-augmented sequential decision policies for time series forecasting*, arXiv 2026. [[paper]](https://arxiv.org/abs/2602.13802)
- **GEAR**, *GEAR: Genetic AutoResearch for Agentic Code Evolution*, arXiv 2026. [[paper]](https://arxiv.org/abs/2605.13874)

### Deviation detection

θ is how observations or distributions depart from a specified or learned reference pattern. Selection feedback: labeled historical tasks; internal proxies.

**Classical task-specific automation**

*4.1 Algorithm selection and hyperparameter optimization*

- **Raha**, *Raha: A Configuration-Free Error Detection System*, SIGMOD 2019. [[paper]](https://doi.org/10.1145/3299869.3324956)
- **AutoOD**, *AutoOD: Automatic Outlier Detection*, SIGMOD 2023. [[paper]](https://doi.org/10.1145/3588700)
- **AutoTSAD**, *AutoTSAD: Unsupervised Holistic Anomaly Detection for Time Series Data*, PVLDB 2024. [[paper]](https://doi.org/10.14778/3681954.3681978) [[code]](https://hpi.de/naumann/s/autotsad)
- **HPOD**, *HPOD: Hyperparameter Optimization for Unsupervised Outlier Detection*, AutoML Conference 2024. [[paper]](https://proceedings.mlr.press/v256/zhao24a.html)

*4.3 Meta-learning and experience transfer*

- **MetaOD**, *Automatic unsupervised outlier model selection*, NeurIPS 2021. [[paper]](https://papers.nips.cc/paper_files/paper/2021/file/23c894276a2c5a16470e6a31f4618d73-Paper.pdf)
- **ELECT**, *Toward Unsupervised Outlier Model Selection*, ICDM 2022. [[paper]](https://arxiv.org/abs/2211.01834) [[code]](https://github.com/yzhao062/ELECT)
- **ADGym**, *ADGym: Design Choices for Deep Anomaly Detection*, NeurIPS 2023. [[paper]](https://proceedings.nips.cc/paper_files/paper/2023/hash/de670b9d118229d09d9a9bd9dec2598b-Abstract-Datasets_and_Benchmarks.html) [[code]](https://github.com/Minqi824/ADGym)
- **Semi-supervised detector selection**, *Meta-Learning for Automated Selection of Anomaly Detectors for Semi-Supervised Datasets*, IDA 2023. [[paper]](https://doi.org/10.1007/978-3-031-30047-9_31)

*4.4 Surrogate modeling, early stopping, and multi-fidelity evaluation*

- **HyPer**, *Fast unsupervised deep outlier model selection with hypernetworks*, KDD 2024. [[paper]](https://arxiv.org/abs/2307.10529)

*4.5 Neural architecture search*

- **AutoOD (NAS)**, *Automated Anomaly Detection via Curiosity-Guided Search and Self-Imitation Learning*, IEEE TNNLS 2021. [[paper]](https://arxiv.org/abs/2006.11321)

**Agent-based automation**

*5.2 Tool augmentation and program synthesis*

- **ZeroED**, *ZeroED: Hybrid Zero-Shot Error Detection through Large Language Model Reasoning*, ICDE 2025. [[paper]](https://doi.org/10.1109/ICDE65448.2025.00234) [[code]](https://github.com/ZJU-Data-Governance-and-Services-Team/ZeroED)

*5.3 Feedback, validation, and iterative improvement*

- **AD-AGENT**, *AD-AGENT: A Multi-agent Framework for End-to-end Anomaly Detection*, Findings of IJCNLP-AACL 2025. [[paper]](https://arxiv.org/abs/2505.12594)
- **Argos**, *Argos: Agentic Time-Series Anomaly Detection with Autonomous Rule Generation via Large Language Models*, arXiv 2025. [[paper]](https://arxiv.org/abs/2501.14170)

### Structure discovery

θ is a grouping, a low-dimensional representation, or a frequent pattern. Selection feedback: internal validity indices.

**Classical task-specific automation**

*4.1 Algorithm selection and hyperparameter optimization*

- **AutoML4Clust**, *AutoML4Clust: Efficient AutoML for Clustering Analyses*, EDBT 2021. [[paper]](https://doi.org/10.5441/002/edbt.2021.32)
- **Multi Algorithm Selection**, *Multi Algorithm Selection and Hyperparameter Optimization for Automated Clustering*, DSAA 2025. [[paper]](https://ieeexplore.ieee.org/document/11247998/)

*4.2 Pipeline and structured search*

- **TPE-AutoClust**, *TPE-AutoClust: A Tree-based Pipline Ensemble Framework for Automated Clustering*, ICDM Workshops 2022. [[paper]](https://doi.org/10.1109/ICDMW58026.2022.00149)
- **PoAC**, *Problem-oriented AutoML in Clustering*, arXiv 2024. [[paper]](https://arxiv.org/abs/2409.16218)

*4.3 Meta-learning and experience transfer*

- **Distance-based clustering recommendation**, *Clustering algorithm selection by meta-learning systems: A new distance-based problem characterization and ranking combination methods*, Information Sciences 2015. [[paper]](https://doi.org/10.1016/j.ins.2014.12.044)
- **AutoClust**, *AutoClust: A Framework for Automated Clustering Based on Cluster Validity Indices*, ICDM 2020. [[paper]](https://doi.org/10.1109/ICDM50108.2020.00153)
- **AutoCluster**, *AutoCluster: Meta-learning Based Ensemble Method for Automated Unsupervised Clustering*, PAKDD 2021. [[paper]](https://doi.org/10.1007/978-3-030-75768-7_20)
- **cSmartML**, *cSmartML: A Meta Learning-Based Framework for Automated Selection and Hyperparameter Tuning for Clustering*, IEEE BigData 2021. [[paper]](https://doi.org/10.1109/BigData52589.2021.9671542)
- **MARCO-GE**, *Automatic selection of clustering algorithms using supervised graph embedding*, Information Sciences 2021. [[paper]](https://arxiv.org/abs/2011.08225)
- **ML2DAC**, *ML2DAC: Meta-learning to Democratize AutoML for Clustering Analyses*, SIGMOD 2023. [[paper]](https://doi.org/10.1145/3589289)
- **EffEns**, *Ensemble Clustering based on Meta-Learning and Hyperparameter Optimization*, PVLDB 2024. [[paper]](https://doi.org/10.14778/3681954.3681970) [[code]](https://github.com/tschechlovdev/EffEns)

### Causality and attribution

θ is a causal effect, an influence relation, or a decomposition of contributions to an outcome. Selection feedback: stipulated effects; confirmed root causes.

**Classical task-specific automation**

*4.1 Algorithm selection and hyperparameter optimization*

- **Influence-function validation**, *Validating Causal Inference Models via Influence Functions*, ICML 2019. [[paper]](https://proceedings.mlr.press/v97/alaa19a.html)
- **OCT**, *Tuning Causal Discovery Algorithms*, PGM 2020. [[paper]](https://proceedings.mlr.press/v138/biza20a.html) [[code]](https://github.com/mensxmachina/OCT)
- **AutoXAI**, *AutoXAI: A Framework to Automatically Select the Most Adapted XAI Solution*, CIKM 2022. [[paper]](https://doi.org/10.1145/3511808.3557247) [[code]](https://github.com/RobinCugny/AutoXAI)
- **CATE model selection study**, *Empirical Analysis of Model Selection for Heterogeneous Causal Effect Estimation*, ICLR 2024. [[paper]](https://proceedings.iclr.cc/paper_files/paper/2024/hash/71484f17ae8ddd0500c8571bed59926d-Abstract-Conference.html) [[code]](https://github.com/divyat09/cate-estimator-selection)
- **OTSL**, *Tuning structure learning algorithms with out-of-sample and resampling strategies*, Knowledge and Information Systems 2024. [[paper]](https://doi.org/10.1007/s10115-024-02111-9)
- **AutoCATE**, *AutoCATE: End-to-end, automated treatment effect estimation*, ICML 2025. [[paper]](https://proceedings.mlr.press/v267/vanderschueren25a.html)

**Agent-based automation**

*5.1 Planning and search strategies*

- **Causal-Copilot**, *Causal-Copilot: An Autonomous Causal Analysis Agent*, arXiv 2025. [[paper]](https://arxiv.org/abs/2504.13263)

*5.2 Tool augmentation and program synthesis*

- **RCACopilot**, *Automatic Root Cause Analysis via Large Language Models for Cloud Incidents*, EuroSys 2024. [[paper]](https://www.microsoft.com/en-us/research/publication/automatic-root-cause-analysis-via-large-language-models-for-cloud-incidents)
- **RCAgent**, *RCAgent: Cloud Root Cause Analysis by Autonomous Agents with Tool-Augmented Large Language Models*, CIKM 2024. [[paper]](https://doi.org/10.1145/3627673.3680016)
- **MATMCD**, *Exploring Multi-Modal Data with Tool-Augmented LLM Agents for Precise Causal Discovery*, Findings of ACL 2025. [[paper]](https://arxiv.org/abs/2412.13667)

*5.5 Learning and self-evolution*

- **LLM4Causal**, *LLM4Causal: Democratized Causal Tools for Everyone via Large Language Model*, COLM 2024. [[paper]](https://openreview.net/forum?id=H1Edd5d2JP)

### Description and insight

θ is a human-readable characterization of the data. Selection feedback: design constraints; model or human judgment.

**Classical task-specific automation**

*4.1 Algorithm selection and hyperparameter optimization*

- **VizML**, *VizML: A Machine Learning Approach to Visualization Recommendation*, CHI 2019. [[paper]](https://doi.org/10.1145/3290605.3300358)
- **Insight-centric recommendation**, *Insight-centric visualization recommendation*, arXiv 2021. [[paper]](https://arxiv.org/abs/2103.11297)
- **Tabular question generation**, *Automated question generation on tabular data for conversational data exploration*, arXiv 2024. [[paper]](https://arxiv.org/abs/2407.12859)

*4.2 Pipeline and structured search*

- **QuickInsights**, *QuickInsights: Quick and Automatic Discovery of Insights from Multi-Dimensional Data*, SIGMOD 2019. [[paper]](https://doi.org/10.1145/3299869.3314037)
- **MetaInsight**, *MetaInsight: Automatic Discovery of Structured Knowledge for Exploratory Data Analysis*, SIGMOD 2021. [[paper]](https://doi.org/10.1145/3448016.3457267)
- **Automated data exploration**, *Automated Data Exploration and Analysis*, Computer Graphics International Conference 2024. [[paper]](https://doi.org/10.1007/978-3-031-82021-2_27)

*Mechanism not assigned*

- **XAutoML**, *XAutoML: A visual analytics tool for understanding and validating automated machine learning*, ACM Transactions on Interactive Intelligent Systems 2023. [[paper]](https://arxiv.org/abs/2202.11954)
- **Data insights as data**, *Data Insights as Data: Quick Overview and Exploration of Automated Data Insights*, CHI 2025. [[paper]](https://arxiv.org/abs/2503.07086)

**Agent-based automation**

*5.1 Planning and search strategies*

- **QUIS**, *QUIS: Question-guided insights generation for automated exploratory data analysis*, EMNLP 2024. [[paper]](https://arxiv.org/abs/2410.10270)
- **Data Interpreter**, *Data Interpreter: An LLM agent for data science*, Findings of ACL 2025. [[paper]](https://aclanthology.org/2025.findings-acl.1016/)
- **DataSeer**, *DataSeer: A Manager-Centric Collaborative Multi-Agent Framework with Multi-Branch Reasoning for Automated Insight Discovery*, Findings of ACL 2026. [[paper]](https://aclanthology.org/2026.findings-acl.787/)

*5.2 Tool augmentation and program synthesis*

- **Data-Copilot**, *Data-Copilot: Bridging billions of data and humans with autonomous workflow*, arXiv 2023. [[paper]](https://arxiv.org/abs/2306.07209)
- **LIDA**, *LIDA: A tool for automatic generation of grammar-agnostic visualizations and infographics using large language models*, ACL 2023. [[paper]](https://aclanthology.org/2023.acl-demo.11)
- **LAMBDA**, *LAMBDA: A large model based data agent*, Journal of the American Statistical Association 2026. [[paper]](https://arxiv.org/abs/2407.17535)

*5.3 Feedback, validation, and iterative improvement*

- **DS-STAR**, *DS-STAR: Data Science Agent for Solving Diverse Tasks across Heterogeneous Formats and Open-Ended Queries*, arXiv 2025. [[paper]](https://arxiv.org/abs/2509.21825)

*5.5 Learning and self-evolution*

- **DeepAnalyze**, *DeepAnalyze: Agentic large language models for autonomous data science*, arXiv 2025. [[paper]](https://arxiv.org/abs/2510.16872)
- **EvoDS**, *EvoDS: Self-evolving autonomous data science agent with skill learning and context management*, KDD 2026. [[paper]](https://arxiv.org/abs/2606.03841)

### Generation

θ is a new sample that corresponds to no observed position. Selection feedback: composite fidelity and utility scores.

**Classical task-specific automation**

*4.1 Algorithm selection and hyperparameter optimization*

- **STNG**, *A novel and fully automated platform for synthetic tabular data generation and validation*, Scientific Reports 2024. [[paper]](https://doi.org/10.1038/s41598-024-73608-0)
- **TSAA**, *Data Augmentation Policy Search for Long-Term Forecasting*, TMLR 2025. [[paper]](https://openreview.net/forum?id=Wnd0XY0twh)
- **AutoDA-Timeseries**, *AutoDA-Timeseries: Automated Data Augmentation for Time Series*, ICLR 2026. [[paper]](https://openreview.net/forum?id=vTLmHAkoIW)

*4.3 Meta-learning and experience transfer*

- **VAE hyperparameter recommendation**, *Meta-learning approach for variational autoencoder hyperparameter tuning*, Journal of Universal Computer Science 2025. [[paper]](https://doi.org/10.3897/jucs.124087)

**Agent-based automation**

*5.3 Feedback, validation, and iterative improvement*

- **TAGAL**, *TAGAL: Tabular Data Generation using Agentic LLM Methods*, ECML PKDD Workshops 2025. [[paper]](https://hdl.handle.net/2078.5/269888)
- **MALLM-GAN**, *MALLM-GAN: Multi-Agent Large Language Model as Generative Adversarial Network for Synthesizing Tabular Data*, Findings of ACL 2026. [[paper]](https://arxiv.org/abs/2406.10521)

*5.4 Memory, retrieval, and experience reuse*

- **SYNTHONY**, *SYNTHONY: A Stress-Aware, Intent-Conditioned Agent for Deep Tabular Generative Models Selection*, arXiv 2026. [[paper]](https://arxiv.org/abs/2604.00293)

## 🧪 Evaluation resources

Grouped by the decisions they evaluate (Table 6 of the survey).

**OpenML tasks and AutoML benchmarks**. Decisions evaluated: model and configuration choice under a fixed target and budget. Scoring: held-out metrics and run records. Families: Prediction.

- **OpenML**, *OpenML: networked science in machine learning*, ACM SIGKDD Explorations 2014. [[paper]](https://arxiv.org/abs/1407.7722)
- **Zöller and Huber**, *Benchmark and survey of automated machine learning frameworks*, Journal of Artificial Intelligence Research 2021. [[paper]](https://jair.org/index.php/jair/article/view/11854)
- **AMLB**, *AMLB: an AutoML Benchmark*, JMLR 2024. [[paper]](https://jmlr.org/papers/v25/22-0493.html)
- **TabArena**, *TabArena: A Living Benchmark for Machine Learning on Tabular Data*, NeurIPS Datasets and Benchmarks 2026. [[paper]](https://tabarena.ai)

**ADBench**. Decisions evaluated: detector choice across supervision and perturbation settings. Scoring: detection metrics against labels. Families: Deviation detection.

- **ADBench**, *ADBench: Anomaly detection benchmark*, NeurIPS 2022. [[paper]](https://proceedings.neurips.cc/paper_files/paper/2022/hash/cf93972b116ca5268827d575f2cc226b-Abstract.html)

**MLAgentBench, MLE-Dojo, MLE-bench**. Decisions evaluated: code construction, debugging, and experimental iteration. Scoring: task evaluators, competition references, and execution traces. Families: Prediction.

- **MLAgentBench**, *MLAgentBench: Evaluating language agents on machine learning experimentation*, ICML 2024. [[paper]](https://arxiv.org/abs/2310.03302)
- **MLE-Dojo**, *MLE-Dojo: Interactive environments for empowering LLM agents in machine learning engineering*, NeurIPS 2026. [[paper]](https://papers.neurips.cc/paper_files/paper/2025/hash/0603c69125ad4b964bc9c4832f7b9f8f-Abstract-Datasets_and_Benchmarks_Track.html)
- **MLE-bench**, *MLE-bench: Evaluating machine learning agents on machine learning engineering*, ICLR 2025. [[paper]](https://proceedings.iclr.cc/paper_files/paper/2025/hash/7e3767db483c942b883eb4f8cfb74e31-Abstract-Conference.html)

**DSBench, DACO, DA-Code, DABstep**. Decisions evaluated: analysis answers and modeling artifacts. Scoring: answer matching, human-refined references, and submission validity. Families: Description and insight, Prediction.

- **DSBench**, *DSBench: How far are data science agents from becoming data science experts?*, ICLR 2025. [[paper]](https://arxiv.org/abs/2409.07703)
- **DACO**, *DACO: Towards application-driven and comprehensive data analysis via code generation*, NeurIPS 2024. [[paper]](https://arxiv.org/abs/2403.02528)
- **DA-Code**, *DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models*, EMNLP 2024. [[paper]](https://doi.org/10.18653/v1/2024.emnlp-main.748) [[code]](https://github.com/yiyihum/dabench)
- **DABstep**, *DABstep: Data Agent Benchmark for Multi-step Reasoning*, arXiv 2025. [[paper]](https://arxiv.org/abs/2506.23719) [[code]](https://huggingface.co/spaces/adyen/DABstep)

**InsightBench, DiscoveryBench, BLADE**. Decisions evaluated: insight and hypothesis discovery. Scoring: matching to predefined insights or faceted hypotheses. Families: Description and insight, Causality and attribution.

- **InsightBench**, *InsightBench: Evaluating business analytics agents through multi-step insight generation*, ICLR 2025. [[paper]](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0dfe31d6e703e138d46a7d2fced38b7c-Abstract-Conference.html)
- **DiscoveryBench**, *DiscoveryBench: Towards data-driven discovery with large language models*, ICLR 2025. [[paper]](https://arxiv.org/abs/2407.01725)
- **BLADE**, *BLADE: Benchmarking Language Model Agents for Data-Driven Science*, Findings of EMNLP 2024. [[paper]](https://doi.org/10.18653/v1/2024.findings-emnlp.815) [[code]](https://github.com/behavioral-data/BLADE)

**Other evaluation resources**

- **Wild-Time**, *Wild-Time: A benchmark of in-the-wild distribution shift over time*, NeurIPS 2022. [[paper]](https://papers.neurips.cc/paper_files/paper/2022/file/43119db5d59f07cc08fca7ba6820179a-Paper-Datasets_and_Benchmarks.pdf)
- **MT-Bench and Chatbot Arena**, *Judging LLM-as-a-judge with MT-Bench and Chatbot Arena*, NeurIPS 2023. [[paper]](https://proceedings.neurips.cc/paper_files/paper/2023/hash/91f18a1287b398d378ef22505bf41832-Abstract.html)
- **MSAD**, *Choose Wisely: An Extensive Evaluation of Model Selection for Anomaly Detection in Time Series*, PVLDB 2023. [[paper]](https://www.vldb.org/pvldb/vol16/p3418-boniol.pdf) [[code]](https://github.com/boniolp/MSAD)
- **Ni et al.**, *Automatic Data Repair: Are We Ready to Deploy?*, PVLDB 2024. [[paper]](https://doi.org/10.14778/3675034.3675051)
- **OpenRCA**, *OpenRCA: Can Large Language Models Locate the Root Cause of Software Failures?*, ICLR 2025. [[paper]](https://proceedings.iclr.cc/paper_files/paper/2025/file/d29b8d53678015079e1d245c023e49d2-Paper-Conference.pdf) [[code]](https://github.com/microsoft/OpenRCA)
- **TSB-AutoAD**, *TSB-AutoAD: Towards Automated Solutions for Time-Series Anomaly Detection*, PVLDB 2025. [[paper]](https://doi.org/10.14778/3749646.3749699) [[code]](https://github.com/TheDatumOrg/TSB-AutoAD)
- **AgentDS**, *AgentDS Technical Report: Benchmarking the Future of Human-AI Collaboration in Domain-Specific Data Science*, arXiv 2026. [[paper]](https://agentds.org/)
- **TML-Bench**, *TML-Bench: Benchmark for Data Science Agents on Tabular ML Tasks*, arXiv 2026. [[paper]](https://arxiv.org/abs/2603.05764) [[code]](https://github.com/MykolaPinchuk/TML-bench/tree/master)
- **DSAgentBench**, *DSAgentBench: Can Agents Automate End-to-End Data-Science Workflows in Real Computer Environments?*, arXiv 2026. [[paper]](https://arxiv.org/abs/2608.10366) [[code]](https://github.com/vis-nlp/DSAgentBench)
- **AgenticDataBench**, *AgenticDataBench: A Comprehensive Benchmark for Data Agents*, arXiv 2026. [[paper]](https://arxiv.org/abs/2607.01647) [[code]](https://github.com/AgenticDataBench/AgenticDataBench)

## 📖 Related surveys

| Survey | Organizing axis | Problem families | Method lines | Result-level synthesis |
|---|---|---|---|---|
| [Rahman et al. 2025](https://arxiv.org/abs/2510.04023) | Data science life cycle | Not used | Agent | No |
| [Zhu et al. 2025](https://arxiv.org/abs/2510.23587); [Luo et al. 2026](https://arxiv.org/abs/2602.04261) | Autonomy levels L0 to L5 | Not used | Agent | No |
| [Chen et al. 2025](https://arxiv.org/abs/2508.02744); [Sun et al. 2025](https://arxiv.org/abs/2412.14222) | Agent design elements | Not used | Agent | No |
| [Tornede et al. 2024](https://openreview.net/forum?id=cAthubStyG) | Opportunities and risks of combining LLMs and AutoML | Not used | Both | No |
| [De Bie et al. 2021](https://arxiv.org/abs/2105.05699) | Openness and domain-context dependence | Not used | Classical | No |
| [Hutter et al. 2019](https://library.oapen.org/handle/20.500.12657/23012) | Methods, systems, challenges | Prediction; description and insight | Classical | Yes |
| [Zöller and Huber 2021](https://jair.org/index.php/jair/article/view/11854) | Pipeline steps | Prediction | Classical | Yes |
| [Barbudo et al. 2023](https://doi.org/10.1007/s10115-023-01935-1) | Knowledge discovery stages | Not used | Classical | No |
| [Shen et al. 2018](https://arxiv.org/abs/1810.13306); [Elsken et al. 2019](https://jmlr.org/papers/v20/18-598.html); [Baratchi et al. 2024](https://gpbib.cs.ucl.ac.uk/gp-html/Baratchi_2024_AIR.html) | Search space, strategy, performance estimation | Prediction | Classical | No |
| [Yang and Shami 2020](https://arxiv.org/abs/2007.15745); [Ren et al. 2021](https://doi.org/10.1145/3447582); [He et al. 2021](https://arxiv.org/abs/1908.00709) | HPO families, NAS challenges, pipeline stages | Prediction | Classical | Yes |
| **This survey** | Estimation target | All seven | Both | Yes |

Result-level synthesis means that reported performance is compared across methods or systems. Not used means that problem families are not the organizing axis; it does not mean that the tasks are absent.

Other surveys in the corpus:

- **Shahriari et al.**, *Taking the human out of the loop: A review of Bayesian optimization*, Proceedings of the IEEE 2015. [[paper]](https://lips.cs.princeton.edu/bibliography/shahriari2016loop/)
- **Zhu et al.**, *A survey on automatic infographics and visualization recommendations*, Visual Informatics 2020. [[paper]](https://www.semanticscholar.org/paper/A-survey-on-automatic-infographics-and-Zhu-Sun/8b5e8e91bcaec2de998737b181bb4638e4e77553)
- **Ma et al.**, *The Need for Unsupervised Outlier Model Selection: A Review and Evaluation of Internal Evaluation Strategies*, ACM SIGKDD Explorations 2023. [[paper]](https://www.andrew.cmu.edu/user/lakoglu/pubs/23-SigKDDExplor-UnsupervisedModelSelection-WhitePaperSurvey.pdf)
- **Poulakis et al.**, *A Survey on AutoML Methods and Systems for Clustering*, ACM TKDD 2024. [[paper]](https://doi.org/10.1145/3643564)
- **Garouani**, *An experimental survey and Perspective View on Meta-Learning for Automated Algorithms Selection and Parametrization*, arXiv 2025. [[paper]](https://arxiv.org/abs/2504.06207)
- **Testini et al.**, *Measuring data science automation: A survey of evaluation tools for AI assistants and agents*, arXiv 2025. [[paper]](https://arxiv.org/abs/2506.08800)
- **Kesarwani and Tripathi**, *Large Language Model-Based Data Science Agents: A Comprehensive Survey of Architectures, Workflow Automation, and Emerging Research Challenges*, Journal of Scientific Innovation and Advanced Research (JSIAR) 2026. [[paper]](https://jsiar.com/JSIAR-A-26-04600.html)

## 📊 Reported comparisons

Representative within-family comparisons from Section 6.2 and Table 4. Each row keeps the original setting; rows are not comparable with each other and are not a leaderboard.

| Family | Comparison | Reported result | Evaluation level |
|---|---|---|---|
| Completion | HyperImpute vs. best ICE model ([Jarrett et al. 2022](https://proceedings.mlr.press/v162/jarrett22a.html)). Five datasets with 30% MAR missingness; budget: not reported | average RMSE: about 18% lower (lower is better) | Imputation quality under the five-dataset masking protocol |
| Prediction | SELA (agent) vs. AutoGluon ([Chi et al. 2024](https://arxiv.org/abs/2410.17238)). 20 tabular datasets; budget: not matched (SELA 10 rollouts; AutoGluon default preset) | average normalized score: 53.3 vs. 53.2 (higher is better) | Cross-line system comparison of final task quality |
| Prediction | SELA (agent) vs. auto-sklearn ([Chi et al. 2024](https://arxiv.org/abs/2410.17238)). 20 tabular datasets; budget: not matched (SELA 10 rollouts; auto-sklearn 600 seconds per task) | average normalized score: 53.3 vs. 46.1 (higher is better) | Cross-line system comparison of final task quality |
| Prediction | vanilla auto-sklearn vs. Auto-WEKA ([Feurer et al. 2015](https://papers.nips.cc/paper/5872-efficient-and-robust-automated-machine-learning)). 21 classification datasets; budget: reproduced Auto-WEKA protocol | datasets with a significant win: 6 vs. 3 (higher is better) | Within-line system comparison of final task quality |
| Deviation detection | HPOD vs. default iForest hyperparameters ([Zhao and Akoglu 2024](https://proceedings.mlr.press/v256/zhao24a.html)). 39 anomaly detection datasets; budget: not reported | mean normalized AP rank: 0.6835 vs. 0.4095 (higher is better) | Normalized detector-performance ranking after label-free target-task selection |
| Structure discovery | MARCO-GE vs. Distance-Based recommendation ([Cohen-Shapira and Rokach 2021](https://arxiv.org/abs/2011.08225)). 210 datasets; budget: not reported | MRR for the mean algorithm-ranking task: 0.822 vs. 0.509 (higher is better) | Algorithm recommendation |
| Causality and attribution | AutoCATE Top-1 vs. T-GB ([Vanderschueren et al. 2025](https://proceedings.mlr.press/v267/vanderschueren25a.html)). IHDP; budget: not reported | sqrt(PEHE): 1.25 vs. 1.86 (lower is better) | Treatment-effect estimation under the semi-synthetic benchmark protocol |
| Causality and attribution | AutoCATE Top-1 vs. T-GB ([Vanderschueren et al. 2025](https://proceedings.mlr.press/v267/vanderschueren25a.html)). ACIC; budget: not reported | sqrt(PEHE): 1.52 vs. 1.38 (lower is better) | Treatment-effect estimation under the semi-synthetic benchmark protocol |
| Description and insight | AutoGen with GPT-4o vs. direct GPT-4o responses ([Jing et al. 2025](https://arxiv.org/abs/2409.07703)). DSBench data-analysis tasks; budget: not reported | accuracy: 34.12% vs. 28.11% (higher is better) | Analysis-answer accuracy under each backbone and interaction setting |
| Description and insight | AutoGen with Llama3-70B vs. direct Llama3-70B responses ([Jing et al. 2025](https://arxiv.org/abs/2409.07703)). DSBench data-analysis tasks; budget: not reported | accuracy: 21.89% vs. 23.39% (higher is better) | Analysis-answer accuracy under each backbone and interaction setting |
| Generation | modified STNG generator vs. generic generators ([Rashidi et al. 2024](https://doi.org/10.1038/s41598-024-73608-0)). Nine binary-classification datasets; budget: not reported | datasets with the highest composite score: 7 of 9 datasets (higher is better) | Generator-variant ranking under a composite quality criterion |
| Prediction | AIDE ([Chen et al. 2026](https://arxiv.org/abs/2602.02660)). Mixed-modality benchmark; Gemini-2.5-Pro; mean of three runs; budget: 24 hours per competition | medal rate: 23.1% (higher is better); API cost 10.6 USD | Final task quality and API cost |
| Prediction | AIRA-dojo ([Chen et al. 2026](https://arxiv.org/abs/2602.02660)). Mixed-modality benchmark; Gemini-2.5-Pro; mean of three runs; budget: 24 hours per competition | medal rate: 24.4% (higher is better); API cost 39.0 USD | Final task quality and API cost |
| Prediction | MARS ([Chen et al. 2026](https://arxiv.org/abs/2602.02660)). Mixed-modality benchmark; Gemini-2.5-Pro; mean of three runs; budget: 24 hours per competition | medal rate: 43.1% (higher is better); API cost 60.5 USD | Final task quality and API cost |
| Prediction | MARS ([Chen et al. 2026](https://arxiv.org/abs/2602.02660)). Mixed-modality benchmark; Gemini-2.5-Pro; mean of three runs; budget: 4 hours per competition | medal rate: 28.4% (higher is better); API cost 9.6 USD | Final task quality and API cost |

## 🏛️ Background references

Works that define the estimation targets and validation requirements of each family (Section 3).

<details><summary>Completion (23)</summary>

- *Inference and missing data*, Biometrika 1976. [[paper]](https://doi.org/10.1093/biomet/63.3.581)
- *Adaptive blocking: Learning to scale up record linkage*, ICDM 2006. [[paper]](https://www.cs.utexas.edu/~ml/papers/blocking-icdm-06.pdf)
- *Pattern classification with missing data: a review*, Neural Computing and Applications 2010. [[paper]](https://doi.org/10.1007/s00521-009-0295-6)
- *mice: Multivariate imputation by chained equations in R*, Journal of Statistical Software 2011. [[paper]](https://www.jstatsoft.org/v45/i03)
- *MissForest—non-parametric missing value imputation for mixed-type data*, Bioinformatics 2012. [[paper]](https://pubmed.ncbi.nlm.nih.gov/22039212/)
- *The LLUNATIC data-cleaning framework*, PVLDB 2013. [[paper]](https://repository.uantwerpen.be/link/irua/111527)
- *Meta-blocking: Taking entity resolutionto the next level*, IEEE TKDE 2013. [[paper]](https://helios2.mi.parisdescartes.fr/~themisp/publications/tkde13-metablocking.pdf)
- *Data cleaning: Overview and emerging challenges*, SIGMOD 2016. [[paper]](https://doi.org/10.1145/2882903.2912574)
- *A deep matrix factorization method for learning attribute representations*, IEEE TPAMI 2016. [[paper]](https://arxiv.org/abs/1509.03248)
- *ST-MVL: Filling Missing Values in Geo-Sensory Time Series Data*, IJCAI 2016. [[paper]](https://www.ijcai.org/Abstract/16/384)
- *Flexible imputation of missing data*, Journal of Statistical Software 2018. [[paper]](https://doi.org/10.18637/jss.v085.b04)
- *Multivariate time series imputation with generative adversarial networks*, NeurIPS 2018. [[paper]](https://proceedings.neurips.cc/paper_files/paper/2018/file/96b9bff013acedfb1d140579e2fbeb63-Paper.pdf)
- *Gain: Missing data imputation using generative adversarial nets*, ICML 2018. [[paper]](https://proceedings.mlr.press/v80/yoon18a.html)
- *An overview of end-to-end entity resolution for big data*, ACM Computing Surveys 2020. [[paper]](https://doi.org/10.1145/3418896)
- *Gp-vae: Deep probabilistic time series imputation*, AISTATS 2020. [[paper]](https://proceedings.mlr.press/v108/fortuin20a.html)
- *Blocking and filtering techniques for entity resolution: A survey*, ACM Computing Surveys 2020. [[paper]](https://doi.org/10.1145/3377455)
- *A comprehensive survey on imputation of missing data in internet of things*, ACM Computing Surveys 2022. [[paper]](https://doi.org/10.1145/3533381)
- *Memory-augmented dynamic graph convolution networks for traffic data imputation with diverse missing patterns*, Transportation Research Part C: Emerging Technologies 2022. [[paper]](https://lijunsun.github.io/files/papers/2022_TRC_Memory_GNN_Imputation.pdf)
- *Deep imputation of missing values in time series health data: A review with benchmarking*, Journal of Biomedical Informatics 2023. [[paper]](https://doi.org/10.1016/j.jbi.2023.104440)
- *Deep learning versus conventional methods for missing data imputation: A review and comparative study*, Expert Systems with Applications 2023. [[paper]](https://doi.org/10.1016/j.eswa.2023.120201)
- *Data cleaning and machine learning: a systematic literature review*, Automated Software Engineering 2024. [[paper]](https://doi.org/10.1007/s10515-024-00453-w)
- *ImputeFormer: Low rankness-induced transformers for generalizable spatiotemporal imputation*, KDD 2024. [[paper]](https://arxiv.org/abs/2312.01728)
- *Spatio-temporal missing data imputation: A systematic literature review with a focus on statistical and machine learning-based approaches*, ACM Computing Surveys 2026. [[paper]](https://doi.org/10.1145/3797903)

</details>

<details><summary>Prediction (22)</summary>

- *Learning to rank using gradient descent*, ICML 2005. [[paper]](https://www.microsoft.com/en-us/research/publication/learning-to-rank-using-gradient-descent)
- *Statistical comparisons of classifiers over multiple data sets*, JMLR 2006. [[paper]](https://www.jmlr.org/papers/v7/demsar06a.html)
- *Learning to rank for information retrieval*, Foundations and Trends in Information Retrieval 2009. [[paper]](https://ir.webis.de/anthology/2009.ftir_journal-ir0anthology0volumeA3A3.0/)
- *On over-fitting in model selection and subsequent selection bias in performance evaluation*, JMLR 2010. [[paper]](https://www.jmlr.org/papers/v11/cawley10a.html)
- *The reusable holdout: Preserving validity in adaptive data analysis*, Science 2015. [[paper]](https://doi.org/10.1126/science.aaa9375)
- *Session-based recommendations with recurrent neural networks*, arXiv 2015. [[paper]](https://arxiv.org/abs/1511.06939)
- *Neural collaborative filtering*, The Web Conference 2017. [[paper]](https://arxiv.org/abs/1708.05031)
- *Graph convolutional neural networks for web-scale recommender systems*, KDD 2018. [[paper]](https://arxiv.org/abs/1806.01973)
- *Deep learning based recommender system: A survey and new perspectives*, ACM Computing Surveys 2019. [[paper]](https://arxiv.org/abs/1707.07435)
- *Tabtransformer: Tabular data modeling using contextual embeddings*, arXiv 2020. [[paper]](https://arxiv.org/abs/2012.06678)
- *Consistent estimators for learning to defer to an expert*, ICML 2020. [[paper]](https://arxiv.org/abs/2006.01862)
- *DeepAR: Probabilistic forecasting with autoregressive recurrent networks*, International Journal of Forecasting 2020. [[paper]](https://arxiv.org/abs/1704.04110)
- *Deep transformer models for time series forecasting: The influenza prevalence case*, arXiv 2020. [[paper]](https://arxiv.org/abs/2001.08317)
- *Gman: A graph multi-attention network for traffic prediction*, AAAI 2020. [[paper]](https://ojs.aaai.org/index.php/AAAI/article/view/5477)
- *Accounting for variance in machine learning benchmarks*, MLSys 2021. [[paper]](https://proceedings.mlsys.org/paper_files/paper/2021/hash/0184b0cd3cfb185989f858a1d9f5c1eb-Abstract.html)
- *Informer: Beyond efficient transformer for long sequence time-series forecasting*, AAAI 2021. [[paper]](https://ojs.aaai.org/index.php/AAAI/article/view/17325)
- *Deep learning for time series forecasting: Tutorial and literature survey*, ACM Computing Surveys 2022. [[paper]](https://arxiv.org/abs/2004.10240)
- *Deep neural networks and tabular data: A survey*, IEEE TNNLS 2022. [[paper]](https://arxiv.org/abs/2110.01889)
- *Leakage and the reproducibility crisis in machine-learning-based science*, Patterns 2023. [[paper]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10499856)
- *Spatio-temporal predictive modeling techniques for different domains: a survey*, ACM Computing Surveys 2024. [[paper]](https://doi.org/10.1145/3696661)
- *Deep learning for time series forecasting: a survey*, International Journal of Machine Learning and Cybernetics 2025. [[paper]](https://doi.org/10.1007/s13042-025-02560-w)
- *A review of time series forecasting and spatio-temporal series forecasting in deep learning*, The Journal of Supercomputing 2025. [[paper]](https://doi.org/10.1007/s11227-025-07632-w)

</details>

<details><summary>Deviation detection (13)</summary>

- *Support vector method for novelty detection*, NeurIPS 1999. [[paper]](https://papers.nips.cc/paper/1723-support-vector-method-for-novelty-detection)
- *A survey of outlier detection methodologies*, Artificial Intelligence Review 2004. [[paper]](https://eprints.whiterose.ac.uk/767/)
- *Anomaly detection: A survey*, ACM Computing Surveys 2009. [[paper]](https://doi.org/10.1145/1541880.1541882)
- *Leveraging bagging for evolving data streams*, ECML PKDD 2010. [[paper]](https://researchcommons.waikato.ac.nz/entities/publication/bb6b221b-6ab6-4181-aa83-13d557f8b1b6)
- *A survey on concept drift adaptation*, ACM Computing Surveys 2014. [[paper]](https://research.tue.nl/en/publications/a-survey-on-concept-drift-adaptation/)
- *Mining outlying aspects on numeric data*, Data Mining and Knowledge Discovery 2015. [[paper]](https://doi.org/10.1007/s10618-014-0398-2)
- *An introduction to outlier analysis*, Outlier Analysis 2016. [[paper]](https://doi.org/10.1007/978-3-319-47578-3_1)
- *Generative probabilistic novelty detection with adversarial autoencoders*, NeurIPS 2018. [[paper]](https://proceedings.neurips.cc/paper/2018/hash/5421e013565f7f1afa0cfe8ad87a99ab-Abstract.html)
- *Deep autoencoding gaussian mixture model for unsupervised anomaly detection*, ICLR 2018. [[paper]](https://iclr.cc/virtual/2018/poster/126)
- *Anomaly detection methods for categorical data: A review*, ACM Computing Surveys 2019. [[paper]](https://doi.org/10.1145/3312739)
- *Deep learning for anomaly detection: A review*, ACM Computing Surveys 2021. [[paper]](https://arxiv.org/abs/2007.02500)
- *A unifying review of deep and shallow anomaly detection*, Proceedings of the IEEE 2021. [[paper]](https://arxiv.org/abs/2009.11732)
- *A survey on explainable anomaly detection*, ACM Transactions on Knowledge Discovery from Data 2023. [[paper]](https://arxiv.org/abs/2210.06959)

</details>

<details><summary>Structure discovery (17)</summary>

- *BIRCH: an efficient data clustering method for very large databases*, ACM SIGMOD Record 1996. [[paper]](https://doi.org/10.1145/235968.233324)
- *An impossibility theorem for clustering*, NeurIPS 2002. [[paper]](https://papers.nips.cc/paper/2340-an-impossibility-theorem-for-clustering)
- *Survey of clustering algorithms*, IEEE Transactions on Neural Networks 2005. [[paper]](https://doi.org/10.1109/TNN.2005.845141)
- *SD-Map-A fast algorithm for exhaustive subgroup discovery*, PKDD 2006. [[paper]](https://doi.org/10.1007/11871637_6)
- *Frequent pattern mining: current status and future directions*, Data Mining and Knowledge Discovery 2007. [[paper]](https://doi.org/10.1007/s10618-006-0059-1)
- *An overview on subgroup discovery: foundations and applications*, Knowledge and Information Systems 2011. [[paper]](https://doi.org/10.1007/s10115-010-0356-2)
- *Frequent pattern mining algorithms: A survey*, Frequent Pattern Mining 2014. [[paper]](https://doi.org/10.1007/978-3-319-07821-2_2)
- *On the permanence of vertices in network communities*, KDD 2014. [[paper]](https://arxiv.org/abs/1406.2426)
- *Deepwalk: Online learning of social representations*, KDD 2014. [[paper]](https://arxiv.org/abs/1403.6652)
- *A comprehensive survey of clustering algorithms*, Annals of Data Science 2015. [[paper]](https://doi.org/10.1007/s40745-015-0040-1)
- *Metrics for community analysis: A survey*, ACM Computing Surveys 2017. [[paper]](https://doi.org/10.1145/3091106)
- *Mgae: Marginalized graph autoencoder for graph clustering*, CIKM 2017. [[paper]](https://opus.lib.uts.edu.au/handle/10453/127537)
- *Estimating the Optimal Number of Clusters k in a Dataset Using Data Depth*, Data Science and Engineering 2019. [[paper]](https://doi.org/10.1007/s41019-019-0091-y)
- *A comprehensive survey of clustering algorithms: State-of-the-art machine learning applications, taxonomy, challenges, and future research prospects*, Engineering Applications of Artificial Intelligence 2022. [[paper]](https://doi.org/10.1016/j.engappai.2022.104743)
- *A comprehensive survey on community detection with deep learning*, IEEE TNNLS 2022. [[paper]](https://doi.org/10.1109/TNNLS.2021.3137396)
- *Nonnegative matrix factorization in dimensionality reduction: A survey*, ACM Computing Surveys 2025. [[paper]](https://doi.org/10.1145/3767726)
- *Comprehensive review of dimensionality reduction algorithms: challenges, limitations, and innovative solutions*, PeerJ Computer Science 2025. [[paper]](https://doi.org/10.7717/peerj-cs.3025)

</details>

<details><summary>Causality and attribution (13)</summary>

- *Causation, prediction, and search*, 2001. [[paper]](https://ideas.repec.org/b/mtp/titles/0262194406.html)
- *Optimal structure identification with greedy search*, JMLR 2002. [[paper]](https://jmlr.org/papers/v3/chickering02b.html)
- *Causality: models, reasoning, and inference*, Econometric Theory 2003.
- *CauseInfer: Automated end-to-end performance diagnosis with hierarchical causality graph in cloud environment*, IEEE Transactions on Services Computing 2016. [[paper]](https://doi.org/10.1109/TSC.2016.2607739)
- *A unified approach to interpreting model predictions*, NeurIPS 2017. [[paper]](https://papers.nips.cc/paper_files/paper/2017/file/8a20a8621978632d76c43dfd28b67767-Paper.pdf)
- *Estimating individual treatment effect: generalization bounds and algorithms*, ICML 2017. [[paper]](https://proceedings.mlr.press/v70/shalit17a.html)
- *Review of causal discovery methods based on graphical models*, Frontiers in Genetics 2019. [[paper]](https://doi.org/10.3389/fgene.2019.00524)
- *A unified survey of treatment effect heterogeneity modelling and uplift modelling*, ACM Computing Surveys 2021. [[paper]](https://arxiv.org/abs/2007.12769)
- *Anomaly detection and failure root cause analysis in (micro) service-based cloud applications: A survey*, ACM Computing Surveys 2022. [[paper]](https://arxiv.org/abs/2105.12378)
- *Graph neural network based root cause analysis using multivariate time-series kpis for wireless networks*, NOMS 2022. [[paper]](https://ieeexplore.ieee.org/document/9789858/)
- *Algorithms to estimate Shapley value feature attributions*, Nature Machine Intelligence 2023. [[paper]](https://arxiv.org/abs/2207.07605)
- *Eadro: An end-to-end troubleshooting framework for microservices on multi-source data*, ICSE 2023. [[paper]](https://arxiv.org/abs/2302.05092)
- *A comprehensive survey on root cause analysis in (micro) services: Methodologies, challenges, and trends*, arXiv 2024. [[paper]](https://arxiv.org/abs/2408.00803)

</details>

<details><summary>Description and insight (8)</summary>

- *Exploratory data analysis*, Addison-Wesley 1977. [[paper]](https://search.worldcat.org/oclc/3058187)
- *Show me: Automatic presentation for visual analysis*, IEEE TVCG 2007. [[paper]](https://www.tableau.com/research/publications/show-me-automatic-presentation-visual-analysis)
- *Seedb: Efficient data-driven visualization recommendations to support visual analytics*, PVLDB 2015. [[paper]](https://dspace.mit.edu/handle/1721.1/100921)
- *Formalizing visualization design knowledge as constraints: Actionable and extensible models in draco*, IEEE TVCG 2018. [[paper]](https://idl.uw.edu/papers/draco)
- *Data2vis: Automatic generation of data visualizations using sequence-to-sequence recurrent neural networks*, IEEE Computer Graphics and Applications 2019. [[paper]](https://arxiv.org/abs/1804.03126)
- *Goals, process, and challenges of exploratory data analysis: An interview study*, arXiv 2019. [[paper]](https://arxiv.org/abs/1911.00568)
- *Dziban: Balancing agency & automation in visualization design via anchored recommendations*, CHI 2020. [[paper]](https://idl.uw.edu/papers/dziban)
- *Data visualization recommendation: Literature review and future perspectives*, Information Visualization 2026. [[paper]](https://doi.org/10.1177/14738716251409351)

</details>

<details><summary>Generation (12)</summary>

- *Data augmentation for time series classification using convolutional neural networks*, ECML/PKDD Workshop on Advanced Analytics and Learning on Temporal Data 2016. [[paper]](https://shs.hal.science/halshs-01357973v1)
- *Variational autoencoder for semi-supervised text classification*, AAAI 2017. [[paper]](https://ojs.aaai.org/index.php/AAAI/article/view/10966)
- *PATE-GAN: Generating synthetic data with differential privacy guarantees*, ICLR 2018. [[paper]](https://iclr.cc/virtual/2019/poster/880)
- *Modeling tabular data using conditional GAN*, NeurIPS 2019. [[paper]](https://papers.nips.cc/paper/8953-modeling-tabular-data-using-conditional-gan)
- *Time series data augmentation for deep learning: A survey*, arXiv 2020. [[paper]](https://arxiv.org/abs/2002.12478)
- *Language models are realistic tabular data generators*, arXiv 2022. [[paper]](https://arxiv.org/abs/2210.06280)
- *Data augmentation techniques in time series domain: a survey and taxonomy*, Neural Computing and Applications 2023. [[paper]](https://arxiv.org/abs/2206.13508)
- *Tabddpm: Modelling tabular data with diffusion models*, ICML 2023. [[paper]](https://proceedings.mlr.press/v202/kotelnikov23a.html)
- *Synthetic tabular data generation: A comparative survey for modern techniques*, arXiv 2025. [[paper]](https://arxiv.org/abs/2507.11590)
- *A comprehensive survey of synthetic tabular data generation*, arXiv 2025. [[paper]](https://arxiv.org/abs/2504.16506)
- *A comprehensive survey on data augmentation*, IEEE TKDE 2025. [[paper]](https://arxiv.org/abs/2405.09591)
- *Tabular data augmentation for machine learning: Progress and prospects of embracing generative AI*, ACM Computing Surveys 2026. [[paper]](https://arxiv.org/abs/2407.21523)

</details>

## 🗂️ Data

| File | Contents |
|---|---|
| [data/papers.csv](data/papers.csv) | One row per record: role, inclusion status, metadata, line, mechanism, families, modality, summary, and where the survey cites it |
| [data/results.csv](data/results.csv) | Result records discussed in Section 6 with setting, budget, cost, and evaluation level |
| [data/survey_table.csv](data/survey_table.csv) | Table 1, related surveys |
| [data/resource_groups.csv](data/resource_groups.csv) | Table 6, evaluation resources by decisions evaluated |
| [data/vocab/](data/vocab/) | Families, mechanisms (with the attribute fit of Table 5), attributes, lines, modalities, exclusion codes |
| [data/references.bib](data/references.bib) | BibTeX entries for every record, with DOI, URL, or arXiv identifiers |

Field definitions and coding rules are in [PROTOCOL.md](PROTOCOL.md). To rebuild this README and the website data after editing the tables:

```sh
python scripts/build.py
```

Corrections and suggestions are welcome through issues or pull requests. Please edit the CSV files, not the generated outputs.

## 📝 Citation

```bibtex
@article{survey-placeholder,
  title   = {Which Automation Fits Which Data Science Problem? A Unified Survey of Automated Data Science},
  author  = {Shuhao Li and others},
  journal = {arXiv preprint},
  year    = {2026}
}
```

## ⚖️ License

Data and documentation: [CC BY 4.0](LICENSE-DATA). Code: [MIT](LICENSE). Paper metadata belongs to the cited works; no full texts are distributed.
