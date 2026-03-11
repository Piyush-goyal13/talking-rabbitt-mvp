import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import ollama

st.set_page_config(page_title="Talking Rabbitt", layout="wide")

st.title("🐰 Talking Rabbitt")
st.caption("Talk to your business data")

# session memory
if "messages" not in st.session_state:
    st.session_state.messages = []

uploaded_file = st.file_uploader("Upload your CSV", type=["csv"])

if uploaded_file:

    df = pd.read_csv(uploaded_file)

    st.write("### Data Preview")
    st.dataframe(df)

    # display chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    prompt = st.chat_input("Ask a question about your data")

    if prompt:

        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("user"):
            st.write(prompt)

        # AI prompt
        system_prompt = f"""
        You are a data analyst.

        The dataset columns are:
        {df.columns.tolist()}

        User question:
        {prompt}

        Provide a simple explanation.
        """

        response = ollama.chat(
            model="phi3",
            messages=[{"role": "user", "content": system_prompt}]
        )

        answer = response["message"]["content"]

        with st.chat_message("assistant"):
            st.write(answer)

        st.session_state.messages.append({"role": "assistant", "content": answer})

        # simple auto chart
        numeric_cols = df.select_dtypes(include="number").columns

        if len(numeric_cols) > 0:

            col = numeric_cols[0]

            fig, ax = plt.subplots()
            df[col].plot(kind="line", ax=ax)
            st.pyplot(fig)