import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Step 1: Load your CSV file
# Replace with your actual path or use a file picker
df = pd.read_csv("sleep_scores.csv")

# Drop sleep_debt (optional but recommended)
df = df.drop(columns=['sleep_debt'])

# Calculate correlation matrix
corr_matrix = df.corr(numeric_only=True).round(2)
with open("corr_matrix.csv", "w") as f:
    corr_matrix.to_csv(f, index=True)

# Plot the heatmap
plt.figure(figsize=(10, 8))
sns.heatmap(corr_matrix, annot=True, fmt=".2f", cmap='coolwarm', center=0)
plt.title("Correlation Matrix of Sleep Data")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()