<<<<<<< HEAD
# Energy Intelligence

A local-first Flask application for energy consumption analytics, forecasting, anomaly screening, optimization guidance, and report export. The bundled dataset is **synthetic demo data** and is not a real meter reading.

## Features
- Seven navigation views: Overview, Consumption Analytics, Energy Forecasting, Anomaly Detection, Energy Optimization, Cost & Sustainability, and Reports & Insights.
- CSV / Excel upload with required columns `timestamp` and `energy_consumption_kwh`.
- Pandas-based KPI and time-pattern analysis.
- Chronological holdout evaluation for Linear Regression, Random Forest, and Gradient Boosting, followed by recursive forecasts.
- IQR and Isolation Forest anomaly screening.
- Rule-based recommendations; configurable user-entered tariff and emission factor.
- PDF, Excel, and CSV exports.

## Stack
Python, Flask, Jinja2, HTML/CSS, Pandas, NumPy, scikit-learn, Plotly, OpenPyXL, ReportLab, Pytest.

## Setup (VS Code terminal)
```bash
python -m venv .venv
# Windows PowerShell
.venv\Scripts\Activate.ps1
# macOS/Linux: source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000. To run tests: `pytest -q`.

## Upload data
Upload a `.csv`, `.xlsx`, or `.xls` file from Overview. Required headers are `timestamp` and `energy_consumption_kwh`. Optional numeric columns include `power_demand_kw`, `voltage`, `current`, `temperature`, and `humidity`. CSV/Excel uploads are loaded into the current local app process; restart/reset returns to the bundled demo unless you upload again.

## Forecasting
Choose a horizon on Energy Forecasting. At least 80 usable observations are required; the model evaluation uses a chronological split rather than a random split. Forecast quality depends on history, frequency, and operating changes. Treat estimates as decision support, not certainty.

## Reports
Use Reports & Insights to download PDF, Excel, or CSV. Excel contains a summary and processed-data sheet. The PDF currently contains the KPI summary.

## Folder structure
`routes/` Flask views; `services/` ingestion, analytics, cost and reporting; `ml/` forecasting and anomaly logic; `templates/` Jinja pages; `static/` styling; `data/` sample and runtime uploads; `tests/` tests.

## Screenshots
Add your own screenshots here after running locally.

## Limitations
This portfolio build is designed for local execution. Uploads are process-local and there is no database or persistent multi-user storage. Do not deploy with debug mode enabled. Free/serverless hosts may use ephemeral filesystems, sleep, impose upload/time limits, or terminate long model runs; do not assume uploaded files or trained state persist. Configure a production WSGI server and a secure secret before any public deployment.
=======
# Energy-inteligence
AI-Based Energy Forecasting and Analytics using Python, Flask, Excel, Machine Learning, and Interactive Dashboards.
>>>>>>> 2a5c9d9b556d34fcc018f396ae99ef604d706bae
