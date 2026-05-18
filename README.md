# 🌍 Pakistan CO₂ Emissions & Climate Impact Dashboard

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![Dash](https://img.shields.io/badge/Dash-2.18-informational?logo=plotly)](https://dash.plotly.com/)
[![Plotly](https://img.shields.io/badge/Plotly-5.22-blueviolet?logo=plotly)](https://plotly.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

An interactive multi-tab web dashboard built with **Python Dash** and **Plotly** that visualizes CO₂ emissions trends, provincial breakdowns, sector analysis, and future emission forecasts for Pakistan (2000–2022).

---

## 📸 Dashboard Preview

| Tab | Description |
|-----|-------------|
| 📈 National Overview | KPI cards, total emissions trend, CO₂/capita, GDP scatter |
| 🗺️ Provincial Analysis | Year-slider bar/pie charts + multi-province trend lines |
| 🏭 Sector Breakdown | Stacked bar, donut chart, filterable trend lines |
| 🔮 Forecast | BAU / Optimistic / Pessimistic scenarios with KPI projections |

---

## 🗂️ Project Structure

```
co2-pakistan/
│
├── app.py                    # Main Dash application entry point
├── requirements.txt          # Python dependencies
├── .gitignore
│
├── data/
│   ├── generate_data.py      # Script to regenerate all CSV datasets
│   ├── national_emissions.csv
│   ├── sector_emissions.csv
│   └── provincial_emissions.csv
│
├── assets/
│   └── style.css             # Custom CSS overrides for Dash components
│
└── notebooks/
    └── eda.ipynb             # Exploratory Data Analysis notebook
```

---

## ⚡ Quickstart

### 1. Clone the repository
```bash
git clone https://github.com/your-username/co2-pakistan.git
cd co2-pakistan
```

### 2. Create a virtual environment
```bash
python -m venv venv
source venv/bin/activate        # Linux/Mac
venv\Scripts\activate           # Windows
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. (Optional) Regenerate datasets
```bash
python data/generate_data.py
```

### 5. Run the app
```bash
python app.py
```

Open your browser at **http://127.0.0.1:8050**

---

## 🛠️ Tech Stack

| Tool | Purpose |
|------|---------|
| **Python 3.10+** | Core language |
| **Dash 2.18** | Web application framework |
| **Plotly 5.22** | Interactive charting |
| **Dash Bootstrap Components** | Responsive grid layout |
| **Pandas** | Data loading & manipulation |
| **NumPy** | Numerical operations & trend fitting |

---

## 📊 Data Sources

Data is synthetically generated to approximate real-world figures, referenced from:
- [World Bank Open Data – Pakistan CO₂ Emissions](https://data.worldbank.org/indicator/EN.ATM.CO2E.KT?locations=PK)
- [IEA – Pakistan Energy Profile](https://www.iea.org/countries/pakistan)
- [Pakistan Economic Survey](https://www.finance.gov.pk/survey)

> ⚠ This dataset is for educational and portfolio purposes. For research, use official government or IEA datasets.

---

## 🔮 Forecast Methodology

Three scenarios are modelled beyond 2022:

| Scenario | Method |
|----------|--------|
| **BAU (Business as Usual)** | Linear extrapolation of 2000–2022 historical trend |
| **Optimistic** | Compound annual reduction of 1.5% from 2022 baseline |
| **Pessimistic** | Compound annual growth of 3.0% from 2022 baseline |

> Projections do not account for policy interventions, energy transitions, or macro shocks.

---

## 🧩 Key Features

- **Zero duplicate component IDs** — each Dash component has a unique ID
- **Single tab-router callback** — tab switching handled cleanly via one `render_tab` callback
- **Reactive callbacks** — all charts update in response to sliders, checklists, and radio buttons
- **Dark theme** — custom CSS + Plotly transparent backgrounds for a cohesive look
- **Responsive layout** — Bootstrap grid scales from desktop to tablet

---

## 📁 Dataset Schema

### `national_emissions.csv`
| Column | Type | Description |
|--------|------|-------------|
| year | int | 2000–2022 |
| total_mt_co2e | float | Total CO₂ equivalent (Mt) |
| gdp_billion_usd | float | GDP in billion USD |
| population_million | float | Population in millions |
| energy_intensity | float | Mt CO₂ per billion USD GDP |
| co2_per_capita | float | Tonnes CO₂ per person |

### `sector_emissions.csv`
| Column | Type | Description |
|--------|------|-------------|
| year | int | 2000–2022 |
| sector | str | Energy / Transport / Industry / Agriculture / Waste |
| mt_co2e | float | Sector CO₂ equivalent (Mt) |

### `provincial_emissions.csv`
| Column | Type | Description |
|--------|------|-------------|
| year | int | 2000–2022 |
| province | str | Punjab / Sindh / KPK / Balochistan / Islamabad/AJK/GB |
| mt_co2e | float | Provincial CO₂ equivalent (Mt) |

---

## 🚀 Deployment (Render / Railway)

To deploy this app on a free cloud platform:

1. Add a `Procfile`:
```
web: gunicorn app:server
```

2. Expose the server object in `app.py` (already done):
```python
server = app.server  # Add this line after app = Dash(...)
```

3. Push to GitHub → connect repo on [Render](https://render.com) or [Railway](https://railway.app)

---

## 👤 Author

**Abdul Rahman**  
BSc Statistics with Data Science — COMSATS University Lahore  
[LinkedIn](https://linkedin.com/in/your-link) · [GitHub](https://github.com/your-username)

---

## 📄 License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
# Pakistans-Co2-Eda
# Pakistans-Co2-Eda
# Pakistans-Co2-Eda
# Pakistans-Co2-Eda
# Pakistans-Co2-Eda
# Pakistans-Co2-Eda
# Pakistans-Co2-Eda
