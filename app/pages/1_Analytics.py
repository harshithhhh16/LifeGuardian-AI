import streamlit as st
import pandas as pd

st.title("📊 AI Analytics Dashboard")

data = pd.DataFrame({
    "Day": [1,2,3,4,5],
    "Score": [2,1,-1,-2,3]
})

st.line_chart(data.set_index("Day"))

st.write("📈 Shows how risk changes over time")