"""Shared Plotly theme and colour palette for all dashboards."""

INDIA_SAFFRON = "#FF9933"
INDIA_GREEN = "#138808"
INDIA_NAVY = "#000080"
INDIA_WHITE = "#FFFFFF"

CHART_PALETTE = [
    "#1f77b4", "#ff7f0e", "#2ca02c", "#d62728",
    "#9467bd", "#8c564b", "#e377c2", "#7f7f7f",
]

LAYOUT_DEFAULTS = dict(
    template="plotly_white",
    font=dict(family="Inter, Arial, sans-serif", size=13),
    plot_bgcolor="#FAFAFA",
    paper_bgcolor="#FFFFFF",
    margin=dict(l=60, r=30, t=50, b=50),
    hovermode="x unified",
)

ANNOTATION_STYLE = dict(
    showarrow=True,
    arrowhead=2,
    arrowsize=1,
    arrowwidth=1.5,
    arrowcolor="#555",
    font=dict(size=11),
    bgcolor="rgba(255,255,255,0.85)",
    bordercolor="#ccc",
    borderwidth=1,
)

# Key political / economic events for annotation overlays
KEY_EVENTS = [
    (1966, "Green Revolution begins"),
    (1975, "Emergency (1975–77)"),
    (1984, "Economic stagnation"),
    (1991, "BOP Crisis & LPG Reforms"),
    (1997, "Asian Financial Crisis"),
    (2008, "Global Financial Crisis"),
    (2016, "Demonetisation"),
    (2017, "GST rollout"),
    (2020, "COVID-19 pandemic"),
]
