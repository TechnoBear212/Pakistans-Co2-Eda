"""
Generate synthetic but realistic CO2 emissions data for Pakistan.
Sources referenced: World Bank, IEA, Pakistan Economic Survey.
Run once: python data/generate_data.py
"""
import pandas as pd
import numpy as np

np.random.seed(42)

YEARS = list(range(2000, 2023))

# ── National totals (Mt CO2e) ────────────────────────────────────────────────
national_base = [
    130, 135, 138, 142, 148, 155, 160, 165, 168, 170,
    180, 185, 190, 196, 200, 210, 215, 220, 225, 228,
    220, 230, 240  # 2020 dip = COVID
]
national_total = [v + np.random.uniform(-1.5, 1.5) for v in national_base]

df_national = pd.DataFrame({
    "year": YEARS,
    "total_mt_co2e": [round(v, 2) for v in national_total],
    "gdp_billion_usd": [round(75 + i * 8.5 + np.random.uniform(-2, 2), 1) for i, _ in enumerate(YEARS)],
    "population_million": [round(142 + i * 3.2 + np.random.uniform(-0.5, 0.5), 1) for i, _ in enumerate(YEARS)],
    "energy_intensity": [round(0.42 - i * 0.004 + np.random.uniform(-0.005, 0.005), 4) for i, _ in enumerate(YEARS)],
})
df_national["co2_per_capita"] = (df_national["total_mt_co2e"] * 1e6 / (df_national["population_million"] * 1e6)).round(3)
df_national.to_csv("data/national_emissions.csv", index=False)
print("✓ national_emissions.csv")

# ── Sector breakdown ─────────────────────────────────────────────────────────
SECTORS = ["Energy", "Transport", "Industry", "Agriculture", "Waste"]
sector_shares_base = {
    "Energy":      [0.46, 0.46, 0.47, 0.47, 0.47, 0.47, 0.47, 0.47, 0.47, 0.47,
                    0.46, 0.46, 0.46, 0.46, 0.46, 0.46, 0.46, 0.46, 0.46, 0.46,
                    0.46, 0.46, 0.45],
    "Transport":   [0.18, 0.18, 0.18, 0.18, 0.19, 0.19, 0.19, 0.19, 0.19, 0.19,
                    0.19, 0.19, 0.19, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20, 0.20,
                    0.20, 0.20, 0.21],
    "Industry":    [0.16, 0.16, 0.16, 0.16, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15,
                    0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15, 0.15,
                    0.15, 0.15, 0.15],
    "Agriculture": [0.13, 0.13, 0.13, 0.13, 0.13, 0.13, 0.13, 0.13, 0.13, 0.13,
                    0.13, 0.13, 0.13, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12, 0.12,
                    0.12, 0.12, 0.12],
    "Waste":       [0.07, 0.07, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06, 0.06,
                    0.07, 0.07, 0.07, 0.07, 0.07, 0.07, 0.07, 0.07, 0.07, 0.07,
                    0.07, 0.07, 0.07],
}
rows = []
for i, yr in enumerate(YEARS):
    total = national_total[i]
    for sec in SECTORS:
        share = sector_shares_base[sec][i]
        value = round(total * share + np.random.uniform(-0.5, 0.5), 2)
        rows.append({"year": yr, "sector": sec, "mt_co2e": value})
df_sector = pd.DataFrame(rows)
df_sector.to_csv("data/sector_emissions.csv", index=False)
print("✓ sector_emissions.csv")

# ── Provincial breakdown ──────────────────────────────────────────────────────
PROVINCES = ["Punjab", "Sindh", "KPK", "Balochistan", "Islamabad/AJK/GB"]
prov_shares = {
    "Punjab":          0.38,
    "Sindh":           0.29,
    "KPK":             0.16,
    "Balochistan":     0.12,
    "Islamabad/AJK/GB": 0.05,
}
prov_rows = []
for i, yr in enumerate(YEARS):
    total = national_total[i]
    for prov, share in prov_shares.items():
        noise = np.random.uniform(-0.3, 0.3)
        value = round(total * share + noise, 2)
        prov_rows.append({"year": yr, "province": prov, "mt_co2e": value})
df_prov = pd.DataFrame(prov_rows)
df_prov.to_csv("data/provincial_emissions.csv", index=False)
print("✓ provincial_emissions.csv")

print("\nAll datasets generated successfully.")
