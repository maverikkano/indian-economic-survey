"""Dashboard: Trade & Balance of Payments."""

import streamlit as st
import plotly.graph_objects as go
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.data_loader import load_trade, load_sources
from utils.theme import LAYOUT_DEFAULTS, INDIA_SAFFRON, INDIA_GREEN, INDIA_NAVY, KEY_EVENTS

st.set_page_config(page_title="Trade & BOP", page_icon="🌐", layout="wide")
st.title("🌐 Trade & Balance of Payments")
st.caption("Source: RBI Handbook of Statistics · World Bank (BX.GSR.GNFS.CD)")

df = load_trade()

year_range = st.sidebar.slider(
    "Year range", int(df.year.min()), int(df.year.max()),
    (1991, 2023), step=1
)
df_f = df[(df.year >= year_range[0]) & (df.year <= year_range[1])]

latest = df.iloc[-1]
col1, col2, col3, col4 = st.columns(4)
col1.metric("Exports (2023)", f"${latest.exports_usd_bn:.0f} bn")
col2.metric("Imports (2023)", f"${latest.imports_usd_bn:.0f} bn")
col3.metric("Trade Balance (2023)", f"${latest.trade_balance_usd_bn:.0f} bn")
col4.metric("Current Account (2023)", f"{latest.current_account_pct_gdp:.1f}% of GDP")

st.markdown("---")

# Chart 1: Exports vs Imports
fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.exports_usd_bn,
    mode="lines+markers", name="Exports",
    line=dict(color=INDIA_GREEN, width=2.5),
    hovertemplate="<b>%{x}</b><br>Exports: $%{y:.1f} bn<extra></extra>",
))
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.imports_usd_bn,
    mode="lines+markers", name="Imports",
    line=dict(color="#d62728", width=2.5),
    hovertemplate="<b>%{x}</b><br>Imports: $%{y:.1f} bn<extra></extra>",
))
fig1.update_layout(
    **LAYOUT_DEFAULTS,
    title="India Merchandise Exports & Imports (USD Billions)",
    xaxis_title="Year", yaxis_title="USD Billions",
    height=420,
)
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Trade Balance (waterfall-style bar)
colors = [INDIA_GREEN if v >= 0 else "#d62728" for v in df_f.trade_balance_usd_bn]
fig2 = go.Figure(go.Bar(
    x=df_f.year, y=df_f.trade_balance_usd_bn,
    marker_color=colors, name="Trade Balance",
    hovertemplate="<b>%{x}</b><br>Balance: $%{y:.1f} bn<extra></extra>",
))
fig2.add_hline(y=0, line_color="#333", line_width=1)
fig2.update_layout(
    **LAYOUT_DEFAULTS,
    title="Trade Balance (USD Billions) — Surplus (+) / Deficit (−)",
    xaxis_title="Year", yaxis_title="USD Billions",
    height=360,
)
st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Current Account % GDP
fig3 = go.Figure()
fig3.add_trace(go.Scatter(
    x=df_f.year, y=df_f.current_account_pct_gdp,
    mode="lines+markers", name="CA % GDP",
    fill="tozeroy",
    line=dict(color=INDIA_NAVY, width=2.5),
    fillcolor="rgba(0,0,128,0.1)",
    hovertemplate="<b>%{x}</b><br>CA: %{y:.1f}% of GDP<extra></extra>",
))
fig3.add_hline(y=0, line_color="#333", line_width=1)
fig3.add_hline(y=-3, line_dash="dash", line_color=INDIA_SAFFRON,
               annotation_text="-3% warning level",
               annotation_position="bottom right")
fig3.update_layout(
    **LAYOUT_DEFAULTS,
    title="Current Account Balance (% of GDP)",
    xaxis_title="Year", yaxis_title="% of GDP",
    height=360,
)
st.plotly_chart(fig3, use_container_width=True)

with st.expander("View raw data"):
    st.dataframe(df_f.rename(columns={
        "year": "Year",
        "exports_usd_bn": "Exports (USD bn)",
        "imports_usd_bn": "Imports (USD bn)",
        "trade_balance_usd_bn": "Trade Balance (USD bn)",
        "current_account_pct_gdp": "Current Account (% GDP)",
    }), use_container_width=True, hide_index=True)

sources = load_sources()
st.markdown(f"**Data source:** {sources.get('trade.csv', {}).get('description', '')}")
