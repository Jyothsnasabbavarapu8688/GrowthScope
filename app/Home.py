"""GrowthScope – Executive Landing Page & Analytical Workspace Guide."""

from __future__ import annotations

import contextlib
import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.components.ui import (
    BRAND_ICON_SVG,
    METRIC_GLOSSARY,
    PRODUCT_NAME,
    PRODUCT_SUBTITLE,
    PRODUCT_TAGLINE,
    apply_custom_css,
    init_page,
    render_sidebar_brand,
)
from app.utils.data_loader import load_all_dashboard_data
from src.analysis.funnel import analyze_funnel
from src.analysis.retention import summarize_d1_d7_d30
from src.analysis.revenue import summarize_revenue
from src.utils.formatting import format_compact_number

init_page(f"{PRODUCT_NAME} – {PRODUCT_SUBTITLE}")
apply_custom_css()
render_sidebar_brand()

# ── Hero Header ───────────────────────────────────────────────────────────────
st.markdown(
    f"""
    <div class="gs-hero">
        <div class="gs-hero-eyebrow">{BRAND_ICON_SVG}<span>{PRODUCT_SUBTITLE}</span></div>
        <h1>{PRODUCT_NAME}</h1>
        <div class="gs-tagline">{PRODUCT_TAGLINE}</div>
        <p>
            GrowthScope is a self-contained B2B SaaS analytics workbench that tracks the full customer lifecycle —
            from first signup and onboarding activation through daily engagement, long-term retention, recurring
            revenue, randomized A/B testing, and leakage-free churn risk modeling.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="gs-banner"><strong>Synthetic Data Disclosure:</strong> Every metric displayed in GrowthScope comes from a reproducible synthetic B2B SaaS dataset (100,000 accounts, 1.46M+ product events, Jan 2024 – Jun 2025, <code>SEED = 42</code>) designed for analytics and portfolio demonstration.</div>',
    unsafe_allow_html=True,
)

data = load_all_dashboard_data()
funnel_overall = analyze_funnel(data["mart_funnel"], "overall", "all")
rev = summarize_revenue(data["mart_revenue_monthly"])
ret = summarize_d1_d7_d30(data["mart_d1_d7_d30_retention"])
eng_total_events = int(data["mart_engagement_daily"]["daily_events"].sum())
total_sessions = int(data["mart_engagement_daily"]["daily_sessions"].sum())
activation_rate = float(
    funnel_overall[funnel_overall["step"] == "workspace_created"].iloc[0]["overall_conversion_rate"]
)

k1, k2, k3, k4, k5 = st.columns(5)
k1.metric("Simulated Accounts", f"{int(funnel_overall.iloc[0]['users']):,}", help="Total registered user accounts in the synthetic dataset.")
k2.metric("Product Events", format_compact_number(eng_total_events), help="Total tracked onboarding and in-product usage events.")
k3.metric("Workspace Activation", f"{activation_rate:.1%}", help=METRIC_GLOSSARY["activation_rate"])
k4.metric("Active Monthly Revenue", f"${rev['ending_mrr']:,.0f}", help=METRIC_GLOSSARY["mrr"])
k5.metric("30-Day Retention", f"{ret['d30_retention_rate']:.1%}", help=METRIC_GLOSSARY["d30_retention"])

st.write("")

# ── Analytical Workspaces (8 Pages) ───────────────────────────────────────────
st.markdown('<div class="gs-section-eyebrow">Interactive Workspace</div>', unsafe_allow_html=True)
st.subheader("Explore Eight Analytical Views")
st.caption("Select any module below or navigate using the sidebar. Every view explains what is measured, why it matters, what the data shows, and what action follows.")

nav_cards = [
    ("app/pages/01_Executive_Overview.py", "STAGE 01", "Executive Overview", "📊", "Headline KPIs, active MRR trajectory, weekly signup volume, and priority alerts."),
    ("app/pages/02_Activation_Analysis.py", "STAGE 02", "Activation & Onboarding", "🚀", "Strict 8-stage onboarding funnel pinpointing where new signups drop off."),
    ("app/pages/03_Engagement_Analytics.py", "STAGE 03", "Engagement Analytics", "⚡", "Daily/weekly/monthly active users, stickiness ratio, and feature adoption by plan."),
    ("app/pages/04_Retention_Analysis.py", "STAGE 04", "Retention Analytics", "🔁", "Right-censored D1/D7/D30 retention and 12-week cohort heatmap."),
    ("app/pages/05_Subscription_Analytics.py", "STAGE 05", "Subscription & Revenue", "💳", "Free- vs trial-to-paid conversion, MRR waterfall movements, and ARPU mix."),
    ("app/pages/06_Experiment_Analysis.py", "STAGE 06", "Experiment Analysis", "🧪", "Statistical read on onboarding_v2 with SRM checks, confidence intervals, and power."),
    ("app/pages/07_Churn_Analytics.py", "STAGE 07", "Churn & Customer Risk", "🛡️", "Cancellations, 30+ day quiet accounts, ML churn risk tiers, and RFM segments."),
    ("app/pages/08_Business_Insights.py", "STAGE 08", "Business Insights", "💡", "Plain-English synthesis linking evidence directly to prioritized growth actions."),
]

for row_start in (0, 4):
    cols = st.columns(4)
    for col, (path, badge, label, icon, summary) in zip(cols, nav_cards[row_start : row_start + 4], strict=True):
        with col, st.container(border=True):
            st.markdown(f'<span class="gs-step-pill">{badge}</span>', unsafe_allow_html=True)
            try:
                st.page_link(path, label=label, icon=icon)
            except st.errors.StreamlitAPIException:
                with contextlib.suppress(st.errors.StreamlitAPIException):
                    st.page_link(path.removeprefix("app/"), label=label, icon=icon)
            st.caption(summary)

st.divider()

# ── Dataset Scope & Pipeline Architecture ─────────────────────────────────────
col_ds, col_wf = st.columns([1.0, 1.35])

with col_ds:
    st.markdown('<div class="gs-section-eyebrow">Data Foundation</div>', unsafe_allow_html=True)
    st.subheader("Dataset Scope")
    with st.container(border=True):
        st.markdown(
            f"""
            - **100,000** simulated B2B SaaS accounts (`dim_users`)
            - **{eng_total_events:,}** tracked product events (`fact_events`)
            - **{total_sessions:,}** sessionized user visits
            - **23,002** randomized A/B experiment assignments (`onboarding_v2`)
            - **18 months** of simulated history (**January 2024 – June 2025**)
            - **Deterministic seed** (`SEED = 42`) for fully reproducible checks
            """
        )

with col_wf:
    st.markdown('<div class="gs-section-eyebrow">End-to-End Architecture</div>', unsafe_allow_html=True)
    st.subheader("How GrowthScope Works")
    with st.container(border=True):
        st.markdown(
            """
            1. **Synthetic Data Generation** — Vectorized Python simulates signups, onboarding events, sessions, plans, and cancellations.
            2. **Automated Quality Gate** — 11 validation checks verify schemas, nulls, duplicates, timestamps, and experiment balance.
            3. **DuckDB SQL Layer** — Staging views and analytical marts compute funnels, cohorts, engagement, and MRR ledgers.
            4. **Statistical Testing** — Sample Ratio Mismatch checks, two-proportion z-tests, Wilson/Wald CIs, and power analysis.
            5. **Machine Learning** — Leakage-free 30-day feature windows feed Logistic Regression, Random Forest, and K-Means RFM clustering.
            6. **Interactive Dashboard** — Precomputed Parquet marts power responsive filtering across eight executive pages.
            """
        )

st.divider()
st.caption("GrowthScope · Product & Revenue Growth Analytics · Python · DuckDB SQL · Statsmodels · Scikit-learn · Plotly · Streamlit")
