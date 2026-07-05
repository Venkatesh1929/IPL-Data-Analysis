import pandas as pd
import os

# Get project path
base_path = os.path.dirname(__file__)

# File paths
matches_path = os.path.join(base_path, "..", "data", "matches.csv")
deliveries_path = os.path.join(base_path, "..", "data", "deliveries.csv")

# Load datasets
matches = pd.read_csv(matches_path)
deliveries = pd.read_csv(deliveries_path)

# -------------------------
# Clean matches dataset
# -------------------------

# Remove duplicate rows
matches.drop_duplicates(inplace=True)

# Fill missing values
matches["city"] = matches["city"].fillna("Unknown")
matches["winner"] = matches["winner"].fillna("No Result")
matches["player_of_match"] = matches["player_of_match"].fillna("No Award")

# -------------------------
# Clean deliveries dataset
# -------------------------

# Remove duplicate rows
deliveries.drop_duplicates(inplace=True)

# -------------------------
# Save cleaned datasets
# -------------------------

clean_matches = os.path.join(base_path, "..", "data", "clean_matches.csv")
clean_deliveries = os.path.join(base_path, "..", "data", "clean_deliveries.csv")

matches.to_csv(clean_matches, index=False)
deliveries.to_csv(clean_deliveries, index=False)

print("Data Cleaning Completed Successfully!")
print("Cleaned files saved in the data folder.")