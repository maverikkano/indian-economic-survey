"""Dashboard: Fiscal Position."""

import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.data_loader import load_fiscal, load_sources
from utils.theme import LAYOUT_DEFAULTS, INDIA_SAFFRON, INDIA_GREEN, INDIA_NAVY

st.set_page_config(page_title="Fiscal Position", page_icon="🏛️", layout="wide")
st.title("🏛️ Fiscal Position")
st.caption("Source: Ministry of Finance India · RBI · CAG India · Union Budget documents")

df = load_fiscal()

year_range = st.sidebar.slider(
    "Year range", int(df.year.min()), int(df.year.max()),
    (1991, 2023), step=1
)
df_f = df[(df.year >= year_range[0]) & (df.year <= year_range[1])]

latest = df.iloc[-1]
col1, col2, col3, col4 = st.columns(4)
col1.metric("Fiscal Deficit (2023)", f"{latest.fiscal_deficit_pct_gdp:.1f}% of GDP")
col2.metric("Revenue Deficit (2023)", f"{latest.revenue_deficit_pct_gdp:.1f}% of GDP")
col3.metric("Tax-to-GDP (2023)", f"{latest.tax_gdp_ratio_pct:.1f}%")
col4.metric("Govt Expenditure (2023)", f"{latest.govt_expenditure_pct_gdp:.1f}% of GDP")

st.markdown("---")

# Chart 1: Fiscal & Revenue deficit
fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.fiscal_deficit_pct_gdp,
    mode="lines+markers", name="Fiscal Deficit",
    line=dict(color="#d62728", width=2.5),
    hovertemplate="<b>%{x}</b><br>Fiscal Deficit: %{y:.1f}% of GDP<extra></extra>",
))
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.revenue_deficit_pct_gdp,
    mode="lines+markers", name="Revenue Deficit",
    line=dict(color=INDIA_SAFFRON, width=2.5, dash="dash"),
    hovertemplate="<b>%{x}</b><br>Revenue Deficit: %{y:.1f}% of GDP<extra></extra>",
))
# FRBM target lines
fig1.add_hline(y=3.0, line_dash="dot", line_color=INDIA_GREEN,
               annotation_text="FRBM target: 3% fiscal deficit",
               annotation_position="top right")
fig1.update_layout(
    **LAYOUT_DEFAULTS,
    title="Fiscal & Revenue Deficit (% of GDP)",
    xaxis_title="Year", yaxis_title="% of GDP",
    height=420,
)
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Tax-to-GDP ratio
fig2 = go.Figure()
fig2.add_trace(go.Bar(
    x=df_f.year, y=df_f.tax_gdp_ratio_pct,
    marker_color=INDIA_NAVY,
    hovertemplate="<b>%{x}</b><br>Tax/GDP: %{y:.1f}%<extra></extra>",
))
fig2.update_layout(
    **LAYOUT_DEFAULTS,
    title="Tax-to-GDP Ratio (%)",
    xaxis_title="Year", yaxis_title="% of GDP",
    height=360,
)
st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Government expenditure % GDP
fig3 = go.Figure()
fig3.add_trace(go.Scatter(
    x=df_f.year, y=df_f.govt_expenditure_pct_gdp,
    mode="lines", fill="tozeroy",
    line=dict(color=INDIA_GREEN, width=2.5),
    fillcolor="rgba(19,136,8,0.1)",
    hovertemplate="<b>%{x}</b><br>Expenditure: %{y:.1f}% of GDP<extra></extra>",
))
fig3.update_layout(
    **LAYOUT_DEFAULTS,
    title="Central Government Expenditure (% of GDP)",
    xaxis_title="Year", yaxis_title="% of GDP",
    height=360,
)
st.plotly_chart(fig3, use_container_width=True)

with st.expander("View raw data"):
    st.dataframe(df_f.rename(columns={
        "year": "Year",
        "fiscal_deficit_pct_gdp": "Fiscal Deficit (% GDP)",
        "revenue_deficit_pct_gdp": "Revenue Deficit (% GDP)",
        "tax_gdp_ratio_pct": "Tax/GDP (%)",
        "govt_expenditure_pct_gdp": "Govt Expenditure (% GDP)",
    }), use_container_width=True, hide_index=True)

sources = load_sources()
st.markdown(f"**Data source:** {sources.get('fiscal.csv', {}).get('description', '')}")
