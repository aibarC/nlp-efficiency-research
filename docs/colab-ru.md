# Как работать с GitHub и Google Colab

[README](../README.md) · [Урок 01 в Colab](https://colab.research.google.com/github/aibarC/nlp-efficiency-research/blob/main/notebooks/en/01_data_audit.ipynb) · [Урок 02 в Colab](https://colab.research.google.com/github/aibarC/nlp-efficiency-research/blob/main/notebooks/en/02_load_and_explore.ipynb)

## Как открыть текущий урок

1. Открой **[02 · Загрузка данных и EDA](https://colab.research.google.com/github/aibarC/nlp-efficiency-research/blob/main/notebooks/en/02_load_and_explore.ipynb)**. Ссылка ведёт на `main` в репозитории `aibarC/nlp-efficiency-research`.
2. Если Colab не видит приватный файл, открой [вкладку GitHub](https://colab.research.google.com/github) в Colab. Войди в нужные аккаунты, выбери **Include private repos** и проверь, какие права запрашивает Colab. Если не хочешь предоставлять такой доступ, выбери **File → Upload notebook** и загрузи локальный файл `notebooks/en/02_load_and_explore.ipynb`.
3. Достаточно CPU. В новом сеансе запусти блок А через **Shift + Enter**, чтобы определить переменные. Затем выполни Б1–Б5. В Б4 страницы собираются в таблицу, в Б5 проверяются размер, даты и уникальность ID. Для разбора выбросов последовательно пройди В1–В7.
4. После обновления GitHub сохрани собственные правки и открой ссылку заново. Уже открытая вкладка и отдельная копия на Drive не получают изменения автоматически.

## Как сохранить собственные правки

В настройках ноутбука включи **Omit code cell output when saving this notebook**. Перед сохранением проверь, что в файле нет текстов заявок, ключей и результатов ячеек. Для запуска уроков доступ к Google Drive не нужен.

- **Через GitHub.** Выбери **File → Save a copy in GitHub**. Проверь аккаунт, репозиторий, ветку и путь файла. Убедись, что с момента открытия файла его не изменили в этой ветке. После подтверждения проверь коммит на GitHub. Чтобы обновить чистую локальную ветку `main`, выполни `git pull --ff-only`.
- **Через Mac.** Выбери **File → Download → Download .ipynb**. Сравни скачанный файл с локальной версией до замены. В корне проекта запусти `python3 scripts/check_notebooks.py`, затем посмотри `git diff` и выбери изменения для коммита.

При сохранении в GitHub из Colab переносится сам ноутбук. Переменные Python, установленные библиотеки и содержимое `/content` остаются в сеансе.

[Пример от Google](https://github.com/googlecolab/colabtools/blob/main/notebooks/colab-github-demo.ipynb) · [Colab FAQ](https://research.google.com/colaboratory/faq.html) · [Документация Git](https://git-scm.com/docs/git-pull)
