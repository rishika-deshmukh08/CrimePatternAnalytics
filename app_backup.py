import streamlit as st
import pandas as pd
import plotly.express as px
from config import CLEAN_FILE, SUMMARY_FILE

st.set_page_config(page_title="Crime Pattern Analytics", page_icon="📊", layout="wide")
st.title("Crime Pattern Analytics & Hotspot Explorer")
st.warning(
    "Educational demonstration using fictional synthetic records only. "
    "Counts are not crime rates or proof of risk. Do not use this dashboard for enforcement decisions."
)

if not CLEAN_FILE.exists() or not SUMMARY_FILE.exists():
    st.info("First generate and clean the sample data. Run: python -m src.generate_data then python -m src.clean_data")
    st.stop()

df = pd.read_csv(CLEAN_FILE)
summary = pd.read_csv(SUMMARY_FILE)
areas = ["All"] + sorted(df["area"].dropna().unique().tolist())
selected = st.selectbox("Choose a fictional area", areas)
view = df if selected == "All" else df[df["area"] == selected]

c1, c2, c3 = st.columns(3)
c1.metric("Synthetic records", f"{len(view):,}")
c2.metric("Fictional areas", view["area"].nunique())
c3.metric("Incident categories", view["incident_type"].nunique())

st.subheader("Reported incidents by fictional area")
area_counts = view.groupby("area").size().reset_index(name="reported_incident_count")
st.plotly_chart(px.bar(area_counts, x="area", y="reported_incident_count",
                       title="Counts in synthetic data"), width="stretch")

st.subheader("Reported incidents by hour")
hour_counts = view.groupby("incident_time").size().reset_index(name="count")
view["hour"] = pd.to_datetime(view["incident_time"], format="%H:%M:%S").dt.hour
hour_counts = view.groupby("hour").size().reset_index(name="reported_incident_count").sort_values("hour")
st.plotly_chart(px.line(hour_counts, x="hour", y="reported_incident_count",
                        markers=True, title="Synthetic incident counts by hour"),
                width="stretch")

st.subheader("Area and hour pattern")
heat = view.groupby(["area", "hour"]).size().reset_index(name="reported_incident_count")
pivot = heat.pivot(index="area", columns="hour", values="reported_incident_count").fillna(0)
st.plotly_chart(px.imshow(pivot, aspect="auto", labels=dict(x="Hour of day", y="Fictional area",
                                                           color="Reported count"),
                          title="Exploratory area/time count heatmap"),
                width="stretch")

st.subheader("Sample records")
st.dataframe(view.drop(columns=["hour"], errors="ignore").head(100), width="stretch")
st.caption("Synthetic coordinates are placeholders and are not mapped to actual places.")
