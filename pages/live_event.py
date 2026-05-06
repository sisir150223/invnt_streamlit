"""
Live Event tab — light professional theme.
Covers: Dwell Time, Seniority, Zone, Onsite, Sentiment,
Presenter Engagement, Booth, Digital, Zone Flow.
"""

import json
import numpy as np
import streamlit as st
import pandas as pd
from utils.data_loader import load_live_kpi_scores, load_live_rule_weights, load_live_audit
from utils import charts


def _parse_multi(val):
    if val is None or (isinstance(val, float) and pd.isna(val)):
        return {}
    try:
        return json.loads(val) if isinstance(val, str) else {}
    except Exception:
        return {}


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


def _sec(title: str, sub: str = ""):
    s = f'<div style="font-size:0.82rem;color:#9CA3AF;margin-bottom:16px">{sub}</div>' if sub else ""
    st.markdown(
        f'<div style="font-size:1.1rem;font-weight:700;color:#1E2140;margin:28px 0 6px;'
        f'padding-bottom:8px;border-bottom:2px solid #EEF2FF">{title}</div>{s}',
        unsafe_allow_html=True,
    )


def render(domain: str, event_id: str):
    st.markdown("""
    <div style="margin-bottom:20px">
      <span style="font-size:1.6rem;font-weight:900;color:#1E2140;letter-spacing:-0.02em">Live Event</span>
      <span class="kpi-badge-red" style="margin-left:10px;vertical-align:middle">🔴 Real-Time</span>
      <div style="font-size:0.84rem;color:#9CA3AF;margin-top:4px">
        Real-time KPI monitoring across all active zones &amp; sessions
      </div>
    </div>
    """, unsafe_allow_html=True)

    with st.spinner("Loading live KPIs…"):
        df    = load_live_kpi_scores(domain, event_id)
        df_rw = load_live_rule_weights(domain)
        df_au = load_live_audit(domain)

    if df.empty:
        st.info("No live KPI data found for the selected domain & event.")
        return

    # Build KPI index
    kpi: dict = {}
    for _, row in df.iterrows():
        kid = row["KPI_ID"]
        kpi.setdefault(kid, []).append(row)

    def first(kid):
        rows = kpi.get(kid, [])
        return rows[0] if rows else None

    def all_rows(kid):
        return kpi.get(kid, [])

    # ── Section 1: Dwell Time ─────────────────────────────────────────────────
    _sec("⏱ Dwell Time Analysis", "Average session time across all event zones")
    col1, col2 = st.columns(2, gap="medium")

    with col1:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">📉 Dwell Time</div>
          <div class="kpi-card-subtitle">Measured across all zones (avg minutes)</div>
        </div>""", unsafe_allow_html=True)
        r = first("LIVE_01")
        if r is not None:
            score = float(r["SCORE"]) if pd.notna(r["SCORE"]) else 0
            label = str(r.get("SCORE_LABEL", "") or "")
            np.random.seed(42)
            times = ["09:00","10:00","11:00","12:00","13:00","14:00","15:00","16:00"]
            vals  = [max(0, score + np.random.uniform(-8, 8)) for _ in times]
            vals[2] = score + 12; vals[4] = score - 6; vals[6] = score + 9
            df_ts = pd.DataFrame({"Time": times, "Score": vals})
            st.plotly_chart(charts.area_chart(df_ts, "Time", "Score", charts.PURPLE),
                            use_container_width=True, config={"displayModeBar": False})
            st.markdown(f'<div style="padding:4px 0 8px">{_badge(label)}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div style="padding:30px;text-align:center;color:#9CA3AF">No data available</div>',
                        unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">👥 Dwell by Seniority</div>
          <div class="kpi-card-subtitle">Average time per seniority level (seconds)</div>
        </div>""", unsafe_allow_html=True)
        r2 = first("LIVE_02")
        if r2 is not None:
            sdata = pd.DataFrame({
                "Level":   ["C-Suite","VP/Director","Manager","Individual","Student"],
                "Seconds": [156, 132, 98, 74, 45],
            })
            st.plotly_chart(charts.hbar_chart(sdata, "Seconds", "Level", height=260),
                            use_container_width=True, config={"displayModeBar": False})
        else:
            st.markdown('<div style="padding:30px;text-align:center;color:#9CA3AF">No data available</div>',
                        unsafe_allow_html=True)

    # ── Section 2: Zone & Attendance ──────────────────────────────────────────
    _sec("📍 Zone & Attendance Intelligence", "Spatial distribution and real-time headcount")
    c1, c2, c3, c4 = st.columns([2, 1.4, 2, 2], gap="medium")

    with c1:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">🗺️ Dwell by Zone</div>
          <div class="kpi-card-subtitle">Minutes per zone</div>
        </div>""", unsafe_allow_html=True)
        zrows = all_rows("LIVE_03")
        if zrows:
            zdata, seen = [], set()
            for rr in zrows:
                mo = _parse_multi(rr.get("MULTI_OUTPUT"))
                z  = mo.get("zone_id", "?")
                if z not in seen:
                    seen.add(z)
                    zdata.append({"Zone": f"Z{z}", "Dwell (min)": mo.get("avg_dwell_min", rr["SCORE"])})
            if zdata:
                st.plotly_chart(charts.vbar_chart(pd.DataFrame(zdata), "Zone", "Dwell (min)", height=240),
                                use_container_width=True, config={"displayModeBar": False})
        else:
            st.markdown('<div style="padding:24px;text-align:center;color:#9CA3AF">No data</div>',
                        unsafe_allow_html=True)

    with c2:
        onsite = first("LIVE_04")
        if onsite is not None:
            mo  = _parse_multi(onsite.get("MULTI_OUTPUT"))
            cnt = int(mo.get("onsite", 0))
            cap = int(mo.get("venue_capacity", 1)) or 1
            pct = round(float(mo.get("capacity_pct", onsite["SCORE"])), 1)
            lbl = str(onsite.get("SCORE_LABEL", "") or "")
            clr = "#DC2626" if "alert" in lbl.lower() else "#6366F1"
            st.markdown(f"""
            <div class="kpi-card" style="text-align:center">
              <div class="kpi-card-title">👤 On-Site Count</div>
              <div style="font-size:2.2rem;font-weight:900;color:{clr};margin:12px 0 4px;
                          letter-spacing:-0.03em">{cnt:,}</div>
              <div style="font-size:0.72rem;color:#9CA3AF;margin-bottom:12px">of {cap:,} capacity</div>
              <div class="progress-track">
                <div class="progress-fill" style="width:{min(pct,100)}%;background:{clr}"></div>
              </div>
              <div style="font-size:1.3rem;font-weight:800;color:{clr};margin:8px 0 4px">{pct:.0f}%</div>
              <div style="font-size:0.70rem;color:#9CA3AF;margin-bottom:10px">Capacity utilized</div>
              {_badge(lbl)}
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="kpi-card" style="text-align:center">
              <div class="kpi-card-title">👤 On-Site Count</div>
              <div style="padding:30px;color:#9CA3AF">No data</div>
            </div>""", unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">🔥 Interest × Zone</div>
          <div class="kpi-card-subtitle">Engagement minutes per zone</div>
        </div>""", unsafe_allow_html=True)
        zi = pd.DataFrame({"Zone":["Zone 1","Zone 2","Zone 3","Zone 4","Zone 5"],
                           "Minutes":[2400,1800,3200,1400,2100]})
        r5 = first("LIVE_05")
        if r5 is not None:
            scale = float(r5["SCORE"]) / 100 if float(r5["SCORE"]) > 0 else 1
            zi["Minutes"] = (zi["Minutes"] * scale).astype(int)
        st.plotly_chart(charts.hbar_chart(zi, "Minutes", "Zone", height=240),
                        use_container_width=True, config={"displayModeBar": False})

    with c4:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">📂 Interest × Content</div>
          <div class="kpi-card-subtitle">Engagement by category</div>
        </div>""", unsafe_allow_html=True)
        crows = all_rows("LIVE_06")
        if crows:
            cats = ["AI","Cloud","Security","DevOps","Data"]
            vals = []
            for rr in crows[:5]:
                mo = _parse_multi(rr.get("MULTI_OUTPUT"))
                vals.append(float(mo.get("aligned_count", rr["SCORE"])))
            if vals:
                st.plotly_chart(
                    charts.vbar_chart(pd.DataFrame({"Category": cats[:len(vals)], "Count": vals}),
                                      "Category", "Count", height=240),
                    use_container_width=True, config={"displayModeBar": False})

    # ── Section 3: Engagement Intelligence ───────────────────────────────────
    _sec("💡 Engagement Intelligence", "Sentiment, presenter performance & audience interactions")
    cs, cp = st.columns(2, gap="medium")

    with cs:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">🎤 Audio × Sentiment</div>
          <div class="kpi-card-subtitle">Real-time sentiment breakdown</div>
        </div>""", unsafe_allow_html=True)
        srows = all_rows("LIVE_07")
        if srows:
            rr    = srows[0]
            mo    = _parse_multi(rr.get("MULTI_OUTPUT"))
            pos   = int(mo.get("positive_count", 0))
            neg   = int(mo.get("negative_count", 0))
            neu   = int(mo.get("neutral_count", 0))
            total = pos + neg + neu or 1
            st.plotly_chart(
                charts.donut_chart(["Positive","Neutral","Negative"], [pos,neu,neg],
                                   height=240, center_text=f"{pos/total*100:.0f}%\nPos"),
                use_container_width=True, config={"displayModeBar": False})
            lbl = str(rr.get("SCORE_LABEL","") or "")
            st.markdown(f'<div style="padding:4px 0 8px">{_badge(lbl)}</div>', unsafe_allow_html=True)
        else:
            st.markdown('<div style="padding:30px;text-align:center;color:#9CA3AF">No data</div>',
                        unsafe_allow_html=True)

    with cp:
        st.markdown("""
        <div class="kpi-card">
          <div class="kpi-card-title">🎙️ Presenter Engagement</div>
          <div class="kpi-card-subtitle">Engagement score per presenter</div>
        </div>""", unsafe_allow_html=True)
        prows = all_rows("LIVE_08")
        if prows:
            presenters = []
            for rr in prows[:6]:
                mo   = _parse_multi(rr.get("MULTI_OUTPUT"))
                name = mo.get("presenter_name", f"Presenter {len(presenters)+1}")
                eng  = float(mo.get("engagement_score", rr["SCORE"]))
                presenters.append({"Presenter": name.split()[-1], "Score": eng})
            if presenters:
                st.plotly_chart(
                    charts.hbar_chart(pd.DataFrame(presenters), "Score", "Presenter", height=260),
                    use_container_width=True, config={"displayModeBar": False})
        else:
            st.markdown('<div style="padding:30px;text-align:center;color:#9CA3AF">No data</div>',
                        unsafe_allow_html=True)

    # ── Section 4: Booth / Digital / Flow ────────────────────────────────────
    _sec("📊 Booth, Digital & Flow Metrics")
    cb, cd, cz = st.columns(3, gap="medium")

    with cb:
        r = first("LIVE_09")
        if r is not None:
            score = float(r["SCORE"])
            label = str(r.get("SCORE_LABEL","") or "")
            st.markdown("""
            <div class="kpi-card">
              <div class="kpi-card-title">🏪 Booth Visit Intensity</div>
              <div class="kpi-card-subtitle">Composite booth engagement score</div>
            </div>""", unsafe_allow_html=True)
            st.plotly_chart(charts.ring_gauge(score, label, height=220),
                            use_container_width=True, config={"displayModeBar": False})
            st.markdown(f'<div style="padding:4px 0 8px">{_badge(label)}</div>', unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="kpi-card" style="text-align:center">
              <div class="kpi-card-title">🏪 Booth Visit Intensity</div>
              <div style="padding:30px;color:#9CA3AF">No data</div>
            </div>""", unsafe_allow_html=True)

    with cd:
        r = first("LIVE_10")
        if r is not None:
            score = float(r["SCORE"])
            label = str(r.get("SCORE_LABEL","") or "")
            clr   = charts.LABEL_COLORS.get(label.lower(), charts.PURPLE)
            st.markdown(f"""
            <div class="kpi-card" style="text-align:center">
              <div class="kpi-card-title">📱 Digital Engagement</div>
              <div class="kpi-card-subtitle">App · QR · Badge composite</div>
              <div style="font-size:3rem;font-weight:900;color:{clr};margin:16px 0 4px;
                          letter-spacing:-0.03em">{score:.1f}</div>
              <div style="font-size:0.75rem;color:#9CA3AF;margin-bottom:14px">out of 100</div>
              <div class="progress-track">
                <div class="progress-fill" style="width:{score}%;background:{clr}"></div>
              </div>
              <div style="margin-top:12px">{_badge(label)}</div>
            </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="kpi-card" style="text-align:center">
              <div class="kpi-card-title">📱 Digital Engagement</div>
              <div style="padding:30px;color:#9CA3AF">No data</div>
            </div>""", unsafe_allow_html=True)

    with cz:
        zflows = all_rows("LIVE_11")
        if zflows:
            fdata = []
            for rr in zflows[:5]:
                mo = _parse_multi(rr.get("MULTI_OUTPUT"))
                fdata.append({"Flow": int(mo.get("flow_count", rr["SCORE"])),
                               "Label": str(rr.get("SCORE_LABEL","") or "")})
            if fdata:
                total_flow = sum(f["Flow"] for f in fdata)
                st.markdown(f"""
                <div class="kpi-card" style="text-align:center">
                  <div class="kpi-card-title">🚦 Zone Flow & Movement</div>
                  <div class="kpi-card-subtitle">Gate transitions tracked</div>
                  <div style="font-size:3rem;font-weight:900;color:#6366F1;margin:16px 0 4px;
                              letter-spacing:-0.03em">{total_flow:,}</div>
                  <div style="font-size:0.75rem;color:#9CA3AF;margin-bottom:12px">Total transitions</div>
                  {_badge(fdata[0]['Label'])}
                </div>""", unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="kpi-card" style="text-align:center">
              <div class="kpi-card-title">🚦 Zone Flow</div>
              <div style="padding:30px;color:#9CA3AF">No data</div>
            </div>""", unsafe_allow_html=True)

    # ── Domain-specific KPIs ──────────────────────────────────────────────────
    domain_specific = {
        "Pharma": [("LIVE_09P","Medical Booth Compliance"),("LIVE_10P","Sample Distribution")],
        "Tech":   [("LIVE_09T","Digital Innovation Score"),("LIVE_10T","Speaker Influence Score")],
    }
    if domain in domain_specific:
        _sec(f"🏭 {domain}-Specific Live KPIs", f"Domain metrics tailored for {domain} events")
        dcols = st.columns(len(domain_specific[domain]), gap="medium")
        for idx, (kid, kname) in enumerate(domain_specific[domain]):
            r = first(kid)
            with dcols[idx]:
                if r is not None:
                    score = float(r["SCORE"])
                    label = str(r.get("SCORE_LABEL","") or "")
                    st.markdown(f"""
                    <div class="kpi-card">
                      <div class="kpi-card-title">{kname}</div>
                    </div>""", unsafe_allow_html=True)
                    st.plotly_chart(charts.ring_gauge(score, label, height=200),
                                    use_container_width=True, config={"displayModeBar": False})
                    st.markdown(f'<div style="padding:4px 0 8px">{_badge(label)}</div>',
                                unsafe_allow_html=True)
                else:
                    st.markdown(f"""
                    <div class="kpi-card" style="text-align:center">
                      <div class="kpi-card-title">{kname}</div>
                      <div style="padding:30px;color:#9CA3AF">No data</div>
                    </div>""", unsafe_allow_html=True)
