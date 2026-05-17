"""Indian Economic Survey — Streamlit dashboard entry point."""

import streamlit as st

st.set_page_config(
    page_title="India Economic Survey (1947–Present)",
    page_icon="🇮🇳",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.title("🇮🇳 Indian Economy — Comprehensive Survey (1947–Present)")
st.markdown(
    """
    This dashboard provides an **objective, data-driven survey** of the Indian economy from
    Independence to the present day across key economic indicators.

    > **Data sources:** World Bank Open Data · RBI Handbook of Statistics · MoSPI ·
    > Ministry of Finance · UNDP Human Development Reports
    > All data is publicly verifiable. No political interpretation is applied.

    ---
    ### Navigate using the sidebar
    Select a dashboard from the left panel to explore each KPI in detail.
    """
)

col1, col2, col3 = st.columns(3)

with col1:
    st.info(
        "**GDP & Growth**\n\nFrom a $37 bn economy in 1960 to a $3.7 trillion economy in 2023 — "
        "India's 64-year growth trajectory in detail."
    )
    st.info(
        "**Trade & Balance of Payments**\n\nExports, imports, and the current account deficit "
        "from the 1991 reforms onwards."
    )
    st.info(
        "**Agriculture**\n\nFrom food scarcity to a 330 MT foodgrain surplus — "
        "the Green Revolution and beyond."
    )

with col2:
    st.info(
        "**Inflation**\n\nCPI and WPI trends from the 1960s oil shocks to the "
        "modern inflation-targeting regime."
    )
    st.info(
        "**Fiscal Position**\n\nFiscal deficit, revenue deficit, tax-to-GDP ratio, "
        "and government expenditure from 1991 to 2023."
    )
    st.info(
        "**Human Development & Poverty**\n\nHDI, poverty headcount, literacy, "
        "life expectancy, and infant mortality over three decades."
    )

with col3:
    st.info(
        "**Population**\n\nIndia's demographic journey — population growth, "
        "urbanisation, and the demographic dividend."
    )
    st.info(
        "**Forex & Exchange Rate**\n\nForeign exchange reserves from $1.2 bn (1991) "
        "to $617 bn (2023), and the rupee's trajectory against the US dollar."
    )

st.markdown("---")
st.caption(
    "Built with Python · Pandas · Plotly · Streamlit  |  "
    "Data: World Bank, RBI, MoSPI, UNDP, Ministry of Finance, MoA  |  "
    "Designed for objectivity — no political affiliation."
)
