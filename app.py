
import streamlit as st
import joblib

# Загружаем обученную модель
model = joblib.load("model/best_model.pkl")

# Настройки страницы
st.set_page_config(
    page_title="Phishing Detector",
    page_icon="🛡️",
    layout="centered"
)

# Заголовок
st.title("🛡️ Phishing Detector")
st.subheader("Система обнаружения подозрительных сообщений")

st.write(
    "Введите текст сообщения, чтобы проверить, "
    "содержит ли оно признаки мошенничества."
)

# Предупреждение об ограничениях
st.warning(
    "Первая версия системы обучена на англоязычных сообщениях. "
    "Результаты для русского языка не проверены. "
    "Отсутствие признаков мошенничества не гарантирует безопасность сообщения."
)

# Поле для ввода
message = st.text_area(
    "Текст сообщения:",
    placeholder="Введите или вставьте сообщение сюда...",
    height=180
)

# Кнопка проверки
if st.button("Проверить сообщение", type="primary"):
    if not message.strip():
        st.warning("Сначала введите текст сообщения.")
    else:
        prediction = model.predict([message])[0]
        probabilities = model.predict_proba([message])[0]

        scam_index = list(model.classes_).index(1)
        scam_score = probabilities[scam_index] * 100

        st.divider()
        st.subheader("Результат анализа")

        if prediction == 1:
            st.error("⚠️ Возможное мошенничество!")
        else:
            st.success(
                "Явных признаков мошенничества не обнаружено."
            )

        st.metric(
            label="Оценка модели для класса Scam",
            value=f"{scam_score:.2f}%"
        )

        st.caption(
            "Эта оценка отражает работу модели, "
            "а не подтверждённую вероятность мошенничества."
        )

st.divider()
st.caption("Учебный проект по информатике")
