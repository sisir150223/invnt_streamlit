"""
Light-theme CSS for INVNT Event Intelligence Dashboard.
Professional clean light aesthetic — blue accent palette inspired by nthdegree.com.
"""

LIGHT_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&display=swap');

/* ── Global ───────────────────────────────────────── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif !important;
    background-color: #f8fafc !important;
    color: #1e293b !important;
}

/* ── Strip ALL default Streamlit chrome ──────────── */
[data-testid="stHeader"]              { display: none !important; }
[data-testid="stToolbar"]             { display: none !important; }
[data-testid="stDecoration"]          { display: none !important; }
[data-testid="stSidebarNav"]          { display: none !important; }
[data-testid="stSidebarNavItems"]     { display: none !important; }
[data-testid="stSidebarNavSeparator"] { display: none !important; }
section[data-testid="stSidebar"] > div:first-child > div:first-child > ul {
    display: none !important;
}
#MainMenu, footer { visibility: hidden !important; }

/* ── Block container ─────────────────────────────── */
.block-container {
    padding-top: 0 !important;
    padding-bottom: 2rem !important;
    padding-left: 0 !important;
    padding-right: 0 !important;
    max-width: 100% !important;
    background-color: #f8fafc !important;
}
[data-testid="stAppViewContainer"],
[data-testid="stAppViewBlockContainer"],
.main, .main > div {
    background-color: #f8fafc !important;
}

/* ── Sidebar ─────────────────────────────────────── */
section[data-testid="stSidebar"] {
    display: none !important;
}

/* ── Top Navigation Bar ──────────────────────────── */
.topbar {
    background: #FFFFFF;
    border-bottom: 1px solid #e2e8f0;
    padding: 0 40px;
    height: 64px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: sticky;
    top: 0;
    z-index: 100;
    box-shadow: 0 1px 8px rgba(0,0,0,0.06);
}
.topbar-brand {
    display: flex;
    align-items: center;
    gap: 12px;
}
.topbar-logo {
    width: 36px;
    height: 36px;
    background: linear-gradient(135deg, #1e3a8a, #3b82f6);
    border-radius: 10px;
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 1.1rem;
    color: #FFF;
    font-weight: 900;
    flex-shrink: 0;
}
.topbar-name {
    font-size: 1rem;
    font-weight: 800;
    color: #1e293b;
    letter-spacing: -0.02em;
}
.topbar-sub {
    font-size: 0.65rem;
    color: #64748b;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    margin-top: 1px;
}
.live-pill {
    background: #f0fdf4;
    color: #16a34a;
    border: 1.5px solid #bbf7d0;
    border-radius: 20px;
    padding: 5px 16px;
    font-size: 0.75rem;
    font-weight: 700;
    display: flex;
    align-items: center;
    gap: 7px;
}
.live-dot {
    width: 8px; height: 8px;
    background: #16A34A;
    border-radius: 50%;
    animation: pulse 1.5s ease-in-out infinite;
}
@keyframes pulse {
    0%,100% { opacity: 1; transform: scale(1); }
    50%      { opacity: 0.5; transform: scale(0.75); }
}

/* ── Breadcrumb ──────────────────────────────────── */
.breadcrumb {
    padding: 14px 40px 0;
    font-size: 0.78rem;
    color: #9CA3AF;
    display: flex;
    align-items: center;
    gap: 8px;
}
.breadcrumb-link {
    color: #1e3a8a;
    font-weight: 600;
    cursor: pointer;
    text-decoration: none;
}
.breadcrumb-sep { color: #CBD5E1; }

/* ── Page Wrapper ────────────────────────────────── */
.page-wrap {
    padding: 28px 40px;
}

/* ── Home Page ───────────────────────────────────── */
.home-hero {
    text-align: center;
    padding: 60px 20px 48px;
}
.home-hero-title {
    font-size: 2.6rem;
    font-weight: 900;
    color: #1E2140;
    letter-spacing: -0.03em;
    line-height: 1.15;
    margin-bottom: 14px;
}
.home-hero-sub {
    font-size: 1.05rem;
    color: #6B7280;
    max-width: 520px;
    margin: 0 auto;
    line-height: 1.6;
}
.home-hero-accent {
    background: linear-gradient(135deg, #6366F1, #8B5CF6, #A855F7);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.domain-grid {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 24px;
    max-width: 960px;
    margin: 0 auto 60px;
    padding: 0 20px;
}
.domain-card {
    background: #FFFFFF;
    border: 2px solid #E8EDF5;
    border-radius: 20px;
    padding: 36px 28px 32px;
    text-align: center;
    cursor: pointer;
    transition: all 0.22s ease;
    box-shadow: 0 2px 12px rgba(0,0,0,0.05);
    position: relative;
    overflow: hidden;
}
.domain-card:hover {
    border-color: #6366F1;
    transform: translateY(-4px);
    box-shadow: 0 12px 32px rgba(99,102,241,0.18);
}
.domain-card::before {
    content: "";
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 4px;
    border-radius: 20px 20px 0 0;
}
.domain-card-f::before { background: linear-gradient(90deg,#1e3a8a,#3b82f6); }
.domain-card-p::before { background: linear-gradient(90deg,#0f172a,#1e293b); }
.domain-card-t::before { background: linear-gradient(90deg,#1e40af,#3b82f6); }

.domain-icon {
    font-size: 2.5rem;
    margin-bottom: 16px;
    display: block;
}
.domain-title {
    font-size: 1.2rem;
    font-weight: 800;
    color: #1E2140;
    margin-bottom: 8px;
    letter-spacing: -0.01em;
}
.domain-desc {
    font-size: 0.82rem;
    color: #9CA3AF;
    line-height: 1.5;
}
.domain-arrow {
    margin-top: 20px;
    font-size: 0.82rem;
    font-weight: 700;
    color: #1e3a8a;
    display: flex;
    align-items: center;
    justify-content: center;
    gap: 6px;
}

/* ── Events Page ─────────────────────────────────── */
.events-header {
    margin-bottom: 28px;
}
.events-title {
    font-size: 1.8rem;
    font-weight: 800;
    color: #1E2140;
    letter-spacing: -0.02em;
    margin-bottom: 6px;
}
.events-sub {
    font-size: 0.88rem;
    color: #9CA3AF;
}
.event-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 18px;
    margin-bottom: 40px;
}
.event-card {
    background: #FFFFFF;
    border: 1.5px solid #E8EDF5;
    border-radius: 16px;
    padding: 22px 22px 18px;
    cursor: pointer;
    transition: all 0.18s ease;
    box-shadow: 0 1px 6px rgba(0,0,0,0.04);
}
.event-card:hover {
    border-color: #1e3a8a;
    box-shadow: 0 6px 20px rgba(30,58,138,0.14);
    transform: translateY(-2px);
}
.event-id-tag {
    background: #eef2ff;
    color: #1e3a8a;
    border-radius: 8px;
    padding: 3px 10px;
    font-size: 0.70rem;
    font-weight: 700;
    display: inline-block;
    margin-bottom: 10px;
    letter-spacing: 0.04em;
}
.event-name {
    font-size: 0.98rem;
    font-weight: 700;
    color: #1E2140;
    line-height: 1.3;
    margin-bottom: 10px;
}
.event-meta {
    font-size: 0.75rem;
    color: #9CA3AF;
    display: flex;
    align-items: center;
    gap: 14px;
}
.event-open-btn {
    margin-top: 14px;
    font-size: 0.78rem;
    font-weight: 700;
    color: #1e3a8a;
    display: flex;
    align-items: center;
    gap: 5px;
}

/* ── Dashboard Page ──────────────────────────────── */
.dash-header {
    padding: 24px 40px 0;
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    flex-wrap: wrap;
    gap: 16px;
    margin-bottom: 24px;
}
.dash-title {
    font-size: 1.7rem;
    font-weight: 800;
    color: #1E2140;
    letter-spacing: -0.02em;
    margin-bottom: 4px;
}
.dash-sub {
    font-size: 0.84rem;
    color: #9CA3AF;
}
.dash-pills {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
}
.dash-pill {
    background: #FFFFFF;
    border: 1.5px solid #E2E8F4;
    border-radius: 20px;
    padding: 5px 14px;
    font-size: 0.75rem;
    font-weight: 600;
    color: #374151;
    display: flex;
    align-items: center;
    gap: 6px;
}

/* ── Streamlit Tabs ──────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    background: #FFFFFF;
    border-radius: 12px;
    padding: 5px;
    border: 1.5px solid #E2E8F4;
    gap: 4px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.04);
    margin: 0 40px 24px;
    width: calc(100% - 80px);
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    border-radius: 9px !important;
    font-size: 0.84rem !important;
    font-weight: 600 !important;
    color: #6B7280 !important;
    padding: 9px 22px !important;
    transition: all 0.15s ease !important;
}
.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #1e3a8a, #3b82f6) !important;
    color: #FFFFFF !important;
    box-shadow: 0 3px 12px rgba(30,58,138,0.35) !important;
}
.stTabs [data-baseweb="tab-highlight"] { display: none !important; }
.stTabs [data-baseweb="tab-panel"] { padding: 0 40px !important; }

/* ── KPI Section Headings ────────────────────────── */
.kpi-section-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #1E2140;
    margin: 0 0 4px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.kpi-section-sub {
    font-size: 0.82rem;
    color: #9CA3AF;
    margin-bottom: 18px;
}
.kpi-badge {
    background: #eef2ff;
    color: #1e3a8a;
    border-radius: 20px;
    padding: 2px 11px;
    font-size: 0.70rem;
    font-weight: 700;
}
.kpi-badge-red {
    background: #FEF2F2;
    color: #DC2626;
    border: 1px solid #FECACA;
    border-radius: 20px;
    padding: 2px 11px;
    font-size: 0.70rem;
    font-weight: 700;
}
.section-divider {
    border: none;
    border-top: 1.5px solid #EEF2FF;
    margin: 28px 0;
}

/* ── KPI Cards ───────────────────────────────────── */
.kpi-card {
    background: #FFFFFF;
    border: 1.5px solid #E8EDF5;
    border-radius: 18px;
    padding: 20px 20px 16px;
    margin-bottom: 18px;
    position: relative;
    box-shadow: 0 2px 10px rgba(0,0,0,0.04);
    transition: box-shadow 0.2s ease, transform 0.2s ease, border-color 0.2s ease;
}
.kpi-card:hover {
    box-shadow: 0 8px 28px rgba(30,58,138,0.12);
    transform: translateY(-3px);
    border-color: #c7d2fe;
}
.kpi-card-title {
    font-size: 0.93rem;
    font-weight: 700;
    color: #1E2140;
    margin-bottom: 3px;
    line-height: 1.3;
}
.kpi-card-subtitle {
    font-size: 0.72rem;
    color: #9CA3AF;
    margin-bottom: 12px;
    font-weight: 500;
}
.info-icon {
    position: absolute;
    top: 17px;
    right: 17px;
    color: #C4CAD9;
    font-size: 0.95rem;
    cursor: help;
}

/* ── Progress Bars ───────────────────────────────── */
.progress-track {
    background: #F1F5F9;
    border-radius: 6px;
    height: 8px;
    margin: 14px 0 8px;
    overflow: hidden;
}
.progress-fill {
    height: 8px;
    border-radius: 6px;
}

/* ── Metric / stat cards ─────────────────────────── */
.stat-card {
    background: #FFFFFF;
    border: 1.5px solid #E8EDF5;
    border-radius: 14px;
    padding: 16px 18px;
    margin-bottom: 14px;
    box-shadow: 0 1px 5px rgba(0,0,0,0.04);
}
.stat-label {
    font-size: 0.70rem;
    font-weight: 700;
    color: #9CA3AF;
    text-transform: uppercase;
    letter-spacing: 0.07em;
    margin-bottom: 5px;
}

/* ── Summary metric strip ────────────────────────── */
.summary-strip {
    display: flex;
    gap: 14px;
    margin-bottom: 26px;
    flex-wrap: wrap;
}
.summary-chip {
    flex: 1 1 140px;
    background: #FFFFFF;
    border: 1.5px solid #E8EDF5;
    border-radius: 14px;
    padding: 18px 16px;
    text-align: center;
    box-shadow: 0 2px 8px rgba(0,0,0,0.04);
}
.summary-chip-value {
    font-size: 2rem;
    font-weight: 900;
    letter-spacing: -0.03em;
    line-height: 1;
    margin-bottom: 5px;
}
.summary-chip-label {
    font-size: 0.68rem;
    font-weight: 700;
    color: #9CA3AF;
    text-transform: uppercase;
    letter-spacing: 0.08em;
}

/* ── Status Badges ───────────────────────────────── */
.badge-green  { background:#F0FDF4;color:#16A34A;border:1px solid #BBF7D0;border-radius:20px;padding:3px 12px;font-size:0.72rem;font-weight:700;display:inline-flex;align-items:center;gap:5px; }
.badge-red    { background:#FEF2F2;color:#DC2626;border:1px solid #FECACA;border-radius:20px;padding:3px 12px;font-size:0.72rem;font-weight:700;display:inline-flex;align-items:center;gap:5px; }
.badge-indigo { background:#EEF2FF;color:#1e3a8a;border:1px solid #C7D2FE;border-radius:20px;padding:3px 12px;font-size:0.72rem;font-weight:700;display:inline-flex;align-items:center;gap:5px; }
.badge-amber  { background:#FFFBEB;color:#D97706;border:1px solid #FDE68A;border-radius:20px;padding:3px 12px;font-size:0.72rem;font-weight:700;display:inline-flex;align-items:center;gap:5px; }
.badge-cyan   { background:#ECFEFF;color:#0891B2;border:1px solid #A5F3FC;border-radius:20px;padding:3px 12px;font-size:0.72rem;font-weight:700;display:inline-flex;align-items:center;gap:5px; }

/* ── Performance rows (post event) ──────────────── */
.performance-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 11px 0;
    border-bottom: 1px solid #F1F5F9;
}
.performance-row:last-child { border-bottom: none; }
.perf-name { font-size: 0.85rem; color: #1E2140; font-weight: 500; }
.star-rating       { color: #F59E0B; font-size: 0.88rem; }
.star-rating-empty { color: #E2E8F0; font-size: 0.88rem; }

/* ── Section header in tabs ──────────────────────── */
.section-header {
    font-size: 1.1rem;
    font-weight: 700;
    color: #1E2140;
    margin: 28px 0 6px;
    padding-bottom: 8px;
    border-bottom: 2px solid #EEF2FF;
}
.section-subtext {
    font-size: 0.82rem;
    color: #9CA3AF;
    margin-bottom: 18px;
}

/* ── Streamlit Buttons ───────────────────────────── */
.stButton > button {
    border-radius: 10px !important;
    font-weight: 600 !important;
    font-size: 0.84rem !important;
    transition: all 0.15s ease !important;
}

/* ── Scrollbar ───────────────────────────────────── */
::-webkit-scrollbar { width: 5px; height: 5px; }
::-webkit-scrollbar-track { background: #F0F4FF; }
::-webkit-scrollbar-thumb { background: #C7D2FE; border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: #A5B4FC; }

/* ── Responsive Design ───────────────────────────── */
@media (max-width: 768px) {
    .topbar {
        padding: 0 20px;
        height: 56px;
    }
    .page-wrap {
        padding: 20px;
    }
    .domain-grid {
        grid-template-columns: 1fr;
        padding: 0 20px;
    }
    .event-grid {
        grid-template-columns: 1fr;
    }
    .stTabs [data-baseweb="tab-list"] {
        margin: 0 20px 24px;
        width: calc(100% - 40px);
    }
    .stTabs [data-baseweb="tab-panel"] { padding: 0 20px !important; }
    .dash-header {
        padding: 20px;
    }
    .summary-strip {
        flex-direction: column;
        gap: 10px;
    }
    .summary-chip {
        flex: 1 1 auto;
    }
}
</style>
"""

DARK_CSS = LIGHT_CSS   # alias kept for any old references


def label_class(label: str) -> str:
    mapping = {
        "excellent":      "label-excellent",
        "good":           "label-good",
        "moderate":       "label-moderate",
        "high":           "label-high",
        "high traffic":   "label-alert",
        "low":            "label-low",
        "neutral":        "label-neutral",
        "capacity alert": "label-alert",
        "average":        "label-average",
        "strong":         "label-strong",
    }
    return mapping.get(str(label).lower(), "label-neutral")


def score_color(label: str) -> str:
    mapping = {
        "excellent":      "#1e3a8a",
        "good":           "#0891B2",
        "moderate":       "#2563EB",
        "high":           "#16A34A",
        "strong":         "#16A34A",
        "high traffic":   "#DC2626",
        "low":            "#DC2626",
        "neutral":        "#D97706",
        "capacity alert": "#DC2626",
        "average":        "#D97706",
    }
    return mapping.get(str(label).lower(), "#1e3a8a")
