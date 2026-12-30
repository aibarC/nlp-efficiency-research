# NLP efficiency research

**When does a language model improve city service request classification enough to justify its extra cost?**

[Explore the notebook](notebooks/en/01_eda.ipynb) · [Open in Colab ↗](https://colab.research.google.com/github/aibarC/nlp-efficiency-research/blob/main/notebooks/en/01_eda.ipynb) · [Bloomington Open311](https://data.bloomington.in.gov/dataset/Open311/aw6y-t4ix)

## Data audit

The first notebook examines requests submitted through two Bloomington uReport channels before January 2025. Run the cells in order on a CPU. The notebook fetches records from the live API into session memory, so counts can change between runs. The walkthrough is in Russian.

| Observation | Why it matters |
| --- | --- |
| 25,647 of 25,847 requests had both a description and a category. | The remaining 200 had no description for a classifier to read. |
| Five proposed topics covered 8,401 requests, or 32.8% of the labeled texts. | Performance on this subset would tell us little about requests outside those topics. |
| 109 distinct descriptions appeared under multiple categories after lowercasing and trimming outer whitespace. | Identical text can refer to separate incidents. Grouping and label review need more than a text match. |

![The ten most frequent service categories among requests with text and a label](results/figures/en-topics.png)

[Text length distribution](results/figures/en-lengths.png) · [Box plot across all pages](results/figures/en-boxplot.png)

## Benchmark plan

The classifier will receive only the incoming description and predict the category recorded in a fixed data snapshot. This category may differ from the team that ultimately handled the case. The English pilot covers street repairs, trash, street lights, traffic signals and street trees. Before training, we will verify language and category definitions, group related incidents and freeze a time-based split.

- **Methods** include majority and keyword baselines, linear classification with TF-IDF, word vectors, an encoder and two sizes of a generative model.
- **Evaluation** will track per-category quality, macro-F1, errors per 1,000 requests, latency, throughput and memory on documented hardware. Cost estimates will state the applicable rates.

For Russian and Kazakh, future comparisons will need suitable labeled data and controls for sample size, topic coverage and annotation quality. A separate study could compare one multilingual classifier with three specialized models on the same held-out cases per language, including routing costs and errors.

## Before publishing

Run `python3 scripts/check_notebooks.py` and review the staged diff. Keep raw requests, credentials and saved cell outputs out of Git.
