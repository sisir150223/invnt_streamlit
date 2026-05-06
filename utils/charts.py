"""
Reusable Plotly chart builders for the INVNT dashboard.
Light theme optimized — white cards, professional palette.
"""

import plotly.graph_objects as go
import pandas as pd


# ── Theme Colors (Light Mode) ───────────────────────────────────
CHART_BG   = "rgba(0,0,0,0)"
PURPLE     = "#6366F1"
CYAN       = "#0891B2"
BLUE       = "#2563EB"
GREEN      = "#16A34A"
AMBER      = "#D97706"
RED        = "#DC2626"
PINK       = "#DB2777"
TEAL       = "#0D9488"
GRID_COLOR = "#F1F5F9"
TEXT_MAIN  = "#1A1D2E"
TEXT_MUTED = "#9CA3AF"

CHART_PALETTE = [PURPLE, CYAN, TEAL, GREEN, PINK, AMBER, BLUE, RED]

LABEL_COLORS = {
    "excellent":      PURPLE,
    "good":           CYAN,
    "moderate":       BLUE,
    "high":           GREEN,
    "strong":         GREEN,
    "high traffic":   RED,
    "low":            RED,
    "neutral":        AMBER,
    "capacity alert": RED,
    "average":        AMBER,
}


# ── Base Layout ─────────────────────────────────────────────────
def _base_layout(height=280, margin=None):
    if margin is None:
        margin = dict(l=10, r=10, t=10, b=10)
    return dict(
        height=height,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="Inter, sans-serif", color=TEXT_MAIN, size=12),
        margin=margin,
    )


def score_color(label: str) -> str:
    return LABEL_COLORS.get(str(label).lower(), PURPLE)


# ── Gauge Chart (Semicircle) ────────────────────────────────────
def gauge_chart(score: float, label: str, height=220):
    color = LABEL_COLORS.get(str(label).lower(), PURPLE)

    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=score,
        number={
            "font": {"size": 36, "color": TEXT_MAIN, "family": "Inter"},
            "suffix": ""
        },
        gauge={
            "axis": {
                "range": [0, 100],
                "tickwidth": 0,
                "tickcolor": "rgba(0,0,0,0)",
                "tickfont": {"color": "rgba(0,0,0,0)"}
            },
            "bar": {"color": color, "thickness": 0.18},
            "bgcolor": "#F1F5F9",
            "borderwidth": 0,
            "steps": [{"range": [0, 100], "color": "#F8FAFC"}],
            "threshold": {
                "line": {"color": color, "width": 0},
                "thickness": 0,
                "value": score,
            },
        },
        domain={"x": [0, 1], "y": [0, 1]},
    ))

    fig.add_annotation(
        text=f"● {label.title()}",
        x=0.5, y=0.12,
        font=dict(size=12, color=color, family="Inter"),
        showarrow=False
    )

    fig.update_layout(**_base_layout(height=height))
    return fig


# ── Ring Gauge (Full Circle) ────────────────────────────────────
def ring_gauge(score: float, label: str, height=220):
    color = LABEL_COLORS.get(str(label).lower(), PURPLE)
    remainder = 100 - score

    fig = go.Figure(go.Pie(
        values=[score, remainder],
        hole=0.80,
        marker_colors=[color, "#F1F5F9"],
        textinfo="none",
        hoverinfo="skip",
        sort=False
    ))

    fig.add_annotation(
        text=f"<b>{score:.0f}</b>",
        x=0.5, y=0.58,
        font=dict(size=34, color=TEXT_MAIN, family="Inter"),
        showarrow=False,
    )
    fig.add_annotation(
        text="/100",
        x=0.5, y=0.40,
        font=dict(size=12, color=TEXT_MUTED),
        showarrow=False,
    )
    fig.add_annotation(
        text=f"● {label.title()}",
        x=0.5, y=0.18,
        font=dict(size=11, color=color),
        showarrow=False
    )

    fig.update_layout(**_base_layout(height=height))
    return fig


# ── Horizontal Bar ──────────────────────────────────────────────
def hbar_chart(df, x_col, y_col, height=280, text_col=None):
    df = df.sort_values(x_col, ascending=True)
    colors = [CHART_PALETTE[i % len(CHART_PALETTE)] for i in range(len(df))]

    fig = go.Figure(go.Bar(
        x=df[x_col],
        y=df[y_col],
        orientation="h",
        marker_color=colors,
        marker_line_width=0,
        text=df[text_col] if text_col else df[x_col],
        textposition="outside",
        textfont=dict(color=TEXT_MUTED, size=11),
    ))

    fig.update_layout(
        **_base_layout(height=height, margin=dict(l=10, r=60, t=10, b=10)),
        xaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
        yaxis=dict(showgrid=False, tickfont=dict(color=TEXT_MAIN, size=11)),
        bargap=0.32,
    )
    return fig


# ── Area / Line Chart ───────────────────────────────────────────
def area_chart(df, x_col, y_col, color=PURPLE, height=280):
    r, g, b = int(color[1:3], 16), int(color[3:5], 16), int(color[5:7], 16)

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df[x_col],
        y=df[y_col],
        mode="lines+markers",
        line=dict(color=color, width=2.5),
        marker=dict(color=color, size=6, line=dict(color="#FFFFFF", width=2)),
        fill="tozeroy",
        fillcolor=f"rgba({r},{g},{b},0.08)",
    ))

    fig.update_layout(
        **_base_layout(height=height, margin=dict(l=10, r=10, t=10, b=30)),
        xaxis=dict(showgrid=False, tickfont=dict(color=TEXT_MUTED, size=11), zeroline=False),
        yaxis=dict(showgrid=True, gridcolor=GRID_COLOR, tickfont=dict(color=TEXT_MUTED, size=11), zeroline=False),
    )
    return fig


# ── Donut Chart ─────────────────────────────────────────────────
def donut_chart(labels, values, height=260, center_text=""):
    fig = go.Figure(go.Pie(
        labels=labels,
        values=values,
        hole=0.62,
        marker_colors=CHART_PALETTE,
        textinfo="none",
        hovertemplate="%{label}: %{percent}<extra></extra>",
    ))

    if center_text:
        fig.add_annotation(
            text=center_text,
            x=0.5, y=0.5,
            font=dict(size=14, color=TEXT_MAIN, family="Inter"),
            showarrow=False,
        )

    layout = _base_layout(height=height)
    layout["showlegend"] = True
    layout["legend"] = dict(
        font=dict(color=TEXT_MAIN, size=11),
        orientation="h",
        yanchor="bottom", y=-0.22,
        xanchor="center", x=0.5
    )
    fig.update_layout(**layout)
    return fig


# ── Semi-Donut Chart ────────────────────────────────────────────
def semi_donut_chart(labels, values, height=240, center_text=""):
    total = sum(values)
    values_half = list(values) + [total]
    labels_half = list(labels) + [""]
    colors_half = list(CHART_PALETTE[:len(values)]) + ["rgba(0,0,0,0)"]

    fig = go.Figure(go.Pie(
        labels=labels_half,
        values=values_half,
        hole=0.75,
        marker_colors=colors_half,
        textinfo="none",
        hovertemplate="%{label}: %{percent}<extra></extra>",
        sort=False,
        rotation=90,
        direction="clockwise"
    ))

    if center_text:
        fig.add_annotation(
            text=center_text,
            x=0.5, y=0.45,
            font=dict(size=22, color=TEXT_MAIN, family="Inter"),
            showarrow=False,
        )

    layout = _base_layout(height=height)
    layout["showlegend"] = True
    layout["legend"] = dict(
        font=dict(color=TEXT_MAIN, size=11),
        orientation="h",
        yanchor="bottom", y=0.08,
        xanchor="center", x=0.5
    )
    fig.update_layout(**layout)
    return fig


# ── Vertical Bar ────────────────────────────────────────────────
def vbar_chart(df, x_col, y_col, height=260):
    colors = [CHART_PALETTE[i % len(CHART_PALETTE)] for i in range(len(df))]

    fig = go.Figure(go.Bar(
        x=df[x_col],
        y=df[y_col],
        marker_color=colors,
        marker_line_width=0,
        text=df[y_col],
        textposition="outside",
        textfont=dict(color=TEXT_MUTED, size=11),
    ))

    fig.update_layout(
        **_base_layout(height=height),
        xaxis=dict(showgrid=False, tickfont=dict(color=TEXT_MAIN, size=11), zeroline=False),
        yaxis=dict(showgrid=True, gridcolor=GRID_COLOR, tickfont=dict(color=TEXT_MUTED, size=11), zeroline=False),
        bargap=0.30,
    )
    return fig


# ── Feature Importance ──────────────────────────────────────────
def importance_bar(df, height=260):
    df = df.head(5).sort_values("IMPORTANCE_PCT")
    colors = [PURPLE, CYAN, BLUE, GREEN, PINK][:len(df)]

    fig = go.Figure(go.Bar(
        x=df["IMPORTANCE_PCT"],
        y=df["FEATURE_NAME"],
        orientation="h",
        marker_color=colors,
        marker_line_width=0,
        text=df["IMPORTANCE_PCT"].apply(lambda v: f"{v:.1f}%"),
        textposition="outside",
        textfont=dict(color=TEXT_MUTED, size=11),
    ))

    fig.update_layout(
        **_base_layout(height=height),
        xaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
        yaxis=dict(showgrid=False, tickfont=dict(color=TEXT_MAIN, size=11)),
    )
    return fig