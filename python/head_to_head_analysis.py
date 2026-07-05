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

# ----------------------------------------
# Team vs Team Wins
# ----------------------------------------

head_to_head = (
    matches.groupby(["team1", "team2", "winner"])
    .size()
    .reset_index(name="Wins")
)

print("=" * 60)
print("HEAD TO HEAD ANALYSIS")
print("=" * 60)
print(head_to_head.head(20))

# ----------------------------------------
# Save CSV
# ----------------------------------------

head_to_head.to_csv(
    os.path.join(analysis_folder, "head_to_head.csv"),
    index=False
)

print("\nHead-to-Head analysis completed successfully.")