"""Dashboard: Forex Reserves & Exchange Rate."""

import streamlit as st
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from utils.data_loader import load_forex, load_sources
from utils.theme import LAYOUT_DEFAULTS, INDIA_SAFFRON, INDIA_GREEN, INDIA_NAVY

st.set_page_config(page_title="Forex & Exchange Rate", page_icon="💱", layout="wide")
st.title("💱 Forex Reserves & Exchange Rate")
st.caption("Source: RBI Weekly Statistical Supplement · RBI Handbook of Statistics on Indian Economy")

df = load_forex()

year_range = st.sidebar.slider(
    "Year range", int(df.year.min()), int(df.year.max()),
    (1991, 2023), step=1
)
df_f = df[(df.year >= year_range[0]) & (df.year <= year_range[1])]

latest = df.iloc[-1]
crisis_1991 = df[df.year == 1991].iloc[0]
col1, col2, col3, col4 = st.columns(4)
col1.metric("Forex Reserves (2023)", f"${latest.forex_reserves_usd_bn:.1f} bn",
            f"+${latest.forex_reserves_usd_bn - crisis_1991.forex_reserves_usd_bn:.0f} bn since 1991")
col2.metric("Exchange Rate (2023)", f"₹{latest.exchange_rate_inr_usd:.1f} / USD")
col3.metric("Reserves in 1991 (BOP Crisis)", f"${crisis_1991.forex_reserves_usd_bn:.1f} bn", "near-default")
col4.metric("Peak Reserves", f"${df.forex_reserves_usd_bn.max():.0f} bn",
            f"({int(df.loc[df.forex_reserves_usd_bn.idxmax(), 'year'])})")

st.markdown("---")

# Chart 1: Forex reserves
fig1 = go.Figure()
fig1.add_trace(go.Scatter(
    x=df_f.year, y=df_f.forex_reserves_usd_bn,
    mode="lines+markers", name="Forex Reserves",
    fill="tozeroy",
    line=dict(color=INDIA_GREEN, width=2.5),
    fillcolor="rgba(19,136,8,0.12)",
    hovertemplate="<b>%{x}</b><br>Reserves: $%{y:.1f} bn<extra></extra>",
))
if year_range[0] <= 1991 <= year_range[1]:
    fig1.add_annotation(
        x=1991, y=1.2, text="BOP Crisis<br>$1.2 bn",
        showarrow=True, arrowhead=2, ax=50, ay=-40,
        bgcolor="rgba(255,255,255,0.9)", bordercolor="#ccc",
    )
fig1.update_layout(
    **LAYOUT_DEFAULTS,
    title="India Foreign Exchange Reserves (USD Billions)",
    xaxis_title="Year", yaxis_title="USD Billions",
    height=420,
)
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: INR/USD exchange rate
fig2 = go.Figure()
fig2.add_trace(go.Scatter(
    x=df_f.year, y=df_f.exchange_rate_inr_usd,
    mode="lines+markers", name="INR/USD",
    line=dict(color="#d62728", width=2.5),
    hovertemplate="<b>%{x}</b><br>₹%{y:.1f} per USD<extra></extra>",
))
# Key devaluation events
events = [(1991, "1991 Devaluation"), (1997, "Asian Crisis"), (2013, "Taper Tantrum"), (2022, "USD Surge")]
for yr, label in events:
    if year_range[0] <= yr <= year_range[1]:
        row = df[df.year == yr]
        if not row.empty:
            fig2.add_vline(x=yr, line_dash="dot", line_color="#bbb", line_width=1)
            fig2.add_annotation(
                x=yr, y=row.exchange_rate_inr_usd.values[0],
                text=label, textangle=-60,
                showarrow=True, arrowhead=2, ax=30, ay=-50,
                bgcolor="rgba(255,255,255,0.85)", bordercolor="#ccc", font=dict(size=10),
            )
fig2.update_layout(
    **LAYOUT_DEFAULTS,
    title="INR / USD Exchange Rate (Annual Average)",
    xaxis_title="Year", yaxis_title="INR per USD",
    height=380,
)
st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Forex reserves as months of import cover (approx)
import_data_available = False
try:
    from utils.data_loader import load_trade
    trade_df = load_trade()
    merged = df_f.merge(trade_df[["year", "imports_usd_bn"]], on="year", how="left")
    merged["import_cover_months"] = (merged.forex_reserves_usd_bn / (merged.imports_usd_bn / 12)).round(1)
    import_data_available = True
except Exception:
    pass

if import_data_available:
    fig3 = go.Figure()
    fig3.add_trace(go.Bar(
        x=merged.year, y=merged.import_cover_months,
        marker_color=INDIA_NAVY,
        hovertemplate="<b>%{x}</b><br>Import cover: %{y:.1f} months<extra></extra>",
    ))
    fig3.add_hline(y=3, line_dash="dash", line_color=INDIA_SAFFRON,
                   annotation_text="IMF recommended minimum: 3 months",
                   annotation_position="top right")
    fig3.update_layout(
        **LAYOUT_DEFAULTS,
        title="Forex Reserves — Import Cover (Months)",
        xaxis_title="Year", yaxis_title="Months of Import Cover",
        height=360,
    )
    st.plotly_chart(fig3, use_container_width=True)

with st.expander("View raw data"):
    st.dataframe(df_f.rename(columns={
        "year": "Year",
        "forex_reserves_usd_bn": "Forex Reserves (USD bn)",
        "exchange_rate_inr_usd": "Exchange Rate (INR/USD)",
    }), use_container_width=True, hide_index=True)

sources = load_sources()
st.markdown(f"**Data source:** {sources.get('forex_reserves.csv', {}).get('description', '')}")
