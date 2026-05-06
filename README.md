# INVNT Event Intelligence Platform — Streamlit Dashboard

## Quick Setup (5 minutes)

### Step 1 — Install Python 3.10+
If you don't have Python:
```
winget install Python.Python.3.11
```
Or download from https://python.org/downloads and check **"Add to PATH"** during install.

### Step 2 — Fill in Snowflake Credentials
Edit the `.env` file in this folder:
```
SNOWFLAKE_ACCOUNT=your_account_identifier
SNOWFLAKE_USER=your_username
SNOWFLAKE_PASSWORD=your_password
SNOWFLAKE_WAREHOUSE=your_warehouse
SNOWFLAKE_DATABASE=DEV_ML_EVENTS
SNOWFLAKE_SCHEMA=ML_EVENTS
```

### Step 3 — Install Dependencies
Open a terminal in this folder and run:
```
pip install -r requirements.txt
```

### Step 4 — Run the Dashboard
```
streamlit run app.py
```
The browser opens automatically at `http://localhost:8501`

---

## Demo Login Credentials

| Username | Password | Access |
|---|---|---|
| `admin` | `admin123` | All 3 domains (Fundraising, Pharma, Tech) |
| `fundraising_user` | `fund123` | Fundraising domain only |
| `pharma_user` | `pharma123` | Pharma domain only |
| `tech_user` | `tech123` | Tech domain only |

---

## Dashboard Structure

```
app.py                        ← Main entry point (login + navigation)
connection.py                 ← Snowflake connector (OAuth + user/pass)
requirements.txt              ← Python dependencies
.env                          ← Snowflake credentials (fill before running)
.streamlit/config.toml        ← Dark theme config

pages/
  pre_event.py                ← Predictive Analytics tab
  live_event.py               ← Live Event tab
  post_event.py               ← Post Insights tab

utils/
  data_loader.py              ← Cached Snowflake query functions
  queries.py                  ← All SQL queries (parameterized, RLS-safe)
  charts.py                   ← Plotly chart builders (gauge, bar, donut…)
  styles.py                   ← Dark theme CSS + label helpers
```

---

## Dashboard Features

### Tab 1 — Predictive Analytics (Pre-Event)
- KPI score cards: gauge, ring, and linear bar styles per KPI type
- SHAP feature importance bar chart (select any KPI to inspect)
- Rule weight transparency accordion (all factors & weights)
- Model audit log table (accuracy, F1, MAE, R²)

### Tab 2 — Live Event
- Dwell Time line chart + Dwell by Seniority horizontal bars
- Dwell by Zone bar chart + Attendees On-Site daily counts
- Interest × Zone and Interest × Content alignment charts
- Audio × Sentiment donut chart (Positive / Neutral / Negative)
- Presenter Engagement horizontal bars
- Booth Visit Intensity ring gauge
- Digital Engagement Score stat card
- Zone Flow & Crowd Movement total transitions
- Domain-specific KPIs: Pharma (Medical Booth Compliance, Sample Distribution) / Tech (Digital Innovation, Speaker Influence)
- Rule weight accordion + audit log

### Tab 3 — Post Insights
- Survey Analysis: NPS, avg rating, category stars, top themes bar chart
- Attendance Analysis: hourly area chart, track distribution, daily breakdown
- Job Levelling & Purchasing Power: seniority table, industry donut, intent cards (High/Medium/Low)
- ROI & Sponsor Outcomes: ring gauge, lead conversion, cost per lead, qualified leads
- Staff & Vendor Performance: rated tables
- Domain-specific: Fundraising (Pledge Rate, Donor Re-engagement) / Pharma (HCP Follow-Up, Medical Query) / Tech (Product Trial, Session Completion)
- SHAP feature importance + Rule weights + Model audit log

---

## Security Notes
- Domain isolation: each user can only see their own domain's data
- All SQL queries are parameterized with `%(domain)s` and `%(event_id)s`
- For production: replace the USERS dict in `app.py` with Snowflake user table lookup or Azure AD OAuth

---

## If Using Conda / Existing Environment
```bash
conda activate your_env_name
pip install -r requirements.txt
streamlit run app.py
```
