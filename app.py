"""GrowthScope – Product & Revenue Growth Analytics (Root Entry Point)."""

from __future__ import annotations

import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

st.set_page_config(
    page_title="GrowthScope – Product & Revenue Growth Analytics",
    page_icon="🧭",
    layout="wide",
    initial_sidebar_state="expanded",
)

pages = [
    st.Page("app/Home.py", title="Home", icon="🏠", default=True),
    st.Page(
        "app/pages/01_Executive_Overview.py",
        title="Executive Overview",
        icon="📊",
        url_path="executive-overview",
    ),
    st.Page(
        "app/pages/02_Activation_Analysis.py",
        title="Activation & Onboarding",
        icon="🚀",
        url_path="activation-onboarding",
    ),
    st.Page(
        "app/pages/03_Engagement_Analytics.py",
        title="Engagement Analytics",
        icon="⚡",
        url_path="engagement-analytics",
    ),
    st.Page(
        "app/pages/04_Retention_Analysis.py",
        title="Retention Analytics",
        icon="🔁",
        url_path="retention-analytics",
    ),
    st.Page(
        "app/pages/05_Subscription_Analytics.py",
        title="Subscription & Revenue",
        icon="💳",
        url_path="subscription-revenue",
    ),
    st.Page(
        "app/pages/06_Experiment_Analysis.py",
        title="Experiment Analysis",
        icon="🧪",
        url_path="experiment-analysis",
    ),
    st.Page(
        "app/pages/07_Churn_Analytics.py",
        title="Churn & Customer Risk",
        icon="🛡️",
        url_path="churn-customer-risk",
    ),
    st.Page(
        "app/pages/08_Business_Insights.py",
        title="Business Insights",
        icon="💡",
        url_path="business-insights",
    ),
]

pg = st.navigation(pages)
pg.run()
