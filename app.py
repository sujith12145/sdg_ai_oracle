import streamlit as st
import joblib
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
import plotly.express as px
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
import plotly.graph_objects as go
import requests
def fetch_nasa_data():
    api_key = "aj7O4fWrNd1LUR4lt6O1inu9PSqp3loG9vHNCnlS"
    url = f"https://api.nasa.gov/planetary/apod?api_key={api_key}"
    
    response = requests.get(url)
    data = response.json()
    
    return data

# Load model
model = joblib.load("sdg_model.pkl")

st.set_page_config(page_title="SDG AI Oracle", layout="wide")

# --- LOGIN SYSTEM ---
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False

if not st.session_state.authenticated:
    st.title("🔒 Login Required")
    
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    
    if st.button("Login"):
        if username == "admin" and password == "password123":
            st.session_state.authenticated = True
            st.rerun()
        else:
            st.error("Invalid Username or Password")
    
    st.stop() # Prevents the rest of the app from running if not authenticated
# --------------------

# Dark Style
st.markdown("""
    <style>
    body {
        background-color: #0E1117;
        color: white;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🌍 SDG-AI Oracle 2030")

sdg_goal = st.selectbox(
    "Select SDG Goal",
    ["SDG 6 - Clean Water",
     "SDG 7 - Affordable & Clean Energy",
     "SDG 11 - Sustainable Cities",
     "SDG 12 - Responsible Consumption",
     "SDG 13 - Climate Action"]
)

st.markdown(f"### 🎯 Currently Analyzing: {sdg_goal}")

st.subheader("AI-Powered Sustainability Outcome Simulator")

st.markdown("Simulate policy changes and predict SDG achievement probability.")

# Country selector (demo purpose)
country = st.selectbox("Select Country", ["India", "USA", "Germany", "Brazil", "Japan"])

col1, col2 = st.columns(2)

with col1:
    gdp = st.slider("GDP per Capita", 1000, 10000, 4000)
    renewable = st.slider("Renewable Energy (%)", 0, 100, 30)
    water = st.slider("Water Access (%)", 0, 100, 70)

with col2:
    recycling = st.slider("Recycling Rate (%)", 0, 100, 30)
    co2 = st.slider("CO2 Emissions (tons per capita)", 1.0, 10.0, 5.0)

# Prediction
input_data = np.array([[gdp, renewable, water, recycling, co2]])
prediction = model.predict(input_data)[0]

# Convert to probability (scaled)
probability = min(max(prediction, 0), 100)

if probability >= 85:
    achievement_status = "Likely to Achieve SDG by 2030"
elif probability >= 70:
    achievement_status = "Borderline Achievement Risk"
else:
    achievement_status = "Unlikely to Achieve SDG by 2030"

st.markdown(f"### 📊 AI Classification: {achievement_status}")

# Risk level
if probability >= 80:
    risk = "🟢 On Track"
elif probability >= 60:
    risk = "🟡 Moderate Risk"
else:
    risk = "🔴 High Risk"

st.markdown("---")

col3, col4 = st.columns(2)

with col3:
    st.metric("Predicted SDG Score (2030)", f"{probability:.2f} / 100")

with col4:
    st.metric("Risk Level", risk)

st.markdown("---")


st.markdown("## 🎯 SDG Achievement Gauge")

fig_gauge = go.Figure(go.Indicator(
    mode="gauge+number",
    value=probability,
    title={'text': "SDG Achievement Probability"},
    gauge={
        'axis': {'range': [0, 100]},
        'bar': {'color': "green"},
        'steps': [
            {'range': [0, 60], 'color': "red"},
            {'range': [60, 80], 'color': "yellow"},
            {'range': [80, 100], 'color': "lightgreen"}
        ],
    }
))

st.plotly_chart(fig_gauge)
st.markdown("## 🛰 Live Satellite Data Feed")

if st.button("Fetch NASA Satellite Data"):
    nasa_data = fetch_nasa_data()
    
    st.write("Title:", nasa_data["title"])
    st.image(nasa_data["url"])
    st.write(nasa_data["explanation"])

# Future Forecast Simulation
years = list(range(2024, 2031))
forecast = []

base = probability
for i in range(len(years)):
    growth = (renewable * 0.05 + recycling * 0.03 - co2 * 0.5) * (i/6)
    forecast.append(base + growth)

fig, ax = plt.subplots()
ax.plot(years, forecast)
ax.set_xlabel("Year")
ax.set_ylabel("Projected SDG Score")
ax.set_title("Forecasted SDG Achievement Trend till 2030")

st.pyplot(fig)

st.markdown("## 📈 Policy Sensitivity Analysis")

renewable_range = list(range(0, 101, 10))
sensitivity_scores = []

for r in renewable_range:
    test_input = np.array([[gdp, r, water, recycling, co2]])
    score = model.predict(test_input)[0]
    sensitivity_scores.append(score)

fig2, ax2 = plt.subplots()
ax2.plot(renewable_range, sensitivity_scores)
ax2.set_xlabel("Renewable Energy %")
ax2.set_ylabel("Predicted SDG Score")
ax2.set_title("Impact of Renewable Energy on SDG Achievement")

st.pyplot(fig2)

st.markdown("---")
st.markdown(f"🌎 Country Selected: **{country}**")
st.markdown("🔮 This AI engine forecasts sustainability outcomes under different policy scenarios.")
st.markdown("## 🌎 Global SDG Risk Heatmap")

# Sample demo data
heatmap_data = pd.DataFrame({
    "country": ["India", "USA", "Germany", "Brazil", "Japan"],
    "sdg_score": [65, 78, 85, 60, 82]
})




st.markdown("## 🧠 AI Policy Recommendation")

recommendations = []

if renewable < 40:
    recommendations.append("Increase renewable energy investments.")
if recycling < 35:
    recommendations.append("Improve national recycling programs.")
if co2 > 5:
    recommendations.append("Implement stricter carbon emission regulations.")
if water < 75:
    recommendations.append("Expand clean water access infrastructure.")

if len(recommendations) == 0:
    st.success("Current policy trajectory is strong. Maintain sustainability momentum.")
else:
    for rec in recommendations:
        st.warning(rec)

fig_map = px.choropleth(
    heatmap_data,
    locations="country",
    locationmode="country names",
    color="sdg_score",
    color_continuous_scale="RdYlGn",
    title="Global SDG Achievement Risk Map"
)

st.plotly_chart(fig_map)
st.markdown("## 🌱 Carbon Reduction Optimizer")

if co2 > 4:
    suggested_reduction = co2 * 0.2
    new_co2 = co2 - suggested_reduction

    optimized_input = np.array([[gdp, renewable+10, water, recycling+5, new_co2]])
    optimized_score = model.predict(optimized_input)[0]

    st.info(f"If CO2 is reduced by 20% and renewables increase by 10%, SDG Score could improve to {optimized_score:.2f}")
else:
    st.success("Carbon emissions are already at a sustainable level.")


from io import BytesIO

st.markdown("## 📄 Generate Sustainability Report")

if st.button("Download Report"):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()
    elements = []

    elements.append(Paragraph("SDG AI Oracle Report", styles["Title"]))
    elements.append(Spacer(1, 12))
    elements.append(Paragraph(f"Country: {country}", styles["Normal"]))
    elements.append(Paragraph(f"Predicted SDG Score: {probability:.2f}", styles["Normal"]))
    elements.append(Paragraph(f"Risk Level: {risk}", styles["Normal"]))
    elements.append(Spacer(1, 12))

    elements.append(Paragraph("AI Recommendations:", styles["Heading2"]))

    for rec in recommendations:
        elements.append(Paragraph(rec, styles["Normal"]))

    doc.build(elements)

    st.download_button(
        label="Click to Download",
        data=buffer.getvalue(),
        file_name="SDG_Report.pdf",
        mime="application/pdf"
    )

st.markdown("## 📝 Executive Sustainability Summary")

summary = f"""
For {country}, under the selected policy configuration for {sdg_goal},
the predicted SDG achievement score for 2030 is {probability:.2f}.
The current trajectory indicates: {achievement_status}.
Key intervention priorities include:
"""

st.write(summary)

for rec in recommendations:
    st.write("- " + rec)
