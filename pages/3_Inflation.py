"""Dashboard: Inflation (CPI & WPI)."""

import streamlit as st
import plotly.graph_objects as go
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.data_loader import load_inflation, load_sources
from utils.theme import LAYOUT_DEFAULTS, INDIA_SAFFRON, INDIA_NAVY, INDIA_GREEN, KEY_EVENTS, ANNOTATION_STYLE

st.set_page_config(page_title="Inflation", page_icon="💸", layout="wide")
st.title("💸 Inflation — CPI & WPI")
st.caption("Source: World Bank (FP.CPI.TOTL.ZG) · RBI Handbook of Statistics")

df = load_inflation()

year_range = st.sidebar.slider(
    "Year range", int(df.year.min()), int(df.year.max()),
    (1960, 2023), step=1
)
show_events = st.sidebar.checkbox("Show key economic events", value=True)
df_f = df[(df.year >= year_range[0]) & (df.year <= year_range[1])]

latest = df.dropna(subset=["cpi_inflation_pct"]).iloc[-1]
avg_cpi = df_f["cpi_inflation_pct"].mean()

col1, col2, col3, col4 = st.columns(4)
col1.metric("CPI Inflation (2023)", f"{latest.cpi_inflation_pct:.1f}%")
col2.metric("WPI Inflation (2023)", f"{latest.wpi_inflation_pct:.1f}%")
col3.metric(f"Avg CPI ({year_range[0]}–{year_range[1]})", f"{avg_cpi:.1f}%")
col4.metric("RBI Target Band", "2–6%", "Flexible IT framework")

st.markdown("---")

# Chart 1: CPI & WPI dual lines
fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.cpi_inflation_pct,
    mode="lines+markers", name="CPI Inflation %",
    line=dict(color=INDIA_SAFFRON, width=2.5),
    marker=dict(size=4),
    hovertemplate="<b>%{x}</b><br>CPI: %{y:.1f}%<extra></extra>",
))
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.wpi_inflation_pct,
    mode="lines+markers", name="WPI Inflation %",
    line=dict(color=INDIA_NAVY, width=2.5, dash="dash"),
    marker=dict(size=4),
    hovertemplate="<b>%{x}</b><br>WPI: %{y:.1f}%<extra></extra>",
))
# RBI target band shading (post-2016)
if year_range[1] >= 2016:
    fig1.add_hrect(y0=2, y1=6, fillcolor="rgba(19,136,8,0.08)",
                   line_width=0, annotation_text="RBI target band (2–6%)",
                   annotation_position="top right")
if show_events:
    for yr, label in KEY_EVENTS:
        if year_range[0] <= yr <= year_range[1]:
            row = df[df.year == yr]
            if not row.empty and not row.cpi_inflation_pct.isna().all():
                fig1.add_vline(x=yr, line_dash="dot", line_color="#bbb", line_width=1)
fig1.add_hline(y=0, line_color="#333", line_width=0.8)
fig1.update_layout(
    **LAYOUT_DEFAULTS,
    title="CPI & WPI Inflation Rate (%)",
    xaxis_title="Year", yaxis_title="Inflation %",
    height=420,
)
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Decade-average CPI bar chart
df["decade"] = (df.year // 10) * 10
decade_avg = df.groupby("decade")["cpi_inflation_pct"].mean().reset_index()
decade_avg.columns = ["decade", "avg_cpi"]
decade_avg = decade_avg[decade_avg.decade >= 1960]

fig2 = go.Figure(go.Bar(
    x=decade_avg.decade.astype(str) + "s",
    y=decade_avg.avg_cpi.round(1),
    marker_color=INDIA_SAFFRON,
    text=decade_avg.avg_cpi.round(1).astype(str) + "%",
    textposition="outside",
    hovertemplate="<b>%{x}</b><br>Avg CPI: %{y:.1f}%<extra></extra>",
))
fig2.update_layout(
    **LAYOUT_DEFAULTS,
    title="Average CPI Inflation by Decade (%)",
    xaxis_title="Decade", yaxis_title="Average CPI %",
    height=360,
)
st.plotly_chart(fig2, use_container_width=True)

with st.expander("View raw data"):
    st.dataframe(df_f[["year", "cpi_inflation_pct", "wpi_inflation_pct"]].rename(columns={
        "year": "Year", "cpi_inflation_pct": "CPI (%)", "wpi_inflation_pct": "WPI (%)",
    }), use_container_width=True, hide_index=True)

sources = load_sources()
st.markdown(f"**Data source:** {sources.get('inflation.csv', {}).get('description', '')}")
