# Fraud Shield — техническое руководство

Краткое описание проекта — в [README.md](README.md).

Учебный проект курса ML (Zypl): бинарная классификация банковских транзакций — мошенническая (`isFraud = 1`) или нет.
Данные — синтетический датасет [PaySim](https://www.kaggle.com/datasets/ealaxi/paysim1) (переводы, платежи, снятие и пополнение наличных).

## Что сделано

1. **Подготовка данных** — `notebooks/makeNewBase.ipynb`, `data/clearing.ipynb`: из сырых транзакций собраны
   `data/processed/db_v1.csv` (~700 тыс. строк) и уменьшенная выборка `db_v2.csv` (~8.3 тыс. строк).
2. **Признаки:** `amount`, `oldbalanceOrg`, `oldbalanceDest` и one-hot тип транзакции
   (`cashIn`, `cashOut`, `debit`, `payment`, `transfer`).
3. **Модель** — `models/code/model_v2.ipynb`: `RandomForestClassifier`, отложенная выборка 40% со стратификацией.
   На `db_v2`: accuracy 0.987, ROC AUC 0.987.
4. **Приложение** — `models/code/app.py`: Streamlit-форма, которая по сумме, балансам и типу транзакции
   отвечает, мошенническая ли она.

## Структура

```text
data/
├── raw/test.csv            # сырые транзакции (train.csv — вне git, см. DATASETS.md)
├── processed/db_v1.csv     # подготовленная выборка
├── processed/db_v2.csv     # уменьшенная выборка для обучения
└── clearing.ipynb          # очистка данных
notebooks/                  # EDA, визуализация, первые версии модели
models/code/
├── model_v1.ipynb, model_v2.ipynb   # обучение (v2 — финальная)
└── app.py                           # Streamlit-приложение
```

## Как запустить

```bash
pip install pandas scikit-learn joblib matplotlib seaborn streamlit
```

1. Обучите модель: выполните `models/code/model_v2.ipynb` — он сохранит `model.joblib` (файл модели в git не хранится).
2. Запустите приложение: `streamlit run models/code/app.py`.

> В ноутбуках и `app.py` остались абсолютные пути Windows (`D:\Projects\Zypl\...`).
> Перед запуском замените их на относительные, например `data/processed/db_v2.csv` и `models/code/model.joblib`.

## Данные

Большой файл `data/raw/train.csv` не хранится в git — откуда его взять: [DATASETS.md](DATASETS.md).
