import pandas as pd
import os

# Get project path
base_path = os.path.dirname(__file__)

# Load cleaned matches dataset
matches = pd.read_csv(
    os.path.join(base_path, "..", "data", "clean_matches.csv")
)

# Create analysis folder
analysis_folder = os.path.join(base_path, "..", "analysis")
os.makedirs(analysis_folder, exist_ok=True)

# -------------------------
# Top Stadiums
# -------------------------

top_venues = (
    matches["venue"]
    .value_counts()
    .head(10)
)

print("=" * 50)
print("TOP 10 VENUES")
print("=" * 50)
print(top_venues)

# -------------------------
# Top Cities
# -------------------------

top_cities = (
    matches["city"]
    .value_counts()
    .head(10)
)

print("\n" + "=" * 50)
print("TOP 10 CITIES")
print("=" * 50)
print(top_cities)

# -------------------------
# Save Results
# -------------------------

top_venues.to_csv(
    os.path.join(analysis_folder, "top_venues.csv")
)

top_cities.to_csv(
    os.path.join(analysis_folder, "top_cities.csv")
)

print("\nVenue analysis completed successfully.")