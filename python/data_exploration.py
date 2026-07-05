import pandas as pd
import os

# Get the project path
base_path = os.path.dirname(__file__)

# Dataset paths
matches_path = os.path.join(base_path, "..", "data", "matches.csv")
deliveries_path = os.path.join(base_path, "..", "data", "deliveries.csv")

# Load datasets
matches = pd.read_csv(matches_path)
deliveries = pd.read_csv(deliveries_path)

print("========== MATCHES DATA ==========")
print(matches.head())

print("\n========== DELIVERIES DATA ==========")
print(deliveries.head())

print("\n========== MATCHES INFO ==========")
print(matches.info())

print("\n========== DELIVERIES INFO ==========")
print(deliveries.info())

print("\n========== MATCHES SHAPE ==========")
print(matches.shape)

print("\n========== DELIVERIES SHAPE ==========")
print(deliveries.shape)