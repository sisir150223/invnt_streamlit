"""
Post-Event (Post Insights) tab — light professional theme.
Covers: Survey, Attendance, ROI, Audience Profile, Staff/Vendor, Domain KPIs.
"""

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from utils.data_loader import load_post_kpi_scores
from utils import charts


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


def _stars(rating: float) -> str:
    full = int(rating)
    html = "".join(['<span class="star-rating">★</span>' for _ in range(full)])
    html += "".join(['<span class="star-rating-empty">★</span>' for _ in range(5 - full)])
    html += f' <span style="color:#1E2140;font-weight:600;font-size:0.85rem">{rating}</span>'
    return html


def _sec(title: str, sub: str = ""):
    s = f'<div style="font-size:0.82rem;color:#9CA3AF;margin-bottom:16px">{sub}</div>' if sub else ""
    st.markdown(
        f'<div style="font-size:1.1rem;font-weight:700;color:#1E2140;margin:28px 0 6px;'
        f'padding-bottom:8px;border-bottom:2px solid #EEF2FF">{title}</div>{s}',
        unsafe_allow_html=True,
    )


def _metric_card(value, label, color="#6366F1", sub=""):
    sub_html = f'<div style="font-size:0.70rem;color:#9CA3AF;margin-top:4px">{sub}</div>' if sub else ""
    return f"""
    <div class="kpi-card" style="text-align:center">
      <div class="kpi-card-subtitle">{label}</div>
      <div style="font-size:2.4rem;font-weight:900;color:{color};
                  letter-spacing:-0.03em;margin:8px 0">{value}</div>
      {sub_html}
    </div>"""


def render(domain: str, event_id: str):
    st.markdown("""
    <div style="margin-bottom:20px">
      <span style="font-size:1.6rem;font-weight:900;color:#1E2140;letter-spacing:-0.02em">Post Insights</span>
      <span class="kpi-badge" style="vertical-align:middle;margin-left:10px">11 KPIs</span>
      <div style="font-size:0.84rem;color:#9CA3AF;margin-top:4px">
        Post-event analytics, survey results &amp; ROI intelligence
      </div>
    </div>
    """, unsafe_allow_html=True)

    with st.spinner("Loading post-event results…"):
        df = load_post_kpi_scores(domain, event_id)

    if df.empty:
        st.info("No post-event data found for this event.")
        return

    kpi_map = {row["KPI_ID"]: row for _, row in df.iterrows()}

    # ── Overview summary strip ─────────────────────────────────────────────────
    st.markdown("""
    <div style="display:flex;gap:14px;margin-bottom:24px;flex-wrap:wrap">
      <div style="flex:1 1 120px;background:linear-gradient(135deg,#EEF2FF,#F5F3FF);
                  border:1.5px solid #C7D2FE;border-radius:14px;padding:18px;text-align:center">
        <div style="font-size:2rem;font-weight:900;color:#6366F1;letter-spacing:-0.02em">68%</div>
        <div style="font-size:0.68rem;font-weight:700;color:#6366F1;text-transform:uppercase;
                    letter-spacing:0.08em;margin-top:4px">Response Rate</div>
      </div>
      <div style="flex:1 1 120px;background:linear-gradient(135deg,#F0FDF4,#ECFDF5);
                  border:1.5px solid #BBF7D0;border-radius:14px;padding:18px;text-align:center">
        <div style="font-size:2rem;font-weight:900;color:#16A34A;letter-spacing:-0.02em">72</div>
        <div style="font-size:0.68rem;font-weight:700;color:#16A34A;text-transform:uppercase;
                    letter-spacing:0.08em;margin-top:4px">NPS Score</div>
      </div>
      <div style="flex:1 1 120px;background:linear-gradient(135deg,#FFFBEB,#FEF9C3);
                  border:1.5px solid #FDE68A;border-radius:14px;padding:18px;text-align:center">
        <div style="font-size:2rem;font-weight:900;color:#D97706;letter-spacing:-0.02em">4.3★</div>
        <div style="font-size:0.68rem;font-weight:700;color:#D97706;text-transform:uppercase;
                    letter-spacing:0.08em;margin-top:4px">Avg Rating</div>
      </div>
      <div style="flex:1 1 120px;background:#FFFFFF;border:1.5px solid #E8EDF5;
                  border-radius:14px;padding:18px;text-align:center;box-shadow:0 2px 8px rgba(0,0,0,0.04)">
        <div style="font-size:2rem;font-weight:900;color:#0891B2;letter-spacing:-0.02em">79.4%</div>
        <div style="font-size:0.68rem;font-weight:700;color:#9CA3AF;text-transform:uppercase;
                    letter-spacing:0.08em;margin-top:4px">Show Rate</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Section 1: Survey Analysis ─────────────────────────────────────────────
    _sec("📋 Survey Analysis", "Post-event responses, ratings & key themes")

    sl, sr = st.columns(2, gap="medium")

    with sl:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">⭐ Category Ratings</div>
          <div class="kpi-card-subtitle">Average satisfaction scores by area</div>
        """, unsafe_allow_html=True)
        for name, val in [("Overall Experience",4.5),("Content Quality",4.3),
                          ("Networking",4.1),("Venue & Logistics",4.6),
                          ("Speaker Quality",4.4),("Food & Beverage",3.9)]:
            st.markdown(f'<div class="performance-row"><span class="perf-name">{name}</span>'
                        f'<span>{_stars(val)}</span></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with sr:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">💬 Top Feedback Themes</div>
          <div class="kpi-card-subtitle">Most mentioned in open-text responses</div>
        </div>""", unsafe_allow_html=True)
        themes = pd.DataFrame({
            "Theme": ["Great speakers","More networking","Excellent venue","Better Wi-Fi","Workshops"],
            "Count": [342, 218, 195, 156, 134],
        })
        st.plotly_chart(charts.hbar_chart(themes, "Count", "Theme", height=270),
                        use_container_width=True, config={"displayModeBar": False})

    # ── Section 2: Attendance Analysis ────────────────────────────────────────
    _sec("👥 Attendance Analysis", "Registration, attendance patterns and venue utilisation")

    a1, a2, a3, a4 = st.columns(4, gap="medium")
    with a1: st.markdown(_metric_card("12,500", "Registered", "#6366F1", "Total registrations"), unsafe_allow_html=True)
    with a2: st.markdown(_metric_card("9,922",  "Attended",   "#6366F1", "Final count"),          unsafe_allow_html=True)
    with a3: st.markdown(_metric_card("79.4%",  "Show Rate",  "#16A34A", "vs 72% benchmark"),     unsafe_allow_html=True)
    with a4: st.markdown(_metric_card("8,750",  "Peak Conc.", "#0891B2", "Highest single hour"),  unsafe_allow_html=True)

    al, ar = st.columns(2, gap="medium")
    with al:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">📈 Hourly Attendance Flow</div>
          <div class="kpi-card-subtitle">Attendees on-site throughout the day</div>
        </div>""", unsafe_allow_html=True)
        hours = ["8AM","9AM","10AM","11AM","12PM","1PM","2PM","3PM","4PM","5PM"]
        atnd  = [820, 2400, 5800, 7200, 6900, 8750, 7800, 6500, 4200, 1800]
        st.plotly_chart(
            charts.area_chart(pd.DataFrame({"Hour": hours, "Attendees": atnd}),
                              "Hour", "Attendees", charts.PURPLE, height=240),
            use_container_width=True, config={"displayModeBar": False})

    with ar:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">🥧 Attendee Source Mix</div>
          <div class="kpi-card-subtitle">Registration channel breakdown</div>
        </div>""", unsafe_allow_html=True)
        st.plotly_chart(
            charts.donut_chart(
                ["Email Campaign","Social Media","Direct","Partner Referral","Walk-in"],
                [3800, 2600, 1900, 1200, 422],
                height=260, center_text="9,922\nTotal"),
            use_container_width=True, config={"displayModeBar": False})

    # ── Section 3: ROI & Financial ─────────────────────────────────────────────
    _sec("💰 ROI & Financial Performance", "Revenue, cost analysis and return on investment")

    r1, r2, r3 = st.columns(3, gap="medium")
    with r1: st.markdown(_metric_card("$2.4M", "Total Revenue", "#16A34A", "+18% vs target"),  unsafe_allow_html=True)
    with r2: st.markdown(_metric_card("$890K", "Total Cost",    "#DC2626", "Under budget 6%"), unsafe_allow_html=True)
    with r3: st.markdown(_metric_card("2.7x",  "ROI Multiplier","#6366F1", "Strong return"),   unsafe_allow_html=True)

    rl, rr = st.columns(2, gap="medium")
    with rl:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">💵 Revenue by Stream</div>
          <div class="kpi-card-subtitle">Breakdown by revenue category</div>
        </div>""", unsafe_allow_html=True)
        rev = pd.DataFrame({
            "Stream":      ["Ticket Sales","Sponsorship","Exhibition","VIP Packages","Digital"],
            "Amount ($K)": [980, 640, 420, 230, 130],
        })
        st.plotly_chart(charts.hbar_chart(rev, "Amount ($K)", "Stream", height=240),
                        use_container_width=True, config={"displayModeBar": False})

    with rr:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">📉 Actual vs Budget</div>
          <div class="kpi-card-subtitle">Spend vs planned budget by category</div>
        </div>""", unsafe_allow_html=True)
        cd = pd.DataFrame({
            "Category": ["Venue","AV & Tech","Catering","Marketing","Staff","Logistics"],
            "Budget":   [300, 180, 200, 140, 90, 55],
            "Actual":   [280, 165, 190, 120, 85, 50],
        })
        fig = go.Figure()
        fig.add_trace(go.Bar(name="Budget", x=cd["Category"], y=cd["Budget"],
                             marker_color="#E2E8F0", marker_line_width=0))
        fig.add_trace(go.Bar(name="Actual", x=cd["Category"], y=cd["Actual"],
                             marker_color=charts.PURPLE, marker_line_width=0))
        lay = charts._base_layout(height=240, margin=dict(l=10, r=10, t=10, b=40))
        lay["barmode"]     = "group"
        lay["bargap"]      = 0.25
        lay["bargroupgap"] = 0.08
        lay["showlegend"]  = True
        lay["legend"]      = dict(font=dict(color=charts.TEXT_MAIN, size=11),
                                  orientation="h", yanchor="top", y=-0.18,
                                  xanchor="center", x=0.5)
        lay["xaxis"] = dict(showgrid=False, tickfont=dict(color=charts.TEXT_MAIN, size=11))
        lay["yaxis"] = dict(showgrid=True, gridcolor=charts.GRID_COLOR,
                            tickfont=dict(color=charts.TEXT_MUTED))
        fig.update_layout(**lay)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False})

    # ── Section 4: Audience Profile ────────────────────────────────────────────
    _sec("🏢 Audience Profile & Segmentation", "Seniority mix and industry breakdown")

    p1, p2 = st.columns(2, gap="medium")
    with p1:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">🎯 Attendee Seniority Mix</div>
          <div class="kpi-card-subtitle">Job level distribution</div>
        </div>""", unsafe_allow_html=True)
        sen = pd.DataFrame({
            "Level": ["C-Suite","VP / Director","Manager","Individual","Student / Other"],
            "Count": [1240, 2800, 3100, 2150, 632],
        })
        st.plotly_chart(charts.hbar_chart(sen, "Count", "Level", height=240),
                        use_container_width=True, config={"displayModeBar": False})

    with p2:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">🌐 Industry Breakdown</div>
          <div class="kpi-card-subtitle">Sectors represented at the event</div>
        </div>""", unsafe_allow_html=True)
        st.plotly_chart(
            charts.donut_chart(
                ["Technology","Finance","Healthcare","Education","Media","Other"],
                [3200, 2100, 1600, 1200, 900, 922],
                height=260, center_text="6\nSectors"),
            use_container_width=True, config={"displayModeBar": False})

    # ── Section 5: Staff & Vendor Performance ─────────────────────────────────
    _sec("🤝 Staff & Vendor Performance", "Team ratings and vendor effectiveness scores")

    sv1, sv2 = st.columns(2, gap="medium")
    with sv1:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">👔 Staff Performance</div>
          <div class="kpi-card-subtitle">Rating out of 5 by role</div>
        """, unsafe_allow_html=True)
        for name, val in [("Event Coordinators",4.6),("Registration Team",4.4),
                          ("AV Technicians",4.5),("Security Personnel",4.2),
                          ("Hospitality Staff",4.7)]:
            clr = "#16A34A" if val >= 4.5 else "#D97706"
            st.markdown(
                f'<div class="performance-row"><span class="perf-name">{name}</span>'
                f'<span style="display:flex;align-items:center;gap:8px">'
                f'<span>{_stars(val)}</span>'
                f'<span style="font-size:0.75rem;font-weight:700;color:{clr}">{val}/5</span>'
                f'</span></div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with sv2:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">🏭 Vendor Effectiveness</div>
          <div class="kpi-card-subtitle">Composite score per vendor category</div>
        </div>""", unsafe_allow_html=True)
        ven = pd.DataFrame({
            "Vendor": ["Catering Co.","AV Solutions","Security Pro","Logistics Ltd.","Print & Design"],
            "Score":  [88, 92, 79, 85, 91],
        })
        st.plotly_chart(charts.hbar_chart(ven, "Score", "Vendor", height=250),
                        use_container_width=True, config={"displayModeBar": False})

    # ── Section 6: Domain-specific KPIs from DB ───────────────────────────────
    domain_ids = {
        "Fundraising": [("POST_09F","Donor Acquisition Rate"),
                        ("POST_10F","Major Gift Conversion"),
                        ("POST_11F","Pledge Fulfilment Rate")],
        "Pharma":      [("POST_09P","HCP Engagement Rate"),
                        ("POST_10P","Compliance Score"),
                        ("POST_11P","Lead Quality Index")],
        "Tech":        [("POST_09T","Lead Generation Score"),
                        ("POST_10T","Innovation Index"),
                        ("POST_11T","Tech Adoption Rate")],
    }
    data = [(kid, nm) for kid, nm in domain_ids.get(domain, []) if kid in kpi_map]
    if data:
        _sec(f"🏭 {domain}-Specific KPIs", f"Domain-tailored post-event metrics for {domain}")
        dcols = st.columns(len(data), gap="medium")
        for i, (kid, nm) in enumerate(data):
            row   = kpi_map[kid]
            score = float(row["SCORE"]) if pd.notna(row["SCORE"]) else 0
            label = str(row.get("SCORE_LABEL","") or "")
            with dcols[i]:
                st.markdown(f"""
                <div class="kpi-card">
                  <div class="kpi-card-title">{nm}</div>
                  <div class="kpi-card-subtitle">{domain} domain KPI</div>
                </div>""", unsafe_allow_html=True)
                st.plotly_chart(charts.ring_gauge(score, label, height=200),
                                use_container_width=True, config={"displayModeBar": False})
                st.markdown(f'<div style="padding:4px 0 8px">{_badge(label)}</div>',
                            unsafe_allow_html=True)
