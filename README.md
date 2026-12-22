# RailSync AI — AI-Based Railway Delay Prediction & Smart Rescheduling System

RailSync AI is a hackathon-ready full-stack web application built with **Streamlit**, **Python**, **Scikit-learn (Random Forest Regressor)**, **Pandas/NumPy**, **Plotly**, and **SQLite**.

It predicts train arrival delays along a 5-station corridor, simulates delay propagation across shared tracks (`Train A → Train B → Train C`), generates advisory smart rescheduling plans, enforces human-in-the-loop special event / accident handling, and provides a clean Passenger Information Portal.

---

## Key Features

1. **Railway Operations Dashboard** — KPI cards (monitored, delayed, on-time, average predicted delay, active events), upcoming arrivals table, live scenario controls, historical delay statistics, and ML feature importance diagnostics.
2. **Train Delay Prediction (ML)** — Interactive predictor powered by a trained `RandomForestRegressor` pipeline with 10th–90th percentile uncertainty bounds, delay risk gauge, key driver insights, and SQLite prediction logging.
3. **Station-Wise Delay Prediction** — Full 5-station route (`Central Terminal` → `Oakridge Junction` → `Riverbend Station` → `Westgate Hub` → `Harborview Central`) with 5 trains, interactive Plotly progression charts, and segment-by-segment delay delta breakdown.
4. **Delay Propagation Analysis** — Time-distance **stringline diagram** simulating `Train A → Train B → Train C` knock-on delays on shared tracks. Clearly distinguishes **Predicted Conflicts** (simulated) from **Confirmed Operational Conflicts** (operator-verified in SQLite).
5. **Smart Rescheduling** — Heuristic headway-restoration algorithm comparing **Original vs. Suggested Schedules side by side**, explaining *why* each change helps, with Approve/Reject audit logging. *All recommendations are illustrative and strictly require operator approval.*
6. **Accident & Special Event Handling** — Logs accidents, track maintenance, severe weather, signal faults, and disruptions. **Accidents bypass ordinary ML delay prediction**, display corridor-wide warnings, and require immediate operator review.
7. **Passenger Information Portal** — Traveler-friendly boarding card view where passengers enter a train number and station to check expected arrivals, predicted delays, route progress, and disruption notices.

---

## Technology Stack

- **Frontend:** Streamlit (custom dark Rail Control Center UI)
- **Backend:** Python
- **Machine Learning:** Scikit-learn (`RandomForestRegressor` inside a `ColumnTransformer` + `Pipeline`)
- **Data Processing:** Pandas & NumPy
- **Visualization:** Plotly (interactive charts, gauges, and railway stringline diagrams)
- **Database:** SQLite (`data/railsync.db`, auto-initialized and seeded on startup)
- **Dataset:** Realistic synthetic railway delay dataset (`data/historical_delays.csv`, 3,600 records)

---

## Project Structure

```text
railsync-ai/
├── app.py                   # Streamlit entry point & navigation
├── requirements.txt         # Python dependencies
├── .streamlit/config.toml   # Theme configuration
├── data/                    # Auto-generated SQLite DB & synthetic CSV dataset
├── models/                  # Auto-trained Random Forest model & metrics JSON
├── src/
│   ├── config.py            # Corridor stations, trains, thresholds, time utils
│   ├── dataset.py           # Realistic synthetic railway data generator
│   ├── database.py          # SQLite schema, seeding & CRUD operations
│   ├── ml_model.py          # RandomForestRegressor training & prediction
│   ├── simulation.py        # Station-wise chain & A->B->C propagation engine
│   ├── rescheduler.py       # Advisory smart rescheduling optimizer
│   └── ui_helpers.py        # Shared CSS, KPI cards, badges & Plotly theme
└── views/
    ├── dashboard.py
    ├── delay_prediction.py
    ├── station_wise.py
    ├── propagation.py
    ├── rescheduling.py
    ├── special_events.py
    └── passenger_info.py
```

---

## Quick Start

```bash
# 1. Navigate to the project folder
cd railsync-ai

# 2. (Optional) Create & activate a virtual environment
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
streamlit run app.py
```

On first launch, RailSync AI automatically:
1. Creates and seeds `data/railsync.db` with the 5 stations, 5 trains, schedules, and sample maintenance advisory.
2. Generates `data/historical_delays.csv` (3,600 realistic railway trip records).
3. Trains and saves `models/delay_model.joblib` and `models/model_metrics.json`.

---

## Safety & Governance Notes

- **Accidents cannot be predicted by the ML model.** Accidents and sudden hazards are handled strictly as manual Special Events that trigger operator review warnings across the app.
- **Smart Rescheduling is illustrative decision support only.** No recommendation is automatically dispatched; RailSync AI never controls real railway signals, switches, or rolling stock.
- **Predicted vs. Confirmed Conflicts** are explicitly separated in both the UI and database schema.
