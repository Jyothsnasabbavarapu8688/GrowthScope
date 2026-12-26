# GrowthScope

### SaaS Product & Growth Analytics

**Understand Users. Improve Retention. Grow Revenue.**

---

## About the Project

GrowthScope is an interactive SaaS analytics dashboard designed to understand how users interact with a product, complete onboarding, engage with features, convert to paid subscriptions, and contribute to business growth.

It combines Python, SQL, DuckDB, statistical analysis, and machine learning to turn product data into meaningful business insights.

---

## Key Features

- **Activation & Onboarding:** Analyze conversion funnels and identify where users drop off.
- **Engagement Analytics:** Track DAU, WAU, MAU, and feature adoption.
- **Retention Analytics:** Understand user retention through cohorts and retention trends.
- **Subscription & Revenue:** Monitor paid conversions, MRR, ARR, and ARPU.
- **A/B Testing:** Evaluate onboarding experiments using statistical testing.
- **Churn Prediction:** Identify users who may be at risk of leaving.
- **Customer Segmentation:** Group users based on their behavior and activity.
- **Business Insights:** Present important findings and recommended actions.

---

## Dashboard Preview

**Home Dashboard**

![GrowthScope Home](assets/screenshots/00_home.png)

**Executive Overview**

![GrowthScope Executive Overview](assets/screenshots/01_executive_overview.png)

---

## Dataset & Key Insights

The project uses a deterministic synthetic SaaS dataset covering January 2024 to June 2025.

| Dataset Metric | Records |
|---|---:|
| Users | 100,000 |
| Product Events | 1,459,403 |
| Sessions | 799,830 |
| Subscription Records | 100,000 |
| A/B Test Assignments | 23,002 |

**Key Findings**

- **Activation:** 61.03% of users completed workspace activation.
- **Retention:** Day 1 retention was 43.1%, Day 7 was 25.4%, and Day 30 was 17.35%.
- **Experiment:** The onboarding experiment showed a 3.97 percentage-point activation lift.
- **Revenue:** Monthly Recurring Revenue reached $826,561 in the synthetic dataset.

---

## Technologies Used

- **Programming:** Python
- **Data Analysis:** Pandas, NumPy, PyArrow
- **Database & SQL:** DuckDB
- **Statistics:** Statsmodels, SciPy
- **Machine Learning:** Scikit-learn
- **Dashboard & Visualization:** Streamlit, Plotly

---

## Project Structure

```text
GrowthScope/
├── app.py
├── app/                 # Dashboard pages and UI components
├── src/                 # Data processing, analytics, statistics, and ML
├── sql/                 # SQL models and analytical queries
├── data/                # Sample data and deployment datasets
├── notebooks/           # Jupyter notebooks
├── reports/             # Analysis and validation reports
├── assets/
│   └── screenshots/     # Dashboard screenshots
├── scripts/             # Utility scripts
├── tests/               # Automated tests
├── requirements.txt
├── pyproject.toml
└── README.md
```

---

## Getting Started

**1. Clone the repository**

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd GrowthScope
```

**2. Create a virtual environment**

```bash
python -m venv .venv
```

**3. Activate the environment**

Windows:

```bash
.venv\Scripts\activate
```

macOS / Linux:

```bash
source .venv/bin/activate
```

**4. Install dependencies**

```bash
pip install -r requirements.txt
```

**5. Run the application**

```bash
streamlit run app.py
```

The GrowthScope dashboard will open in your browser.
