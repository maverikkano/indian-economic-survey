"""Dashboard: Agriculture."""

import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.data_loader import load_agriculture, load_sources
from utils.theme import LAYOUT_DEFAULTS, INDIA_SAFFRON, INDIA_GREEN, INDIA_NAVY

st.set_page_config(page_title="Agriculture", page_icon="🌾", layout="wide")
st.title("🌾 Agriculture")
st.caption("Source: Ministry of Agriculture & Farmers Welfare · MoSPI (Directorate of Economics & Statistics)")

df = load_agriculture()

year_range = st.sidebar.slider(
    "Year range", int(df.year.min()), int(df.year.max()),
    (1950, 2023), step=1
)
df_f = df[(df.year >= year_range[0]) & (df.year <= year_range[1])]

latest = df.iloc[-1]
col1, col2, col3 = st.columns(3)
col1.metric("Agriculture's Share of GDP (2023)", f"{latest.agriculture_gdp_pct:.1f}%",
            f"{latest.agriculture_gdp_pct - df.iloc[0].agriculture_gdp_pct:.1f}pp since 1950")
col2.metric("Foodgrain Production (2023)", f"{latest.foodgrain_production_mt:.0f} MT",
            f"vs {df.iloc[0].foodgrain_production_mt:.0f} MT in 1950")
col3.metric("Area Under Cultivation (2023)", f"{latest.area_under_cultivation_mha:.0f} M ha")

st.markdown("---")

# Chart 1: Foodgrain production
fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.foodgrain_production_mt,
    mode="lines+markers", name="Foodgrain Production (MT)",
    line=dict(color=INDIA_GREEN, width=2.5),
    fill="tozeroy",
    fillcolor="rgba(19,136,8,0.1)",
    hovertemplate="<b>%{x}</b><br>Production: %{y:.1f} MT<extra></extra>",
))
# Green Revolution annotation
if year_range[0] <= 1966 <= year_range[1]:
    fig1.add_vline(x=1966, line_dash="dot", line_color=INDIA_SAFFRON)
    fig1.add_annotation(x=1966, y=90, text="Green Revolution",
                        showarrow=True, arrowhead=2, ax=40, ay=-40,
                        bgcolor="rgba(255,255,255,0.85)", bordercolor="#ccc")
fig1.update_layout(
    **LAYOUT_DEFAULTS,
    title="Foodgrain Production (Million Tonnes)",
    xaxis_title="Year", yaxis_title="Million Tonnes",
    height=420,
)
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Agriculture % of GDP (structural shift)
fig2 = go.Figure()
fig2.add_trace(go.Scatter(
    x=df_f.year, y=df_f.agriculture_gdp_pct,
    mode="lines+markers", name="Agri % of GDP",
    line=dict(color=INDIA_SAFFRON, width=2.5),
    hovertemplate="<b>%{x}</b><br>Agri share: %{y:.1f}%<extra></extra>",
))
fig2.update_layout(
    **LAYOUT_DEFAULTS,
    title="Agriculture Share of GDP (%) — Structural Shift",
    xaxis_title="Year", yaxis_title="% of GDP",
    height=360,
)
st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Area under cultivation
fig3 = go.Figure(go.Bar(
    x=df_f.year, y=df_f.area_under_cultivation_mha,
    marker_color=INDIA_NAVY,
    hovertemplate="<b>%{x}</b><br>Area: %{y:.1f} M ha<extra></extra>",
))
fig3.update_layout(
    **LAYOUT_DEFAULTS,
    title="Area Under Cultivation (Million Hectares)",
    xaxis_title="Year", yaxis_title="Million Hectares",
    height=340,
)
st.plotly_chart(fig3, use_container_width=True)

with st.expander("View raw data"):
    st.dataframe(df_f.rename(columns={
        "year": "Year",
        "agriculture_gdp_pct": "Agri % GDP",
        "foodgrain_production_mt": "Foodgrain (MT)",
        "area_under_cultivation_mha": "Area (M ha)",
    }), use_container_width=True, hide_index=True)

sources = load_sources()
st.markdown(f"**Data source:** {sources.get('agriculture.csv', {}).get('description', '')}")
