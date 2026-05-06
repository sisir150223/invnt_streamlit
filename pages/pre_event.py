"""
Pre-Event (Predictive Analytics) tab.
Light professional theme — 3-column KPI card grid.
"""

import streamlit as st
import pandas as pd
from utils.data_loader import load_pre_kpi_scores
from utils import charts

KPI_META = {
    "PRE_01": {"name": "Temporal & Environmental Favorability", "sub": "Day, date & weather conditions",    "icon": "🌤️"},
    "PRE_02": {"name": "Location, City & Venue Suitability",    "sub": "Accessibility, flow & cost",        "icon": "📍"},
    "PRE_03": {"name": "Attendee Content Alignment",            "sub": "Interest vs sessions match",        "icon": "🎯"},
    "PRE_04": {"name": "Cost Benefit Score",                    "sub": "Budget vs value impact",            "icon": "💰"},
    "PRE_05": {"name": "Attendance Forecasting",                "sub": "Predicted vs actual registration",  "icon": "📅"},
    "PRE_06": {"name": "Attendance Reliability",                "sub": "No-show risk level",                "icon": "✅"},
    "PRE_07": {"name": "Network Density & Potential",           "sub": "Connection probability score",      "icon": "🔗"},
    "PRE_08": {"name": "Brand Storytelling Effectiveness",      "sub": "Narrative impact score",            "icon": "📢"},
    "PRE_09": {"name": "Donor Lifetime Value Prediction",       "sub": "Long-term engagement value",        "icon": "💎"},
    "PRE_10": {"name": "Donor Retention Risk Score",            "sub": "Lapse probability assessment",      "icon": "⚠️"},
    "PRE_11": {"name": "Donor Upgrade Propensity",              "sub": "Expansion potential score",         "icon": "📈"},
}
GAUGE_KPIS = {"PRE_01", "PRE_04", "PRE_06", "PRE_10", "PRE_11"}
RING_KPIS  = {"PRE_02", "PRE_05", "PRE_07", "PRE_09"}
BAR_KPIS   = {"PRE_08"}


def _badge(label: str) -> str:
    ll = label.lower()
    if ll in ("capacity alert", "high traffic", "low"):
        return f'<span class="badge-red">⚠ {label.title()}</span>'
    if ll in ("excellent", "strong", "high"):
        return f'<span class="badge-green">✓ {label.title()}</span>'
    if ll in ("good", "moderate"):
        return f'<span class="badge-indigo">● {label.title()}</span>'
    if ll in ("neutral", "average"):
        return f'<span class="badge-amber">● {label.title()}</span>'
    return f'<span class="badge-indigo">● {label.title()}</span>'


def _kpi_card(row):
    kpi_id = row["KPI_ID"]
    meta   = KPI_META.get(kpi_id, {"name": row["KPI_NAME"], "sub": "", "icon": "📊"})
    score  = float(row["SCORE"]) if pd.notna(row["SCORE"]) else 0
    label  = str(row.get("SCORE_LABEL", "") or "")

    st.markdown(f"""
    <div class="kpi-card">
      <span class="info-icon">ⓘ</span>
      <div style="display:flex;align-items:center;gap:8px;margin-bottom:3px">
        <span style="font-size:1.05rem">{meta['icon']}</span>
        <span class="kpi-card-title">{meta['name']}</span>
      </div>
      <div class="kpi-card-subtitle">{meta['sub']}</div>
    """, unsafe_allow_html=True)

    if kpi_id in GAUGE_KPIS:
        st.plotly_chart(charts.gauge_chart(score, label), use_container_width=True,
                        config={"displayModeBar": False})

    elif kpi_id in RING_KPIS:
        st.plotly_chart(charts.ring_gauge(score, label), use_container_width=True,
                        config={"displayModeBar": False})

    elif kpi_id in BAR_KPIS:
        df_d = pd.DataFrame({"x": ["Q1","Q2","Q3","Q4","Q5"], "y": [1.2, 2.1, 3.0, 2.6, 3.4]})
        fig  = charts.vbar_chart(df_d, "x", "y", height=180)
        fig.update_traces(marker_color=charts.PINK)
        fig.add_annotation(text=f"{score:.0f}", x=0.5, y=0.55,
                           font=dict(size=28, color=charts.PINK, family="Inter"),
                           showarrow=False, xref="paper", yref="paper")
        fig.add_annotation(text="/100", x=0.5, y=0.35,
                           font=dict(size=12, color=charts.TEXT_MUTED),
                           showarrow=False, xref="paper", yref="paper")
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    else:
        pct = min(score, 100)
        clr = charts.score_color(label)
        r, g, b = int(clr[1:3], 16), int(clr[3:5], 16), int(clr[5:7], 16)
        st.markdown(f"""
        <div style="padding:6px 2px 10px">
          <div style="font-size:2.4rem;font-weight:900;color:#1E2140;line-height:1;letter-spacing:-0.03em">
            {score:.0f}<span style="font-size:1rem;color:#9CA3AF;margin-left:4px;font-weight:500">/100</span>
          </div>
          <div class="progress-track">
            <div class="progress-fill" style="width:{pct}%;background:{clr};
                 box-shadow:0 0 8px rgba({r},{g},{b},0.3)"></div>
          </div>
          <div style="display:flex;justify-content:space-between;font-size:0.70rem;color:#CBD5E1;font-weight:600">
            <span>Low</span><span>High</span>
          </div>
          <div style="margin-top:12px">{_badge(label)}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('</div>', unsafe_allow_html=True)


def render(domain: str, event_id: str):
    # Page heading
    st.markdown("""
    <div style="margin-bottom:20px">
      <div style="font-size:1.6rem;font-weight:900;color:#1E2140;letter-spacing:-0.02em">
        Predictive Analytics
        <span class="kpi-badge" style="font-size:0.72rem;vertical-align:middle;margin-left:8px">11 KPIs</span>
      </div>
      <div style="font-size:0.84rem;color:#9CA3AF;margin-top:4px">
        Pre-event forecasting, risk assessment &amp; opportunity scoring
      </div>
    </div>
    """, unsafe_allow_html=True)

    with st.spinner("Loading predictive insights…"):
        df_kpi = load_pre_kpi_scores(domain, event_id)

    if df_kpi.empty:
        st.info("No predictive analytics data found for this event.")
        return

    # Summary strip
    avg  = df_kpi["SCORE"].mean()
    best = df_kpi.loc[df_kpi["SCORE"].idxmax(), "KPI_NAME"] if not df_kpi.empty else "—"
    sc1, sc2, sc3 = st.columns([1, 1, 3], gap="medium")
    with sc1:
        st.markdown(f"""
        <div class="summary-chip">
          <div class="summary-chip-value" style="color:#6366F1">{avg:.0f}</div>
          <div class="summary-chip-label">Avg Score</div>
        </div>""", unsafe_allow_html=True)
    with sc2:
        st.markdown(f"""
        <div class="summary-chip">
          <div class="summary-chip-value" style="color:#16A34A">{len(df_kpi)}</div>
          <div class="summary-chip-label">KPIs Tracked</div>
        </div>""", unsafe_allow_html=True)
    with sc3:
        st.markdown(f"""
        <div class="summary-chip" style="text-align:left;padding:16px 20px">
          <div style="font-size:0.68rem;font-weight:700;color:#6366F1;text-transform:uppercase;
                      letter-spacing:0.08em;margin-bottom:4px">Top Performing KPI</div>
          <div style="font-size:0.95rem;font-weight:700;color:#1E2140">{best}</div>
        </div>""", unsafe_allow_html=True)

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    # KPI grid — 3 per row
    rows = [df_kpi.iloc[i] for i in range(len(df_kpi))]
    for i in range(0, len(rows), 3):
        cols = st.columns(3, gap="medium")
        for j, col in enumerate(cols):
            if i + j < len(rows):
                with col:
                    _kpi_card(rows[i + j])
