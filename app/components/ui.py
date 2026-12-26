"""Shared UI styling, GrowthScope design tokens, plain-English labels, and layout helpers."""

from __future__ import annotations

import contextlib

import streamlit as st

PRODUCT_NAME = "GrowthScope"
PRODUCT_SUBTITLE = "Product & Revenue Growth Analytics"
PRODUCT_TAGLINE = "Measure Every Stage. Uncover Real Drivers. Scale Smarter."

# GrowthScope Executive Teal & Emerald Palette
PALETTE = {
    "primary": "#0F766E",     # Deep Teal
    "primary_light": "#14B8A6",
    "secondary": "#0284C7",   # Ocean Blue
    "success": "#059669",     # Emerald
    "warning": "#D97706",     # Amber
    "danger": "#DC2626",      # Rose Red
    "indigo": "#4F46E5",      # Indigo Accent
    "slate": "#64748B",       # Neutral Slate
    "dark": "#0F172A",        # Ink Slate
    "border": "#DDE5E2",      # Soft Sage Border
}

BRAND_ICON_SVG = (
    '<svg width="28" height="28" viewBox="0 0 32 32" fill="none" '
    'xmlns="http://www.w3.org/2000/svg" aria-label="GrowthScope mark">'
    '<rect width="32" height="32" rx="8" fill="#0F766E"/>'
    '<circle cx="15" cy="16" r="8" stroke="#CCFBF1" stroke-width="2"/>'
    '<path d="M10.5 18.5L13.8 15.2L16.4 17.5L21 12" stroke="#FFFFFF" '
    'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>'
    '<path d="M21 12H18M21 12V15" stroke="#FFFFFF" stroke-width="2.2" '
    'stroke-linecap="round" stroke-linejoin="round"/>'
    '</svg>'
)

CHANNEL_LABELS = {
    "all": "All Channels",
    "organic": "Organic Search",
    "paid_search": "Paid Search",
    "referral": "Customer Referral",
    "partner": "Partner Channel",
}

SIZE_LABELS = {
    "all": "All Company Sizes",
    "startup": "Startup",
    "smb": "Small & Medium Business",
    "mid-market": "Mid-Market",
    "enterprise": "Enterprise",
}

PLAN_LABELS = {
    "all": "All Plans",
    "overall": "All Plans",
    "free": "Free Plan",
    "trial": "14-Day Trial",
    "pro": "Pro Plan ($29/mo)",
    "enterprise": "Enterprise Plan ($199/mo)",
}

FEATURE_LABELS = {
    "dashboard_viewed": "Dashboard Viewed",
    "feature_used": "Core Feature Used",
    "report_exported": "Report Exported",
    "automation_run": "Workflow Automation Run",
    "integration_connected": "Integration Connected",
    "settings_changed": "Settings Customized",
    "page_view": "General Page View",
}

RISK_LABELS = {
    "low": "Low Risk",
    "medium": "Medium Risk",
    "high": "High Risk",
}

METRIC_GLOSSARY = {
    "activation_rate": "Percentage of new signups who create a workspace and begin using the product.",
    "dau": "Daily Active Users: unique accounts active on a given calendar day.",
    "wau": "Weekly Active Users: unique accounts active within the trailing 7 days.",
    "mau": "Monthly Active Users: unique accounts active within the trailing 30 days.",
    "stickiness": "Daily User Engagement (DAU / MAU): share of monthly users who return on a typical day.",
    "d1_retention": "1-Day Retention: share of eligible users who return 1 day after signing up.",
    "d7_retention": "7-Day Retention: share of eligible users who return 7 days after signing up.",
    "d30_retention": "30-Day Retention: share of eligible users who return 30 days after signing up.",
    "mrr": "Monthly Recurring Revenue: predictable monthly subscription revenue from active paid plans.",
    "arr": "Annual Run Rate (ARR): annualized pace of current Monthly Recurring Revenue (MRR × 12).",
    "arpu": "Average Revenue Per Paying User: Monthly Recurring Revenue divided by active paying accounts.",
    "paid_conversion": "Percentage of registered accounts that upgrade to a paid Pro or Enterprise plan.",
    "churn_rate": "Percentage of paying customers who cancel their subscription.",
}

PLOTLY_LAYOUT_DEFAULTS = dict(
    font=dict(family="Inter, -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif", size=12, color="#0F172A"),
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="#FFFFFF",
    margin=dict(l=20, r=20, t=48, b=32),
    hovermode="x unified",
    colorway=[
        PALETTE["primary"],
        PALETTE["secondary"],
        PALETTE["success"],
        PALETTE["indigo"],
        PALETTE["warning"],
        PALETTE["danger"],
    ],
)


def init_page(page_title: str, page_icon: str = "🧭") -> None:
    """Configure page layout safely for both standalone and st.navigation execution."""
    with contextlib.suppress(st.errors.StreamlitAPIException):
        st.set_page_config(
            page_title=page_title,
            page_icon=page_icon,
            layout="wide",
            initial_sidebar_state="expanded",
        )


def apply_custom_css() -> None:
    """Inject refined GrowthScope SaaS analytics CSS for layout, cards, and typography."""
    st.markdown(
        """
        <style>
        .block-container {
            padding-top: 3.5rem;
            padding-bottom: 2.5rem;
            max-width: 1380px;
        }
        [data-testid="stSidebar"] {
            border-right: 1px solid #DDE5E2;
        }
        .gs-sidebar-brand {
            display: flex;
            align-items: center;
            gap: 10px;
            padding: 4px 2px 12px 2px;
            border-bottom: 1px solid #E2E8F0;
            margin-bottom: 10px;
        }
        .gs-sidebar-name {
            font-size: 1.05rem;
            font-weight: 800;
            color: #0F172A;
            line-height: 1.1;
            letter-spacing: -0.02em;
        }
        .gs-sidebar-sub {
            font-size: 0.72rem;
            font-weight: 600;
            color: #0F766E;
            letter-spacing: 0.02em;
        }
        [data-testid="stMetric"] {
            background-color: #FFFFFF;
            border: 1px solid #DDE5E2;
            border-top: 3px solid #0F766E;
            border-radius: 10px;
            padding: 13px 16px;
            min-height: 132px;
            height: 100%;
            box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
        }
        [data-testid="stMetricLabel"],
        [data-testid="stMetricLabel"] > div,
        [data-testid="stMetricLabel"] p {
            font-size: 0.80rem !important;
            color: #475569 !important;
            font-weight: 600 !important;
            white-space: normal !important;
            overflow: visible !important;
            text-overflow: unset !important;
            line-height: 1.28 !important;
        }
        [data-testid="stMetricValue"],
        [data-testid="stMetricValue"] > div {
            font-size: 1.48rem !important;
            color: #0F172A !important;
            font-weight: 700 !important;
            letter-spacing: -0.02em;
            white-space: normal !important;
            overflow: visible !important;
            text-overflow: unset !important;
        }
        .gs-banner {
            background: #ECFDF5;
            border: 1px solid #A7F3D0;
            border-left: 4px solid #0F766E;
            border-radius: 8px;
            padding: 9px 14px;
            margin: 0.35rem 0 1rem 0;
            font-size: 0.86rem;
            color: #064E3B;
        }
        .gs-guide-card {
            background-color: #FFFFFF;
            border: 1px solid #DDE5E2;
            border-radius: 10px;
            padding: 13px 15px;
            min-height: 158px;
            height: 100%;
            box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03);
        }
        .gs-guide-card-action {
            background-color: #F0FDFA;
            border: 1px solid #99F6E4;
        }
        .gs-guide-title {
            font-size: 0.72rem;
            text-transform: uppercase;
            letter-spacing: 0.06em;
            color: #0F766E;
            font-weight: 700;
            margin-bottom: 6px;
        }
        .gs-guide-body {
            font-size: 0.86rem;
            color: #334155;
            line-height: 1.45;
        }
        .gs-hero {
            background: linear-gradient(130deg, #0F172A 0%, #115E59 62%, #0F766E 100%);
            border-radius: 16px;
            padding: 28px 32px;
            margin-bottom: 1.1rem;
            color: #F8FAFC;
            box-shadow: 0 8px 24px rgba(15, 23, 42, 0.12);
        }
        .gs-hero-eyebrow {
            display: inline-flex;
            align-items: center;
            gap: 10px;
            font-size: 0.78rem;
            font-weight: 700;
            letter-spacing: 0.09em;
            text-transform: uppercase;
            color: #99F6E4;
            margin-bottom: 10px;
        }
        .gs-hero h1 {
            margin: 0 0 0.3rem 0;
            font-size: 2.35rem;
            font-weight: 800;
            letter-spacing: -0.03em;
            color: #FFFFFF;
        }
        .gs-tagline {
            font-size: 1.06rem;
            font-weight: 600;
            color: #CCFBF1;
            margin-bottom: 0.65rem;
        }
        .gs-hero p {
            margin: 0;
            color: #E2E8F0;
            font-size: 0.96rem;
            line-height: 1.58;
            max-width: 820px;
        }
        .gs-section-eyebrow {
            font-size: 0.73rem;
            font-weight: 700;
            text-transform: uppercase;
            letter-spacing: 0.08em;
            color: #0F766E;
            margin-bottom: 2px;
        }
        .gs-page-heading {
            font-size: 1.9rem;
            font-weight: 800;
            letter-spacing: -0.025em;
            color: #0F172A;
            margin: 0;
            line-height: 1.2;
        }
        .gs-page-sub {
            font-size: 0.95rem;
            color: #475569;
            margin: 4px 0 6px 0;
        }
        .gs-step-pill {
            display: inline-block;
            background: #CCFBF1;
            color: #115E59;
            font-size: 0.72rem;
            font-weight: 700;
            padding: 2px 8px;
            border-radius: 999px;
            margin-bottom: 4px;
            letter-spacing: 0.03em;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_sidebar_brand() -> None:
    """Render the consistent GrowthScope brand badge at the top of the sidebar."""
    with st.sidebar:
        st.markdown(
            f"""
            <div class="gs-sidebar-brand">
                {BRAND_ICON_SVG}
                <div>
                    <div class="gs-sidebar-name">{PRODUCT_NAME}</div>
                    <div class="gs-sidebar-sub">SaaS Growth Analytics</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_page_header(
    title: str,
    subtitle: str,
    eyebrow: str = "GrowthScope Analytics",
    show_home_link: bool = True,
) -> None:
    """Render consistent page title, eyebrow, subtitle, synthetic data notice, and sidebar brand."""
    apply_custom_css()
    render_sidebar_brand()
    if show_home_link:
        with st.sidebar, contextlib.suppress(st.errors.StreamlitAPIException):
            st.page_link("app/Home.py", label="Back to Home", icon="🏠")
            st.divider()

    st.markdown(
        f"""
        <div class="gs-section-eyebrow">{eyebrow}</div>
        <h1 class="gs-page-heading">{title}</h1>
        <p class="gs-page-sub">{subtitle}</p>
        """,
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="gs-banner"><strong>Synthetic Data Disclosure:</strong> GrowthScope runs on a deterministic synthetic B2B SaaS dataset (100,000 accounts, 1.46M+ events, Jan 2024 – Jun 2025, <code>SEED = 42</code>) built for analytics demonstration — not live company performance.</div>',
        unsafe_allow_html=True,
    )


def render_page_guide(
    measuring: str,
    why_it_matters: str,
    takeaway: str,
    action: str,
) -> None:
    """Render the 4-card beginner-friendly orientation strip on every analytical page."""
    c1, c2, c3, c4 = st.columns(4)
    cards = [
        ("What Is Measured", measuring, "gs-guide-card"),
        ("Why It Matters", why_it_matters, "gs-guide-card"),
        ("What the Data Shows", takeaway, "gs-guide-card"),
        ("Recommended Action", action, "gs-guide-card gs-guide-card-action"),
    ]
    for col, (heading, body, css_class) in zip((c1, c2, c3, c4), cards, strict=True):
        with col:
            st.markdown(
                f'<div class="{css_class}"><div class="gs-guide-title">{heading}</div><div class="gs-guide-body">{body}</div></div>',
                unsafe_allow_html=True,
            )
    st.write("")


def humanize_segment(value: str, kind: str | None = None) -> str:
    """Convert raw channel/size/plan codes into readable labels."""
    kind_map = {
        "channel": CHANNEL_LABELS,
        "acquisition_channel": CHANNEL_LABELS,
        "size": SIZE_LABELS,
        "company_size": SIZE_LABELS,
        "plan": PLAN_LABELS,
        "plan_tier": PLAN_LABELS,
        "signup_plan": PLAN_LABELS,
        "feature": FEATURE_LABELS,
        "risk": RISK_LABELS,
    }
    if kind and kind in kind_map and value in kind_map[kind]:
        return kind_map[kind][value]
    for mapping in (CHANNEL_LABELS, SIZE_LABELS, PLAN_LABELS, FEATURE_LABELS, RISK_LABELS):
        if value in mapping:
            return mapping[value]
    return value.replace("_", " ").title()


def style_plotly(fig, title: str | None = None, height: int = 370, **kwargs):
    """Apply consistent GrowthScope Plotly styling, title, and readable axes."""
    layout = {**PLOTLY_LAYOUT_DEFAULTS, "height": height, **kwargs}
    if title:
        layout["title"] = dict(
            text=title,
            font=dict(size=14.5, color="#0F172A"),
            x=0,
            xanchor="left",
            pad=dict(b=6),
        )
    fig.update_layout(**layout)
    fig.update_xaxes(showgrid=False, linecolor="#CBD5E1", title_font=dict(size=11.5, color="#475569"))
    fig.update_yaxes(gridcolor="#E9EFEA", linecolor="#CBD5E1", title_font=dict(size=11.5, color="#475569"))
    return fig
