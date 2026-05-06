"""
Cached Snowflake data loader using Snowpark Session.
"""

import json
import pandas as pd
import streamlit as st
import getsession
from utils import queries


# Create session ONCE (cached)
@st.cache_resource(show_spinner=False)
def get_session():
    return getsession.create_session_object()


# ─── CORE QUERY RUNNER ────────────────────────────────────────────────────────

def _run(sql: str, params: dict) -> pd.DataFrame:
    session = get_session()

    # Safe + Snowpark-compatible way
    for key, value in params.items():
        sql = sql.replace(f":{key}", f"'{value}'")

    return session.sql(sql).to_pandas()


# ─── PRE-EVENT ────────────────────────────────────────────────────────────────

@st.cache_data(ttl=300, show_spinner=False)
def load_pre_kpi_scores(domain: str, event_id: str) -> pd.DataFrame:
    return _run(queries.PRE_EVENT_KPI_SCORES, {"domain": domain, "event_id": event_id})

@st.cache_data(ttl=300, show_spinner=False)
def load_pre_feature_importance(domain: str) -> pd.DataFrame:
    return _run(queries.PRE_FEATURE_IMPORTANCE, {"domain": domain})

@st.cache_data(ttl=300, show_spinner=False)
def load_pre_rule_weights(domain: str) -> pd.DataFrame:
    return _run(queries.PRE_RULE_WEIGHTS, {"domain": domain})

@st.cache_data(ttl=300, show_spinner=False)
def load_pre_audit(domain: str) -> pd.DataFrame:
    return _run(queries.PRE_AUDIT_LOG, {"domain": domain})


# ─── LIVE EVENT ───────────────────────────────────────────────────────────────

@st.cache_data(ttl=300, show_spinner=False)
def load_live_kpi_scores(domain: str, event_id: str) -> pd.DataFrame:
    return _run(queries.LIVE_KPI_SCORES, {"domain": domain, "event_id": event_id})

@st.cache_data(ttl=300, show_spinner=False)
def load_live_rule_weights(domain: str) -> pd.DataFrame:
    return _run(queries.LIVE_RULE_WEIGHTS, {"domain": domain})

@st.cache_data(ttl=300, show_spinner=False)
def load_live_audit(domain: str) -> pd.DataFrame:
    return _run(queries.LIVE_AUDIT_LOG, {"domain": domain})


# ─── POST EVENT ───────────────────────────────────────────────────────────────

@st.cache_data(ttl=300, show_spinner=False)
def load_post_kpi_scores(domain: str, event_id: str) -> pd.DataFrame:
    return _run(queries.POST_KPI_SCORES, {"domain": domain, "event_id": event_id})

@st.cache_data(ttl=300, show_spinner=False)
def load_post_feature_importance(domain: str) -> pd.DataFrame:
    return _run(queries.POST_FEATURE_IMPORTANCE, {"domain": domain})

@st.cache_data(ttl=300, show_spinner=False)
def load_post_rule_weights(domain: str) -> pd.DataFrame:
    return _run(queries.POST_RULE_WEIGHTS, {"domain": domain})

@st.cache_data(ttl=300, show_spinner=False)
def load_post_audit(domain: str) -> pd.DataFrame:
    return _run(queries.POST_AUDIT_LOG, {"domain": domain})

@st.cache_data(ttl=300, show_spinner=False)
def load_post_attendee_segments(domain: str, event_id: str) -> pd.DataFrame:
    return _run(queries.POST_ATTENDEE_SEGMENTS, {"domain": domain, "event_id": event_id})


# ─── SHARED ───────────────────────────────────────────────────────────────────

@st.cache_data(ttl=300, show_spinner=False)
def load_events(domain: str) -> pd.DataFrame:
    return _run(queries.GET_EVENTS_BY_DOMAIN, {"domain": domain})


# ─── UTIL ─────────────────────────────────────────────────────────────────────

def parse_multi_output(val) -> dict:
    if val is None or isinstance(val, float):
        return {}
    try:
        if isinstance(val, str):
            return json.loads(val)
        return dict(val)
    except Exception:
        return {}