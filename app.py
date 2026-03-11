import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("🐰 Talking Rabbitt - Talk to Your Data")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.write("Data Preview")
    st.dataframe(df)

    question = st.text_input("Ask a question about your data")

    if question:

        if "highest" in question.lower():

            result = df.groupby("region")["revenue"].sum()

            region = result.idxmax()
            value = result.max()

            st.write(f"Highest revenue region: **{region}** with {value}")

            fig, ax = plt.subplots()
            result.plot(kind="bar", ax=ax)
            st.pyplot(fig)

        elif "trend" in question.lower():

            fig, ax = plt.subplots()
            df["revenue"].plot(kind="line", ax=ax)
            st.pyplot(fig)

        else:
            st.write("Try asking: 'Which region generated highest revenue?'")