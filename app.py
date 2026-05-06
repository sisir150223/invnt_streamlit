"""
INVNT Event Intelligence Platform
Navigation: Home (domain picker) → Events → Dashboard (Pre/Live/Post tabs)
No login required.
"""

import streamlit as st
from utils.styles import LIGHT_CSS
from utils.data_loader import load_events
import pages.pre_event  as pre_page
import pages.live_event as live_page
import pages.post_event as post_page

# ─── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="INVNT Event Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed",
)

st.markdown(LIGHT_CSS, unsafe_allow_html=True)

# ─── Session state defaults ────────────────────────────────────────────────────
if "page"     not in st.session_state: st.session_state.page     = "home"
if "domain"   not in st.session_state: st.session_state.domain   = None
if "event_id" not in st.session_state: st.session_state.event_id = None
if "event_label" not in st.session_state: st.session_state.event_label = None

DOMAIN_META = {
    "Fundraising": {
        "icon":  "🤝",
        "desc":  "Gala dinners, donor campaigns, major gift drives and pledge events.",
        "color": "domain-card-f",
        "pill_color": "#6366F1",
    },
    "Pharma": {
        "icon":  "💊",
        "desc":  "Medical symposiums, HCP engagement, product launches and compliance events.",
        "color": "domain-card-p",
        "pill_color": "#0891B2",
    },
    "Tech": {
        "icon":  "🚀",
        "desc":  "Developer conferences, innovation summits and digital product showcases.",
        "color": "domain-card-t",
        "pill_color": "#16A34A",
    },
}

# ─── Shared Top Bar ────────────────────────────────────────────────────────────
def _topbar():
    domain = st.session_state.domain or ""
    event  = st.session_state.event_label or ""
    st.markdown(f"""
    <div class="topbar">
      <div class="topbar-brand">
        <div class="topbar-logo">⚡</div>
        <div>
          <div class="topbar-name">INVNT Intelligence</div>
          <div class="topbar-sub">Event Intelligence Platform</div>
        </div>
      </div>
      <div style="display:flex;align-items:center;gap:12px">
        {"" if not domain else f'<span class="dash-pill">📂 {domain}</span>'}
        {"" if not event  else f'<span class="dash-pill">🎯 {event}</span>'}
        <span class="live-pill"><span class="live-dot"></span> LIVE</span>
      </div>
    </div>
    """, unsafe_allow_html=True)


# ─── Breadcrumb ────────────────────────────────────────────────────────────────
def _breadcrumb():
    page   = st.session_state.page
    domain = st.session_state.domain
    event  = st.session_state.event_label

    parts = ["🏠 Home"]
    if page in ("events", "dashboard"):
        parts.append(f"{'📂 ' + domain if domain else ''}")
    if page == "dashboard":
        parts.append(f"{'🎯 ' + event if event else ''}")

    crumb_html = " <span class='breadcrumb-sep'>›</span> ".join(
        f"<span class='breadcrumb-link'>{p}</span>" if i < len(parts) - 1
        else f"<span style='color:#1E2140;font-weight:600'>{p}</span>"
        for i, p in enumerate(parts)
    )
    st.markdown(f'<div class="breadcrumb">{crumb_html}</div>', unsafe_allow_html=True)


# ─── PAGE 1: Home ─────────────────────────────────────────────────────────────
def page_home():
    _topbar()

    st.markdown("""
    <div class="home-hero">
      <div class="home-hero-title">
        Choose Your <span class="home-hero-accent">Domain</span>
      </div>
      <div class="home-hero-sub">
        Select a domain to explore events and unlock real-time intelligence
        across predictive analytics, live monitoring and post-event insights.
      </div>
    </div>
    """, unsafe_allow_html=True)

    # 3-column domain cards
    col1, col2, col3 = st.columns(3, gap="large")
    domains = list(DOMAIN_META.keys())

    for col, domain in zip([col1, col2, col3], domains):
        meta = DOMAIN_META[domain]
        with col:
            # Render the visual card
            st.markdown(f"""
            <div class="domain-card {meta['color']}">
              <span class="domain-icon">{meta['icon']}</span>
              <div class="domain-title">{domain}</div>
              <div class="domain-desc">{meta['desc']}</div>
              <div class="domain-arrow">View Events →</div>
            </div>
            """, unsafe_allow_html=True)

            # Invisible Streamlit button that covers the card
            if st.button(f"Open {domain}", key=f"domain_btn_{domain}", use_container_width=True):
                st.session_state.domain   = domain
                st.session_state.event_id = None
                st.session_state.event_label = None
                st.session_state.page     = "events"
                st.rerun()

    # Stats footer strip
    st.markdown("""
    <div style="max-width:860px;margin:20px auto 0;display:flex;gap:24px;justify-content:center;flex-wrap:wrap;padding:0 20px 40px">
      <div style="text-align:center">
        <div style="font-size:1.6rem;font-weight:900;color:#6366F1">3</div>
        <div style="font-size:0.72rem;color:#9CA3AF;font-weight:600;text-transform:uppercase;letter-spacing:0.06em">Domains</div>
      </div>
      <div style="width:1px;background:#E2E8F4"></div>
      <div style="text-align:center">
        <div style="font-size:1.6rem;font-weight:900;color:#6366F1">33</div>
        <div style="font-size:0.72rem;color:#9CA3AF;font-weight:600;text-transform:uppercase;letter-spacing:0.06em">KPIs Tracked</div>
      </div>
      <div style="width:1px;background:#E2E8F4"></div>
      <div style="text-align:center">
        <div style="font-size:1.6rem;font-weight:900;color:#6366F1">Real-Time</div>
        <div style="font-size:0.72rem;color:#9CA3AF;font-weight:600;text-transform:uppercase;letter-spacing:0.06em">Analytics</div>
      </div>
    </div>
    """, unsafe_allow_html=True)


# ─── PAGE 2: Events ───────────────────────────────────────────────────────────
def page_events():
    _topbar()
    _breadcrumb()

    domain = st.session_state.domain
    meta   = DOMAIN_META[domain]

    st.markdown(f"""
    <div class="page-wrap" style="padding-bottom:0">
      <div class="events-header">
        <div style="display:flex;align-items:center;gap:14px;margin-bottom:8px">
          <span style="font-size:2rem">{meta['icon']}</span>
          <div>
            <div class="events-title">{domain} Events</div>
            <div class="events-sub">Select an event to view full intelligence dashboard</div>
          </div>
        </div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Back button
    col_back, _ = st.columns([1, 8])
    with col_back:
        if st.button("← Back", key="back_to_home"):
            st.session_state.page = "home"
            st.rerun()

    # Load events
    try:
        df_events = load_events(domain)
        if df_events.empty:
            raise ValueError("empty")
        event_options = {}
        for _, row in df_events.iterrows():
            eid   = row["EVENT_ID"]
            label = (row.get("EVENT_NAME", "") or row.get("CLIENT_NAME", "") or eid).strip()
            event_options[eid] = label
    except Exception:
        event_options = {
            "EVT-001": "Duke University Gala",
            "EVT-002": "NYC MegaGala",
            "EVT-003": "Boston TechPhil",
            "EVT-004": "Denver RegionalRun",
            "EVT-005": "Social Media Strategies",
            "EVT-006": "NYC VIP Exclusive",
        }

    st.markdown('<div class="page-wrap" style="padding-top:16px">', unsafe_allow_html=True)

    # Event cards in rows of 3
    event_items = list(event_options.items())
    for i in range(0, len(event_items), 3):
        cols = st.columns(3, gap="medium")
        for j, col in enumerate(cols):
            if i + j < len(event_items):
                eid, ename = event_items[i + j]
                with col:
                    st.markdown(f"""
                    <div class="event-card">
                      <div class="event-id-tag">{eid}</div>
                      <div class="event-name">{ename}</div>
                      <div class="event-meta">
                        <span>📂 {domain}</span>
                        <span>📊 3 Phases</span>
                      </div>
                      <div class="event-open-btn">Open Dashboard →</div>
                    </div>
                    """, unsafe_allow_html=True)

                    if st.button(f"View {eid}", key=f"evt_{eid}", use_container_width=True):
                        st.session_state.event_id    = eid
                        st.session_state.event_label = f"{eid} — {ename}"
                        st.session_state.page        = "dashboard"
                        st.rerun()

    st.markdown('</div>', unsafe_allow_html=True)


# ─── PAGE 3: Dashboard ────────────────────────────────────────────────────────
def page_dashboard():
    _topbar()
    _breadcrumb()

    domain   = st.session_state.domain
    event_id = st.session_state.event_id
    meta     = DOMAIN_META[domain]

    # Header row
    st.markdown(f"""
    <div class="dash-header">
      <div>
        <div class="dash-title">{meta['icon']} {st.session_state.event_label}</div>
        <div class="dash-sub">Pre-event · Live · Post-event intelligence dashboard</div>
      </div>
      <div class="dash-pills">
        <span class="dash-pill">📂 {domain}</span>
        <span class="dash-pill">🎯 {event_id}</span>
        <span class="dash-pill">📊 33 KPIs</span>
      </div>
    </div>
    """, unsafe_allow_html=True)

    # Back button (inline, compact)
    col_back, _ = st.columns([1, 10])
    with col_back:
        if st.button("← Events", key="back_to_events"):
            st.session_state.page = "events"
            st.rerun()

    st.markdown("<div style='height:8px'></div>", unsafe_allow_html=True)

    # Phase tabs
    tab_pre, tab_live, tab_post = st.tabs([
        "📈  Predictive Analytics",
        "🔴  Live Event",
        "📊  Post Insights",
    ])

    with tab_pre:
        pre_page.render(domain, event_id)

    with tab_live:
        live_page.render(domain, event_id)

    with tab_post:
        post_page.render(domain, event_id)


# ─── Router ───────────────────────────────────────────────────────────────────
def main():
    page = st.session_state.page
    if page == "home":
        page_home()
    elif page == "events":
        page_events()
    elif page == "dashboard":
        page_dashboard()
    else:
        st.session_state.page = "home"
        st.rerun()


if __name__ == "__main__":
    main()
