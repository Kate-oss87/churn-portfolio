import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
st.set_page_config(page_title="Отток клиентов банка", layout="wide")
st.title("📊 Дашборд: отток клиентов банка")
df = pd.read_excel("data/raw/churn.xlsx", sheet_name="Копия Churn_Modelling")
st.sidebar.header("Фильтры")
geo_options = sorted(df["Geography"].unique())
selected_geo = st.sidebar.multiselect("Страна (Geography)", geo_options, default=geo_options)
gender_options = sorted(df["Gender"].unique())
selected_gender = st.sidebar.multiselect("Пол (Gender)", gender_options, default=gender_options)
active_filter = st.sidebar.selectbox("Активный клиент (IsActiveMember)", ["Все", "Да (1)", "Нет (0)"])
mask = df["Geography"].isin(selected_geo) & df["Gender"].isin(selected_gender)
mask = mask & (df["IsActiveMember"] == 1 if active_filter == "Да (1)" else (df["IsActiveMember"] == 0 if active_filter == "Нет (0)" else True))
filtered_df = df[mask]
if filtered_df.empty: st.warning("По выбранным фильтрам нет данных. Выберите другие параметры."); st.stop()
total = len(filtered_df)
churned = int(filtered_df["Exited"].sum())
churn_pct = churned / total * 100
avg_age = filtered_df["Age"].mean()
col1, col2, col3, col4 = st.columns(4)
col1.metric("Всего клиентов", f"{total:,}")
col2.metric("Ушли (отток)", f"{churned:,}")
col3.metric("Доля оттока", f"{churn_pct:.1f}%")
col4.metric("Средний возраст", f"{avg_age:.1f} лет")
st.markdown("---")
row1_col1, row1_col2 = st.columns(2)
row1_col1.subheader("Доля оттока по странам, %")
geo_churn = filtered_df.groupby("Geography")["Exited"].mean().mul(100).round(1)
row1_col1.bar_chart(geo_churn)
row1_col2.subheader("Доля оттока по количеству продуктов, %")
prod_churn = filtered_df.groupby("NumOfProducts")["Exited"].mean().mul(100).round(1)
row1_col2.bar_chart(prod_churn)
row2_col1, row2_col2 = st.columns(2)
row2_col1.subheader("Доля оттока по полу, %")
gender_churn = filtered_df.groupby("Gender")["Exited"].mean().mul(100).round(1)
row2_col1.bar_chart(gender_churn)
row2_col2.subheader("Доля оттока по активности, %")
active_churn = filtered_df.groupby("IsActiveMember")["Exited"].mean().mul(100).round(1)
active_churn.index = active_churn.index.map({0: "Неактивный (0)", 1: "Активный (1)"})
row2_col2.bar_chart(active_churn)
st.markdown("---")
st.subheader("Распределение возраста и баланса")
fig, axes = plt.subplots(1, 2, figsize=(14, 5))
sns.boxplot(data=filtered_df, x="Exited", y="Age", ax=axes[0], hue="Exited", palette="Set2", legend=False)
axes[0].set_title("Распределение Age по Exited")
sns.boxplot(data=filtered_df, x="Exited", y="Balance", ax=axes[1], hue="Exited", palette="Set2", legend=False)
axes[1].set_title("Распределение Balance по Exited")
plt.tight_layout()
st.pyplot(fig)
st.markdown("---")
st.subheader("Вывод по разведочному анализу (EDA)")
st.markdown("""
Дисбаланс классов: уходит около 20% клиентов, остаётся ~80%. При моделировании важнее ловить уходящих (Recall / F1), а не просто Accuracy.
Возраст (Age): ушедшие клиенты в среднем заметно старше (медиана ~45 лет против ~36 у оставшихся).
Количество продуктов (NumOfProducts): самый высокий отток среди клиентов с 3 и 4 продуктами (82.7% и 100%, но групп мало: 266 и 60 человек). С 1 продуктом уходит 27.7%, а с 2 продуктами — всего 7.6% (самая лояльная группа).
Активность (IsActiveMember): неактивные клиенты уходят почти в 2 раза чаще (26.9% против 14.3%).
География (Geography): Германия даёт сильный всплеск оттока — 32.4% против ~16% во Франции и Испании.
Пол (Gender): женщины уходят чаще мужчин (25.1% против 16.5%).
Баланс (Balance): среди ушедших меньше доля клиентов с нулевым балансом (24.6% против 39.1%). При ненулевом балансе медианы почти одинаковые (~120 тыс.), то есть важен сам факт «нулевого баланса», а не сумма.
Кредитная карта (HasCrCard): разницы практически нет (20.8% против 20.2%) — слабый признак.
""")