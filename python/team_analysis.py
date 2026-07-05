import pandas as pd
import os

# Get project path
base_path = os.path.dirname(__file__)

# Load cleaned matches dataset
matches_path = os.path.join(base_path, "..", "data", "clean_matches.csv")
matches = pd.read_csv(matches_path)

# -----------------------------
# Total Matches Played
# -----------------------------

team1 = matches["team1"]
team2 = matches["team2"]

all_teams = pd.concat([team1, team2])

matches_played = all_teams.value_counts().sort_values(ascending=False)

print("=" * 50)
print("TOTAL MATCHES PLAYED")
print("=" * 50)
print(matches_played)

# -----------------------------
# Total Matches Won
# -----------------------------

matches_won = matches["winner"].value_counts()

print("\n" + "=" * 50)
print("TOTAL MATCHES WON")
print("=" * 50)
print(matches_won)

# -----------------------------
# Win Percentage
# -----------------------------

win_percentage = (matches_won / matches_played * 100).round(2)

print("\n" + "=" * 50)
print("WIN PERCENTAGE")
print("=" * 50)
print(win_percentage.sort_values(ascending=False))
# Create analysis folder if it doesn't exist
analysis_folder = os.path.join(base_path, "..", "analysis")
os.makedirs(analysis_folder, exist_ok=True)

# Save results
matches_played.to_csv(os.path.join(analysis_folder, "matches_played.csv"))
matches_won.to_csv(os.path.join(analysis_folder, "matches_won.csv"))
win_percentage.to_csv(os.path.join(analysis_folder, "win_percentage.csv"))

print("\nAnalysis files saved successfully!")