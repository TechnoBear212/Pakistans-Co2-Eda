"""
utils/data_loader.py
Centralised data loading so every page reads from the same cached DataFrames.
"""

import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"


def load_provincial() -> pd.DataFrame:
    """
    Returns columns: year, province, co2_mt
    """
    df = pd.read_csv(DATA_DIR / "co2_provincial.csv")
    df["year"] = df["year"].astype(int)
    return df


def load_sectoral() -> pd.DataFrame:
    """
    Returns columns: year, sector, co2_mt
    """
    df = pd.read_csv(DATA_DIR / "co2_sectoral.csv")
    df["year"] = df["year"].astype(int)
    return df


def load_climate() -> pd.DataFrame:
    """
    Returns columns: year, temp_anomaly_c, rainfall_mm,
                     heatwave_days, glacier_loss_pct, co2_total_mt
    """
    df = pd.read_csv(DATA_DIR / "climate_indicators.csv")
    df["year"] = df["year"].astype(int)
    return df


# Colour maps used consistently across all pages
PROVINCE_COLORS = {
    "Punjab":      "#2ecc71",
    "Sindh":       "#3498db",
    "KPK":         "#e67e22",
    "Balochistan": "#9b59b6",
    "ICT":         "#e74c3c",
}

SECTOR_COLORS = {
    "Energy":      "#e74c3c",
    "Transport":   "#e67e22",
    "Industry":    "#3498db",
    "Agriculture": "#2ecc71",
    "Waste":       "#9b59b6",
}
