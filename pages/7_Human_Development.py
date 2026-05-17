"""Dashboard: Human Development & Poverty."""

import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.data_loader import load_hdi, load_sources
from utils.theme import LAYOUT_DEFAULTS, INDIA_SAFFRON, INDIA_GREEN, INDIA_NAVY

st.set_page_config(page_title="Human Development", page_icon="🏥", layout="wide")
st.title("🏥 Human Development & Poverty")
st.caption("Source: UNDP Human Development Reports · World Bank PovcalNet / Poverty & Inequality Platform")

df = load_hdi()

year_range = st.sidebar.slider(
    "Year range", int(df.year.min()), int(df.year.max()),
    (1990, 2023), step=1
)
df_f = df[(df.year >= year_range[0]) & (df.year <= year_range[1])]

latest = df.iloc[-1]
first = df.iloc[0]
col1, col2, col3, col4, col5 = st.columns(5)
col1.metric("HDI (2023)", f"{latest.hdi_index:.3f}",
            f"+{latest.hdi_index - first.hdi_index:.3f} since 1990")
col2.metric("Poverty Headcount", f"{latest.poverty_headcount_pct:.1f}%",
            f"{latest.poverty_headcount_pct - first.poverty_headcount_pct:.1f}pp since 1990")
col3.metric("Literacy Rate", f"{latest.literacy_rate_pct:.1f}%")
col4.metric("Life Expectancy", f"{latest.life_expectancy:.1f} yrs")
col5.metric("Infant Mortality", f"{latest.infant_mortality_per1000:.0f} / 1,000",
            f"{latest.infant_mortality_per1000 - first.infant_mortality_per1000:.0f} since 1990")

st.markdown("---")

# Chart 1: HDI trend
fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.hdi_index,
    mode="lines+markers", name="HDI",
    line=dict(color=INDIA_NAVY, width=2.5),
    fill="tozeroy",
    fillcolor="rgba(0,0,128,0.08)",
    hovertemplate="<b>%{x}</b><br>HDI: %{y:.3f}<extra></extra>",
))
# HDI category thresholds
fig1.add_hline(y=0.550, line_dash="dot", line_color="#aaa",
               annotation_text="Medium HDI lower bound (0.550)", annotation_position="top left")
fig1.add_hline(y=0.700, line_dash="dot", line_color=INDIA_GREEN,
               annotation_text="High HDI threshold (0.700)", annotation_position="top left")
fig1.update_layout(
    **LAYOUT_DEFAULTS,
    title="UNDP Human Development Index",
    xaxis_title="Year", yaxis_title="HDI (0–1)",
    height=400,
    yaxis=dict(range=[0.38, 0.75]),
)
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Poverty headcount
fig2 = go.Figure()
fig2.add_trace(go.Bar(
    x=df_f.year, y=df_f.poverty_headcount_pct,
    marker_color=INDIA_SAFFRON,
    hovertemplate="<b>%{x}</b><br>Poverty: %{y:.1f}%<extra></extra>",
))
fig2.update_layout(
    **LAYOUT_DEFAULTS,
    title="Poverty Headcount Ratio — below $2.15/day PPP (%)",
    xaxis_title="Year", yaxis_title="% of Population",
    height=360,
)
st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Multi-indicator panel
fig3 = make_subplots(
    rows=1, cols=3,
    subplot_titles=("Literacy Rate (%)", "Life Expectancy (Years)", "Infant Mortality (per 1,000)"),
)
fig3.add_trace(go.Scatter(
    x=df_f.year, y=df_f.literacy_rate_pct,
    mode="lines+markers", name="Literacy",
    line=dict(color=INDIA_GREEN, width=2),
), row=1, col=1)
fig3.add_trace(go.Scatter(
    x=df_f.year, y=df_f.life_expectancy,
    mode="lines+markers", name="Life Expectancy",
    line=dict(color=INDIA_NAVY, width=2),
), row=1, col=2)
fig3.add_trace(go.Scatter(
    x=df_f.year, y=df_f.infant_mortality_per1000,
    mode="lines+markers", name="Infant Mortality",
    line=dict(color="#d62728", width=2),
), row=1, col=3)
fig3.update_layout(
    **LAYOUT_DEFAULTS,
    title_text="Social Development Indicators",
    showlegend=False,
    height=360,
)
st.plotly_chart(fig3, use_container_width=True)

with st.expander("View raw data"):
    st.dataframe(df_f.rename(columns={
        "year": "Year",
        "hdi_index": "HDI",
        "poverty_headcount_pct": "Poverty (%)",
        "literacy_rate_pct": "Literacy (%)",
        "life_expectancy": "Life Exp (yrs)",
        "infant_mortality_per1000": "Infant Mortality (per 1k)",
    }), use_container_width=True, hide_index=True)

sources = load_sources()
st.markdown(f"**Data source:** {sources.get('hdi_poverty.csv', {}).get('description', '')}")
