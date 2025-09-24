import pandas as pd

# Load your original submission
submission = pd.read_csv("submission.csv")

# Map text labels to numeric
label_map = {"Bacteria": 0, "Virus": 1}
submission["Predicted"] = submission["Predicted"].map(label_map)

# Save new submission
submission.to_csv("submission_numeric.csv", index=False)

print("✅ Saved submission_numeric.csv with 0=Bacteria, 1=Virus")
print(submission.head())