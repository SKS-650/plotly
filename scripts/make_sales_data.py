"""Regenerate data/sales.csv with a Nepali retail context.

Grid: 12 Nepali months x 5 provinces x 3 categories = 180 rows.
`month` is the Nepali month name (Baisakh..Chaitra) so notebooks can order it
directly with an ordered pandas Categorical; festival-driven seasonality
(Dashain in Ashwin, Tihar in Kartik) and monsoon softness (Ashadh-Shrawan)
are baked into the revenue factors.
"""

from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

NEPALI_MONTHS = [
    "Baisakh", "Jestha", "Ashadh", "Shrawan", "Bhadra", "Ashwin",
    "Kartik", "Mangsir", "Poush", "Magh", "Falgun", "Chaitra",
]

# Revenue seasonality per Nepali month (NPR):
# new-year bump, monsoon dip, Dashain/Tihar peaks, Holi bump, fiscal-year close.
MONTH_FACTOR = {
    "Baisakh": 1.02, "Jestha": 1.00, "Ashadh": 0.93, "Shrawan": 0.90,
    "Bhadra": 0.96, "Ashwin": 1.35, "Kartik": 1.28, "Mangsir": 1.05,
    "Poush": 1.00, "Magh": 0.97, "Falgun": 1.03, "Chaitra": 1.10,
}

# Demand level per province (Bagmati = Kathmandu valley weight).
PROVINCE_FACTOR = {
    "Koshi": 0.95, "Madhesh": 0.85, "Bagmati": 1.30,
    "Gandaki": 0.85, "Lumbini": 1.00, "Karnali": 0.60, "Sudurpashchim": 0.70,
}

# Base monthly revenue per category (NPR) and approx unit price (NPR).
CATEGORY = {
    "Electronics": {"base": 8_200_000, "unit_price": 45_000},
    "Clothing":    {"base": 5_100_000, "unit_price": 1_500},
    "Home":        {"base": 3_900_000, "unit_price": 3_500},
}

RNG = np.random.default_rng(2078)  # Shrawan 2081 BS vibes


def main() -> Path:
    rows = []
    for month in NEPALI_MONTHS:
        season = MONTH_FACTOR[month]
        for province, pfactor in PROVINCE_FACTOR.items():
            for category, spec in CATEGORY.items():
                noise = RNG.normal(1.0, 0.03)
                revenue = spec["base"] * pfactor * season * noise
                revenue = int(round(revenue / 1_000) * 1_000)  # nearest NPR '000
                units = int(round(revenue / spec["unit_price"]))
                rows.append(
                    {
                        "month": month,
                        "region": province,
                        "category": category,
                        "revenue": revenue,
                        "units": units,
                    }
                )
    target = ROOT / "data" / "sales.csv"
    target.parent.mkdir(exist_ok=True)
    pd.DataFrame(rows).to_csv(target, index=False)
    print(f"wrote {len(rows)} rows to {target}")
    return target


if __name__ == "__main__":
    main()
