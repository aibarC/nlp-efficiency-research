# NLP efficiency research

**When is a language model worth the extra cost of classifying a city service request?**

[First notebook · English](notebooks/en/01_data_audit.ipynb) · [Как работать с Colab и Git](docs/colab-ru.md) · [Study design](#study-design)

## Start here

Open [01 · Audit before modeling](notebooks/en/01_data_audit.ipynb) in Jupyter or upload the file to [Google Colab](https://colab.research.google.com/) using **File → Upload notebook**. Use a CPU runtime and **Runtime → Run all**. The notebook is self-contained and uses only Python's standard library.

The first lesson uses **eight invented examples** to show how two different incidents can have the same description, how labels can disagree, and why the same incident must never cross a split. A failed check is part of the exercise and is caught in the notebook. There are no real requests, trained models or benchmark scores in this repository.

## Study design

| Question | Plan |
| --- | --- |
| What does the model see? | Only the incoming description. |
| What does it predict? | The service category recorded in a fixed snapshot of [Bloomington Open311](https://data.bloomington.in.gov/dataset/Open311/aw6y-t4ix). |
| Where do we start? | An English pilot with street repairs, trash, street lights, traffic signals and street trees. The five topics are provisional and assume requests are in scope. |
| What do we compare? | A majority baseline, a keyword rule, TF-IDF with a linear classifier, word vectors, an encoder and two sizes of a generative model. |
| What counts as success? | Quality per category, macro-F1, actual errors per 1,000, latency, throughput and memory on documented hardware. Monetary cost requires a stated rate. |

**Next milestone** — audit the source, verify the label definitions and freeze a split before fitting the first model. A recorded service category can differ from the team that ultimately handles a case. We will keep those outcomes separate.

## Roadmap

1. **English** — establish a reproducible benchmark and inspect errors on unseen incidents.
2. **Russian and Kazakh** — use separate notebooks when suitable labeled data are available. Compare methods within each language and control for sample size, topic coverage and annotation quality.
3. **Future study** — compare one multilingual model with three specialized models on the same held-out cases per language, including routing costs and errors.

## Working locally

The tracked notebook lives at `notebooks/en/01_data_audit.ipynb`. Keep a single working copy. The [Russian guide](docs/colab-ru.md) covers the round trip through Colab and how that changes if you connect GitHub later.

Check the notebook before committing. These commands read the files without running their cells.

```bash
python3 scripts/check_notebooks.py
git status --short
```

Keep the repository free of credentials, raw requests and saved cell outputs. Review the staged changes even when the automated checks pass.
