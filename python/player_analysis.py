import pandas as pd
import os

# Get project path
base_path = os.path.dirname(__file__)

# Load cleaned deliveries dataset
deliveries_path = os.path.join(base_path, "..", "data", "clean_deliveries.csv")
deliveries = pd.read_csv(deliveries_path)

# Create analysis folder
analysis_folder = os.path.join(base_path, "..", "analysis")
os.makedirs(analysis_folder, exist_ok=True)

# -------------------------
# Top Run Scorers
# -------------------------

top_runs = deliveries.groupby("batsman")["batsman_runs"].sum().sort_values(ascending=False).head(10)

print("\nTop 10 Run Scorers")
print(top_runs)

# -------------------------
# Top Wicket Takers
# -------------------------
# Top Wicket Takers

top_wickets = deliveries[deliveries["player_dismissed"].notna()]

top_wickets = top_wickets.groupby("bowler").size().sort_values(ascending=False).head(10)

print("\nTop 10 Wicket Takers")
print(top_wickets)

# -------------------------
# Most Fours
# -------------------------

top_fours = deliveries[deliveries["batsman_runs"] == 4]

top_fours = top_fours.groupby("batsman").size().sort_values(ascending=False).head(10)

print("\nTop 10 Four Hitters")
print(top_fours)

# -------------------------
# Most Sixes
# -------------------------

top_sixes = deliveries[deliveries["batsman_runs"] == 6]

top_sixes = top_sixes.groupby("batsman").size().sort_values(ascending=False).head(10)

print("\nTop 10 Six Hitters")
print(top_sixes)

# -------------------------
# Save CSV Files
# -------------------------

top_runs.to_csv(os.path.join(analysis_folder, "top_run_scorers.csv"))

top_wickets.to_csv(os.path.join(analysis_folder, "top_wicket_takers.csv"))

top_fours.to_csv(os.path.join(analysis_folder, "top_four_hitters.csv"))

top_sixes.to_csv(os.path.join(analysis_folder, "top_six_hitters.csv"))

print("\nAnalysis Saved Successfully.")