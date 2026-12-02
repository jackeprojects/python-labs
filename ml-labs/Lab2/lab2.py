from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split

DATA = Path(__file__).parent
apartments = pd.read_csv(DATA / "apartments.csv")
churn = pd.read_csv(DATA / "churn.csv")

# 1. Prepare the apartments. y is price_kr, X is all other columns
# and turn district into numbers
y = apartments["price_kr"]
X = apartments.drop(columns="price_kr")
X = pd.get_dummies(X, dtype=int)

print(X.columns)


# 2. Split into training and test data and print how many rows each part has
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print(len(X_train))
print(len(X_test))