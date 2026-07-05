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

# -----------------------------------
# Toss Winners
# -----------------------------------

toss_winners = matches["toss_winner"].value_counts()

print("=" * 50)
print("TOSS WINNERS")
print("=" * 50)
print(toss_winners)

# -----------------------------------
# Toss Decisions
# -----------------------------------

toss_decisions = matches["toss_decision"].value_counts()

print("\n" + "=" * 50)
print("TOSS DECISIONS")
print("=" * 50)
print(toss_decisions)

# -----------------------------------
# Toss Winner Also Won Match
# -----------------------------------

matches["toss_match_win"] = matches["toss_winner"] == matches["winner"]

toss_match_result = matches["toss_match_win"].value_counts()

print("\n" + "=" * 50)
print("TOSS WINNER ALSO WON MATCH")
print("=" * 50)
print(toss_match_result)

# -----------------------------------
# Save Results
# -----------------------------------

toss_winners.to_csv(
    os.path.join(analysis_folder, "toss_winners.csv")
)

toss_decisions.to_csv(
    os.path.join(analysis_folder, "toss_decisions.csv")
)

toss_match_result.to_csv(
    os.path.join(analysis_folder, "toss_match_results.csv")
)

print("\nToss analysis completed successfully.")