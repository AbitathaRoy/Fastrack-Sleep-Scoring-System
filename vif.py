import pandas as pd
from statsmodels.stats.outliers_influence import variance_inflation_factor
from statsmodels.tools.tools import add_constant

# Load your dataset
df = pd.read_csv("sleep_scores.csv")

# Drop sleep_score and any other dependent target column
X = df.drop(columns=["sleep_score", "sleep_debt"])  # assuming sleep_debt is derived

# Add constant (intercept) column for statsmodels
X = add_constant(X)

# Calculate VIFs
vif_data = pd.DataFrame()
vif_data["Feature"] = X.columns
vif_data["VIF"] = [variance_inflation_factor(X.values, i) for i in range(X.shape[1])]

print(vif_data)
