import streamlit as st
import pandas as pd


def calculate_fare_stats(df: pd.DataFrame, func: str):

    male_fares = df[df['Sex'] == 'male']['Fare']
    female_fares = df[df['Sex'] == 'female']['Fare']

    if func == 'min':
        return male_fares.min(), female_fares.min()
    elif func == 'max':
        return male_fares.max(), female_fares.max()
    elif func == 'mean':
        return male_fares.mean(), female_fares.mean()
    else:
        raise ValueError("Некорректное значение параметра func")


st.set_page_config(
    page_title="Лабораторная работа 3",
    layout="centered",
    initial_sidebar_state="collapsed"
)

st.title("Цена билетов на Титанике")
st.markdown("---")

st.image("smetannic.png", caption="smetannic", width=600)

try:
    df = pd.read_csv('titanic_train.csv')
except FileNotFoundError:
    st.error("Файл 'titanic_train.csv' не найден.")
    st.stop()

st.subheader("Настройки")
selected_func_str = st.radio(
    "Выберите функцию агрегации для цены билета (Fare):",
    ('Минимальная', 'Максимальная', 'Средняя'),
    index=2
)

if selected_func_str == 'Минимальная':
    func = 'min'
    column_name = "Минимальная цена билета (USD)"
elif selected_func_str == 'Максимальная':
    func = 'max'
    column_name = "Максимальная цена билета (USD)"
else:
    func = 'mean'
    column_name = "Средняя цена билета (USD)"

result_male, result_female = calculate_fare_stats(df, func)

st.subheader(f"Результаты: {selected_func_str} цена билета")

results_data = {
    'Пол': ['Мужчины', 'Женщины'],
    column_name: [f"{result_male:.2f}", f"{result_female:.2f}"]
}

results_df = pd.DataFrame(results_data)

st.table(results_df)

st.markdown("---")
st.info(
    "Работу выполнила Ибраева Асем Балташевна"
)
