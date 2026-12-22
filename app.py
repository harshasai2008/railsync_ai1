"""RailSync AI — Main Streamlit Application Entry Point."""

import sys
from pathlib import Path

# Ensure project root is importable regardless of launch directory
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st

from src.database import fetch_special_events, init_db
from src.ml_model import load_or_train_model
from src.ui_helpers import inject_custom_css, render_sidebar_brand
from views import (
    dashboard,
    delay_prediction,
    passenger_info,
    propagation,
    rescheduling,
    special_events,
    station_wise,
)

st.set_page_config(
    page_title="RailSync AI — Railway Delay Prediction & Smart Rescheduling",
    page_icon="🚆",
    layout="wide",
    initial_sidebar_state="expanded",
)

inject_custom_css()


@st.cache_resource(show_spinner="Initializing RailSync AI database & Random Forest model...")
def bootstrap_system():
    init_db()
    model, metrics = load_or_train_model()
    return model, metrics


model, metrics = bootstrap_system()

# Live alert counts for sidebar indicator
active_events_df = fetch_special_events(active_only=True)
active_count = len(active_events_df)
accident_count = (
    int((active_events_df["event_type"] == "Accident").sum())
    if not active_events_df.empty
    else 0
)

render_sidebar_brand(active_events_count=active_count, accident_count=accident_count)

PAGES = [
    ("Operations Dashboard", "📊"),
    ("Train Delay Prediction", "⏱️"),
    ("Station-Wise Prediction", "🗺️"),
    ("Delay Propagation", "🔗"),
    ("Smart Rescheduling", "⚡"),
    ("Accidents & Events", "🚨"),
    ("Passenger Info Portal", "🎫"),
]

selected_page = st.sidebar.radio(
    "Navigation",
    options=[p[0] for p in PAGES],
    format_func=lambda name: f"{dict(PAGES)[name]}  {name}",
    label_visibility="collapsed",
)

st.sidebar.markdown("---")
st.sidebar.markdown(
    f"""
    <div style="font-size:0.78rem; color:#94A3B8; line-height:1.55;">
        <strong style="color:#E2E8F0;">Corridor:</strong> Northgate – Harborview<br>
        <strong style="color:#E2E8F0;">Model:</strong> Random Forest ({metrics['n_estimators']} trees)<br>
        <strong style="color:#E2E8F0;">MAE / R²:</strong> {metrics['mae_min']} min / {metrics['r2_score']:.2f}<br>
        <strong style="color:#E2E8F0;">Database:</strong> SQLite (Persistent)<br>
    </div>
    """,
    unsafe_allow_html=True,
)
st.sidebar.markdown(
    """
    <div style="margin-top:0.8rem; padding:0.55rem 0.65rem; border-radius:10px;
         background:rgba(148,163,184,0.08); font-size:0.7rem; color:#94A3B8;">
        Decision-support prototype only. Recommendations require operator approval.
        ML cannot predict accidents.
    </div>
    """,
    unsafe_allow_html=True,
)

# Route to selected page
if selected_page == "Operations Dashboard":
    dashboard.render(model, metrics)
elif selected_page == "Train Delay Prediction":
    delay_prediction.render(model, metrics)
elif selected_page == "Station-Wise Prediction":
    station_wise.render(model, metrics)
elif selected_page == "Delay Propagation":
    propagation.render(model, metrics)
elif selected_page == "Smart Rescheduling":
    rescheduling.render(model, metrics)
elif selected_page == "Accidents & Events":
    special_events.render(model, metrics)
elif selected_page == "Passenger Info Portal":
    passenger_info.render(model, metrics)
