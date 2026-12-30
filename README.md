# NLP efficiency research

**When is a language model worth the extra cost of classifying a city service request?**

| Lesson | Source | Start a CPU session |
| --- | --- | --- |
| 01 · Audit before modeling | [Eight invented cases](notebooks/en/01_data_audit.ipynb) | [Open in Colab ↗](https://colab.research.google.com/github/aibarC/nlp-efficiency-research/blob/main/notebooks/en/01_data_audit.ipynb) |
| 02 · Load and explore Bloomington | [Live data and a Russian walkthrough](notebooks/en/02_load_and_explore.ipynb) | [Open in Colab ↗](https://colab.research.google.com/github/aibarC/nlp-efficiency-research/blob/main/notebooks/en/02_load_and_explore.ipynb) |

[Как открыть приватный ноутбук и сохранить изменения](docs/colab-ru.md) · [Результаты EDA](docs/eda-ru.md) · [Study design](#study-design)

## Start here

The links open the file on `main`. For a private repository, Colab needs GitHub access. Save your edits before reopening a lesson to pick up changes.

**01 · Audit before modeling.** Use **Runtime → Run all**. The notebook is self-contained and uses only Python's standard library.

The first lesson uses **eight invented examples** to show how two different incidents can have the same description, how labels can disagree, and why the same incident must never cross a split. A failed check is part of the exercise and is caught in the notebook. The repository contains aggregate figures. Raw messages, trained models and benchmark scores are excluded.

**Ready for the live source?** Open [02 · Load and explore Bloomington](notebooks/en/02_load_and_explore.ipynb). It is independent of lesson 01. The source is a US city portal. Language verification is pending. The teaching notes are in Russian. In Colab, use a CPU runtime and **Shift + Enter** through section А for five rows. In Б, assemble all API pages into one table. Compare page-level and global outliers in В7. Running all sections downloads the pre-2025 history for the two selected channels into session memory. No Drive mount or training is required.

[Как прочитать результаты и проверить свой запуск](docs/eda-ru.md)

## Study design

| Question | Plan |
| --- | --- |
| What does the model see? | Only the incoming description. |
| What does it predict? | The service category recorded in a fixed snapshot of [Bloomington Open311](https://data.bloomington.in.gov/dataset/Open311/aw6y-t4ix). |
| Where do we start? | An English pilot with street repairs, trash, street lights, traffic signals and street trees. The five topics are provisional and assume requests are in scope. |
| What do we compare? | A majority baseline, a keyword rule, TF-IDF with a linear classifier, word vectors, an encoder and two sizes of a generative model. |
| What counts as success? | Quality per category, macro-F1, actual errors per 1,000, latency, throughput and memory on documented hardware. Monetary cost requires a stated rate. |

**Next milestone** — verify the language, label definitions and incident groups, then freeze a split before fitting the first model. A recorded service category can differ from the team that ultimately handles a case. We will keep those outcomes separate.

## Roadmap

1. **English** — establish a reproducible benchmark and inspect errors on unseen incidents.
2. **Russian and Kazakh** — use separate notebooks when suitable labeled data are available. Compare methods within each language and control for sample size, topic coverage and annotation quality.
3. **Future study** — compare one multilingual model with three specialized models on the same held-out cases per language, including routing costs and errors.

## Working locally

The notebooks live in `notebooks/en/`. Keep one working copy of each file. The [Russian guide](docs/colab-ru.md) covers GitHub access, saving a notebook from Colab and checking local changes.

Check the notebook before committing. These commands read the files without running their cells.

```bash
python3 scripts/check_notebooks.py
git status --short
```

Keep the repository free of credentials, raw requests and saved cell outputs. Review the staged changes even when the automated checks pass.
