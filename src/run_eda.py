
"""Reproducible EDA and validation for SkyCity Auckland dataset."""
from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
df = pd.read_csv(ROOT / "data" / "skycity_restaurants.csv")
channels = {
    "In-Store":"InStoreOrders", "Uber Eats":"UberEatsOrders",
    "DoorDash":"DoorDashOrders", "Self-Delivery":"SelfDeliveryOrders"
}
order_cols = list(channels.values())
df["CalculatedOrders"] = df[order_cols].sum(axis=1)
df["OrderCountCheck"] = df["CalculatedOrders"].eq(df["MonthlyOrders"])
for label, col in channels.items():
    df[label + " share"] = df[col] / df["CalculatedOrders"]

print("Shape:", df.shape)
print("Missing values:", int(df.isna().sum().sum()))
print("Duplicate IDs:", int(df["RestaurantID"].duplicated().sum()))
print("Order reconciliation failures:", int((~df["OrderCountCheck"]).sum()))
print("\\nChannel totals:")
print(df[order_cols].sum())
print("\\nChannel shares (%):")
print((df[order_cols].sum() / df[order_cols].sum().sum() * 100).round(2))
print("\\nSubregion mix:")
print(df.groupby("Subregion")[order_cols].sum())
print("\\nCuisine mix:")
print(df.groupby("CuisineType")[order_cols].sum())
print("\\nSegment mix:")
print(df.groupby("Segment")[order_cols].sum())
