"""Dashboard: GDP & Economic Growth."""

import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.data_loader import load_gdp, load_sources
from utils.theme import LAYOUT_DEFAULTS, INDIA_SAFFRON, INDIA_GREEN, INDIA_NAVY, KEY_EVENTS, ANNOTATION_STYLE

st.set_page_config(page_title="GDP & Growth", page_icon="📈", layout="wide")
st.title("📈 GDP & Economic Growth")
st.caption("Source: World Bank Open Data (NY.GDP.MKTP.CD · NY.GDP.MKTP.KD.ZG · NY.GDP.PCAP.CD)")

df = load_gdp()

# --- Sidebar filters ---
st.sidebar.header("Filters")
year_range = st.sidebar.slider(
    "Year range", int(df.year.min()), int(df.year.max()),
    (1960, 2023), step=1
)
show_events = st.sidebar.checkbox("Show key economic events", value=True)

df_f = df[(df.year >= year_range[0]) & (df.year <= year_range[1])]

# --- KPI cards ---
latest = df.iloc[-1]
prev = df.iloc[-2]
col1, col2, col3, col4 = st.columns(4)
col1.metric("GDP (2023)", f"${latest.gdp_usd_bn:.0f} bn",
            f"{latest.gdp_usd_bn - prev.gdp_usd_bn:+.0f} bn YoY")
col2.metric("GDP Growth (2023)", f"{latest.gdp_growth_pct:.1f}%")
col3.metric("GDP per Capita (2023)", f"${latest.gdp_per_capita_usd:,.0f}",
            f"{latest.gdp_per_capita_usd - prev.gdp_per_capita_usd:+.0f} YoY")
col4.metric("GDP (1960)", f"${df.iloc[0].gdp_usd_bn:.0f} bn", "baseline")

st.markdown("---")

# --- Chart 1: GDP absolute ---
fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.gdp_usd_bn,
    mode="lines+markers", name="GDP (USD bn)",
    line=dict(color=INDIA_NAVY, width=2.5),
    marker=dict(size=4),
    hovertemplate="<b>%{x}</b><br>GDP: $%{y:.1f} bn<extra></extra>",
))
if show_events:
    for yr, label in KEY_EVENTS:
        if year_range[0] <= yr <= year_range[1]:
            row = df[df.year == yr]
            if not row.empty:
                fig1.add_vline(x=yr, line_dash="dot", line_color="#aaa", line_width=1)
                fig1.add_annotation(
                    x=yr, y=row.gdp_usd_bn.values[0],
                    text=label, textangle=-60, **ANNOTATION_STYLE,
                    ax=30, ay=-60,
                )
fig1.update_layout(
    **LAYOUT_DEFAULTS,
    title="India GDP at Current USD (Billions)",
    xaxis_title="Year", yaxis_title="USD Billions",
    height=420,
)
st.plotly_chart(fig1, use_container_width=True)

# --- Chart 2: GDP Growth rate ---
df_g = df_f.dropna(subset=["gdp_growth_pct"])
colors = [INDIA_GREEN if v >= 0 else "#d62728" for v in df_g.gdp_growth_pct]

fig2 = go.Figure()
fig2.add_trace(go.Bar(
    x=df_g.year, y=df_g.gdp_growth_pct,
    marker_color=colors, name="GDP Growth %",
    hovertemplate="<b>%{x}</b><br>Growth: %{y:.1f}%<extra></extra>",
))
fig2.add_hline(y=0, line_color="#333", line_width=1)
fig2.add_hline(y=7, line_dash="dash", line_color=INDIA_SAFFRON,
               annotation_text="7% aspirational threshold",
               annotation_position="top right")
fig2.update_layout(
    **LAYOUT_DEFAULTS,
    title="India Real GDP Growth Rate (Annual %)",
    xaxis_title="Year", yaxis_title="Growth %",
    height=380,
)
st.plotly_chart(fig2, use_container_width=True)

# --- Chart 3: GDP per capita ---
fig3 = go.Figure()
fig3.add_trace(go.Scatter(
    x=df_f.year, y=df_f.gdp_per_capita_usd,
    mode="lines", name="GDP per Capita",
    fill="tozeroy",
    line=dict(color=INDIA_SAFFRON, width=2.5),
    fillcolor="rgba(255,153,51,0.15)",
    hovertemplate="<b>%{x}</b><br>Per Capita: $%{y:,.0f}<extra></extra>",
))
fig3.update_layout(
    **LAYOUT_DEFAULTS,
    title="India GDP per Capita (Current USD)",
    xaxis_title="Year", yaxis_title="USD",
    height=380,
)
st.plotly_chart(fig3, use_container_width=True)

# --- Data table ---
with st.expander("View raw data"):
    st.dataframe(
        df_f[["year", "gdp_usd_bn", "gdp_growth_pct", "gdp_per_capita_usd"]]
        .rename(columns={
            "year": "Year",
            "gdp_usd_bn": "GDP (USD bn)",
            "gdp_growth_pct": "GDP Growth (%)",
            "gdp_per_capita_usd": "GDP per Capita (USD)",
        }),
        use_container_width=True,
        hide_index=True,
    )

sources = load_sources()
st.markdown(f"**Data source:** {sources.get('gdp.csv', {}).get('description', '')}")
