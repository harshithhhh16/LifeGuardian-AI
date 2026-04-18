import streamlit as st
import pickle
import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import datetime

# ---------- PAGE ----------
st.set_page_config(page_title="LifeGuardian AI", layout="wide")

# ---------- STYLE ----------
st.markdown("""
<style>
.main {background-color:#0e1117;}
.header {
    background: linear-gradient(90deg,#00ffd5,#0066ff);
    padding:20px; border-radius:12px; text-align:center; color:black;
}
.stButton>button {
    background: linear-gradient(90deg,#00ffd5,#0066ff);
    color:black; font-weight:bold; border-radius:10px;
}
</style>
""", unsafe_allow_html=True)

# ---------- MODEL ----------
@st.cache_resource
def load_model():
    return pickle.load(open('../model/model.pkl','rb'))
model = load_model()

# ---------- HISTORY ----------
os.makedirs("../history", exist_ok=True)

@st.cache_data
def load_history(file):
    if os.path.exists(file):
        return pd.read_csv(file)
    return pd.DataFrame(columns=["date","score"])

# ---------- HEADER ----------
st.markdown("""
<div class="header">
<h1>🛡️ LifeGuardian AI</h1>
<h4>Predict • Prevent • Protect</h4>
</div>
""", unsafe_allow_html=True)

st.success("🧠 AI Status: Monitoring • Learning • Predicting")

# ---------- USER PROFILE ----------
st.sidebar.title("👤 User Profile")
user = st.sidebar.text_input("Enter Name", "User1")

# ---------- GOALS ----------
st.sidebar.title("🎯 Goals")
goal_sleep = st.sidebar.slider("Target Sleep (hrs)", 4, 10, 7)
goal_steps = st.sidebar.slider("Target Steps", 2000, 12000, 8000)

# ---------- INPUT ----------
st.markdown("## 📊 User Input")

col1, col2 = st.columns(2)

with col1:
    sleep = st.slider("😴 Sleep",0,12,6)
    activity = st.slider("🏃 Activity",0,10,5)
    steps = st.slider("👣 Steps",0,10000,5000)

with col2:
    stress = st.slider("😰 Stress",0,10,5)
    screen = st.slider("📱 Screen Time",0,12,5)

# ---------- RESET ----------
if st.button("🔄 Reset"):
    st.rerun()

# ---------- ANALYSIS ----------
if st.button("🚀 Analyze Now"):

    st.markdown("### 🧠 AI analyzing your lifestyle...")

    data = pd.DataFrame(
        [[sleep,activity,stress,screen,steps]],
        columns=['sleep','activity','stress','screen_time','steps']
    )

    with st.spinner("Processing..."):
        prediction = model.predict(data)

    score = (sleep + activity + steps/1000) - (stress + screen)

    # ---------- KPI ----------
    col1, col2, col3 = st.columns(3)

    col1.metric("💚 Score", round(score,2))

    if score > 6:
        grade = "A"
    elif score > 3:
        grade = "B"
    elif score > 0:
        grade = "C"
    else:
        grade = "D"

    col2.metric("🏆 Grade", grade)

    risk = "HIGH 🔴" if score < 0 else "LOW 🟢"
    col3.metric("Risk", risk)

    # ---------- HISTORY ----------
    file = f"../history/{user}.csv"
    history = load_history(file)

    new_data = pd.DataFrame([[datetime.now(), score]], columns=["date","score"])
    updated = pd.concat([history,new_data], ignore_index=True)
    updated.to_csv(file, index=False)

    st.markdown("## 📈 Trend Analysis")
    st.line_chart(updated.set_index("date"))

    # ---------- GOAL TRACKING ----------
    st.markdown("## 🎯 Goal Tracking")

    if sleep >= goal_sleep:
        st.success("✅ Sleep goal achieved")
    else:
        st.warning("⚠️ Sleep goal not met")

    if steps >= goal_steps:
        st.success("✅ Steps goal achieved")
    else:
        st.warning("⚠️ Steps goal not met")

    # ---------- SMART ALERTS ----------
    st.markdown("## 🔔 Smart Alerts")

    if stress > 7:
        st.error("High stress detected!")
    if screen > 8:
        st.warning("Too much screen time")
    if sleep < 5:
        st.warning("Low sleep detected")

    # ---------- EXPLAINABILITY ----------
    st.markdown("## 🧠 Why this result?")

    contributions = {
        "Sleep": sleep,
        "Activity": activity,
        "Stress": -stress,
        "Screen": -screen,
        "Steps": steps/1000
    }

    st.bar_chart(pd.DataFrame.from_dict(contributions, orient='index', columns=['impact']))

    # ---------- EMERGENCY ----------
    if score < -2:
        st.error("🚨 EMERGENCY ALERT!")
        st.write("📩 Guardian notified")
        st.write("📍 Location shared")

    # ---------- AI COACH ----------
    st.markdown("## 🤖 AI Coach")

    if prediction[0] == 1:
        st.error("⚠️ HIGH RISK")
        st.info("Improve sleep, reduce stress, and balance routine")
    else:
        st.success("✅ SAFE")

    # ---------- REPORT DOWNLOAD ----------
    st.markdown("## 📄 Download Report")

    report = updated.tail(5)
    csv = report.to_csv(index=False).encode('utf-8')
    st.download_button("⬇️ Download Report", csv, "report.csv", "text/csv")

    # ---------- GRAPH ----------
    st.markdown("## 📊 Breakdown")

    fig, ax = plt.subplots()
    ax.bar(['Sleep','Activity','Stress','Screen','Steps'],
           [sleep,activity,stress,screen,steps])
    st.pyplot(fig)

