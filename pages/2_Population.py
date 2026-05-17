"""Dashboard: Population & Demographics."""

import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.data_loader import load_population, load_sources
from utils.theme import LAYOUT_DEFAULTS, INDIA_SAFFRON, INDIA_GREEN, INDIA_NAVY

st.set_page_config(page_title="Population", page_icon="👥", layout="wide")
st.title("👥 Population & Demographics")
st.caption("Source: World Bank Open Data (SP.POP.TOTL · SP.URB.TOTL.IN.ZS)")

df = load_population()

year_range = st.sidebar.slider(
    "Year range", int(df.year.min()), int(df.year.max()),
    (1960, 2023), step=1
)
df_f = df[(df.year >= year_range[0]) & (df.year <= year_range[1])]

latest = df.iloc[-1]
col1, col2, col3, col4 = st.columns(4)
col1.metric("Population (2023)", f"{latest.population_millions:.0f} M")
col2.metric("Urban Population", f"{latest.urban_pct:.1f}%")
col3.metric("Rural Population", f"{latest.rural_pct:.1f}%")
col4.metric("Population Growth Rate", f"{latest.population_growth_pct:.1f}%")

st.markdown("---")

# Chart 1: Population over time
fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.population_millions,
    mode="lines", fill="tozeroy",
    line=dict(color=INDIA_NAVY, width=2.5),
    fillcolor="rgba(0,0,128,0.1)",
    hovertemplate="<b>%{x}</b><br>Population: %{y:.1f} M<extra></extra>",
))
fig1.update_layout(
    **LAYOUT_DEFAULTS,
    title="India Total Population (Millions)",
    xaxis_title="Year", yaxis_title="Millions",
    height=400,
)
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Urban vs Rural split (stacked area)
fig2 = go.Figure()
fig2.add_trace(go.Scatter(
    x=df_f.year, y=df_f.urban_pct,
    mode="lines", name="Urban %",
    stackgroup="one",
    line=dict(color=INDIA_SAFFRON),
    hovertemplate="<b>%{x}</b><br>Urban: %{y:.1f}%<extra></extra>",
))
fig2.add_trace(go.Scatter(
    x=df_f.year, y=df_f.rural_pct,
    mode="lines", name="Rural %",
    stackgroup="one",
    line=dict(color=INDIA_GREEN),
    hovertemplate="<b>%{x}</b><br>Rural: %{y:.1f}%<extra></extra>",
))
fig2.update_layout(
    **LAYOUT_DEFAULTS,
    title="Urban vs Rural Population Share (%)",
    xaxis_title="Year", yaxis_title="Share (%)",
    height=380,
    yaxis=dict(range=[0, 100]),
)
st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Population growth rate
fig3 = go.Figure()
fig3.add_trace(go.Scatter(
    x=df_f.year, y=df_f.population_growth_pct,
    mode="lines+markers",
    line=dict(color="#d62728", width=2.5),
    marker=dict(size=5),
    hovertemplate="<b>%{x}</b><br>Growth: %{y:.2f}%<extra></extra>",
))
fig3.add_hline(y=1.0, line_dash="dash", line_color="#aaa",
               annotation_text="Replacement-level threshold ≈1%",
               annotation_position="top left")
fig3.update_layout(
    **LAYOUT_DEFAULTS,
    title="Annual Population Growth Rate (%)",
    xaxis_title="Year", yaxis_title="Growth Rate (%)",
    height=360,
)
st.plotly_chart(fig3, use_container_width=True)

with st.expander("View raw data"):
    st.dataframe(df_f.rename(columns={
        "year": "Year",
        "population_millions": "Population (M)",
        "urban_pct": "Urban (%)",
        "rural_pct": "Rural (%)",
        "population_growth_pct": "Growth Rate (%)",
    }), use_container_width=True, hide_index=True)

sources = load_sources()
st.markdown(f"**Data source:** {sources.get('population.csv', {}).get('description', '')}")
