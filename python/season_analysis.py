import pandas as pd
import os

# Get project path
base_path = os.path.dirname(__file__)

# Load cleaned dataset
matches = pd.read_csv(
    os.path.join(base_path, "..", "data", "clean_matches.csv")
)

# Create analysis folder
analysis_folder = os.path.join(base_path, "..", "analysis")
os.makedirs(analysis_folder, exist_ok=True)

# -------------------------
# Matches per Season
# -------------------------

matches_per_season = (
    matches.groupby("season")
    .size()
    .reset_index(name="Total Matches")
)

print("=" * 50)
print("MATCHES PER SEASON")
print("=" * 50)
print(matches_per_season)

# -------------------------
# Season Winners
# -------------------------

season_winners = (
    matches.groupby("season")
    .last()[["winner"]]
    .reset_index()
)

print("\n" + "=" * 50)
print("SEASON WINNERS")
print("=" * 50)
print(season_winners)

# -------------------------
# Save CSV Files
# -------------------------

matches_per_season.to_csv(
    os.path.join(analysis_folder, "matches_per_season.csv"),
    index=False
)

season_winners.to_csv(
    os.path.join(analysis_folder, "season_winners.csv"),
    index=False
)

print("\nSeason analysis completed successfully.")