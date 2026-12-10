from pathlib import Path

import streamlit as st
import joblib
import pandas as pd

# Загрузка модели и названий признаков
# model.joblib создаётся ноутбуком model_v2.ipynb и лежит рядом с этим файлом
model = joblib.load(Path(__file__).resolve().parent / 'model.joblib')

# Функция для предсказания
def predict(input_data):
    prediction = model.predict(input_data)
    return prediction

# Заголовок приложения
st.title("Fraud Detection App")

# Ввод данных пользователем
amount = st.number_input("Transaction Amount")
oldbalanceOrg = st.number_input("Old Balance Original")
oldbalanceDest = st.number_input("Old Balance Destination")

# Ввод типа транзакции пользователем
transaction_type = st.radio(
    "Transaction Type",options=['cashIn', 'cashOut', 'debit', 'payment', 'transfer']
)

# Создание словаря из введенных данных
input_data_dict = {
    'amount': [amount],
    'oldbalanceOrg': [oldbalanceOrg],
    'oldbalanceDest': [oldbalanceDest],
    'cashIn': [0],
    'cashOut': [0],
    'debit': [0],
    'payment': [0],
    'transfer': [0]
}

# Установка значения 1 для выбранного типа транзакции
input_data_dict[f'{transaction_type}'] = [1]

# Преобразование в DataFrame 
input_data = pd.DataFrame(input_data_dict)
# Кнопка для предсказания
if st.button("Predict"):
    prediction = predict(input_data)
    if prediction[0] == 1:
        st.write("This transaction is fraudulent.")
    else:
        st.write("This transaction is not fraudulent.")
