import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from config import CLEAN_FILE

st.set_page_config(
    page_title="Crime Pattern Analytics",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
.stApp { background: #0b1020; color: #eef2ff; }
[data-testid="stSidebar"] { background: #11182b; }
.block-container { padding-top: 1.5rem; }
h1, h2, h3 { color: #f4f5ff !important; }
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #171f38, #20294a);
    border: 1px solid #303b61;
    padding: 18px 20px;
    border-radius: 14px;
}
[data-testid="stMetricLabel"] { color: #b9c4e4 !important; }
[data-testid="stMetricValue"] { color: #ffffff !important; }
div[data-testid="stDataFrame"] { border: 1px solid #303b61; border-radius: 10px; }
</style>
""", unsafe_allow_html=True)

st.title("Crime Pattern Analytics & Hotspot Explorer")
st.caption("Explore incident patterns across fictional areas and time periods.")

file_path = CLEAN_FILE
try:
    df = pd.read_csv(file_path)
except FileNotFoundError:
    st.error(f"Cleaned dataset not found: {file_path}")
    st.info("Run `python -m src.generate_data` and then `python -m src.clean_data` from the project folder.")
    st.stop()
except Exception as exc:
    st.error(f"Could not read the cleaned dataset: {exc}")
    st.stop()

required = {"incident_id", "incident_date", "incident_time", "area", "incident_type"}
missing = required - set(df.columns)
if missing:
    st.error("The cleaned dataset is missing required columns: " + ", ".join(sorted(missing)))
    st.stop()

df = df.copy()
df["incident_date"] = pd.to_datetime(df["incident_date"], errors="coerce")
# Accept both HH:MM and HH:MM:SS time formats.
time_text = df["incident_time"].astype(str).str.strip()
parsed_time = pd.to_datetime(time_text, format="%H:%M:%S", errors="coerce")
fallback_time = pd.to_datetime(time_text, format="%H:%M", errors="coerce")
df["hour"] = parsed_time.dt.hour.fillna(fallback_time.dt.hour)
df = df.dropna(subset=["incident_date", "area", "incident_type"]).copy()

if df.empty:
    st.warning("There are no valid records to display. Check the cleaned CSV file.")
    st.stop()

st.sidebar.header("Dashboard filters")
areas = ["All areas"] + sorted(df["area"].dropna().astype(str).unique().tolist())
selected_area = st.sidebar.selectbox("Area", areas)
categories = sorted(df["incident_type"].dropna().astype(str).unique().tolist())
selected_categories = st.sidebar.multiselect("Incident category", categories, default=categories)

min_date = df["incident_date"].min().date()
max_date = df["incident_date"].max().date()
date_range = st.sidebar.date_input("Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)

view = df.copy()
if selected_area != "All areas":
    view = view[view["area"].astype(str) == selected_area]
if selected_categories:
    view = view[view["incident_type"].astype(str).isin(selected_categories)]
else:
    view = view.iloc[0:0]

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:
    start_date, end_date = date_range
    view = view[view["incident_date"].dt.date.between(start_date, end_date)]

st.markdown("### Overview")
c1, c2, c3, c4 = st.columns(4)
c1.metric("Total incidents", f"{len(view):,}")
c2.metric("Areas covered", f"{view['area'].nunique():,}")
c3.metric("Incident categories", f"{view['incident_type'].nunique():,}")
c4.metric("Days represented", f"{view['incident_date'].dt.date.nunique():,}")

if view.empty:
    st.warning("No records match the selected filters. Change the filters in the sidebar.")
    st.stop()

left, right = st.columns([1.25, 1])
with left:
    st.markdown("### Incident trend by month")
    monthly = view.assign(month=view["incident_date"].dt.to_period("M").astype(str)).groupby("month").size().reset_index(name="Incidents")
    fig_month = px.bar(monthly, x="month", y="Incidents", color_discrete_sequence=["#8b7cff"])
    fig_month.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", xaxis_title="", yaxis_title="Incident count", margin=dict(l=10,r=10,t=20,b=10))
    st.plotly_chart(fig_month, use_container_width=True)

with right:
    st.markdown("### Incident category mix")
    category_counts = view["incident_type"].value_counts().rename_axis("Category").reset_index(name="Incidents")
    fig_cat = px.pie(category_counts, names="Category", values="Incidents", hole=0.58, color_discrete_sequence=["#8b7cff", "#36cfc9", "#f6bd60", "#f28482", "#78a1ff"])
    fig_cat.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=10,r=10,t=20,b=10), legend_title="")
    st.plotly_chart(fig_cat, use_container_width=True)

left, right = st.columns([1, 1.25])
with left:
    st.markdown("### Incidents by area")
    area_counts = view["area"].value_counts().sort_values().rename_axis("Area").reset_index(name="Incidents")
    fig_area = px.bar(area_counts, x="Incidents", y="Area", orientation="h", color_discrete_sequence=["#36cfc9"])
    fig_area.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)", xaxis_title="Incident count", yaxis_title="", margin=dict(l=10,r=10,t=20,b=10))
    st.plotly_chart(fig_area, use_container_width=True)

with right:
    st.markdown("### Area vs. time of day")
    heat = view.dropna(subset=["hour"]).pivot_table(index="area", columns="hour", values="incident_id", aggfunc="count", fill_value=0)
    fig_heat = px.imshow(heat, aspect="auto", color_continuous_scale="Purples", labels=dict(x="Hour of day", y="Area", color="Incidents"))
    fig_heat.update_layout(template="plotly_dark", paper_bgcolor="rgba(0,0,0,0)", margin=dict(l=10,r=10,t=20,b=10))
    st.plotly_chart(fig_heat, use_container_width=True)

st.markdown("### Incident records")
display_cols = [col for col in ["incident_id", "incident_date", "incident_time", "area", "incident_type", "source"] if col in view.columns]
st.dataframe(view[display_cols].sort_values("incident_date", ascending=False), use_container_width=True, hide_index=True)

st.caption("Educational demonstration using simulated incident records. Counts describe this dataset only; they are not population-adjusted crime rates or evidence of real-world risk.")
