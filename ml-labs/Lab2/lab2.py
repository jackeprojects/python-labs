from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression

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


# 3. Train a model on the training data
# Print the R^2 score on the test data
model = LinearRegression()
model.fit(X_train, y_train)
print(model.score(X_test, y_test))

# score is 0.932


# 4. Print each coefficient next to its column name.
# How much does a balcony add? And one extra km from the centre?
print(pd.Series(model.coef_, index=X.columns))

# a balcony adds 146 376 kr
# an extra km from the center lowers price by 108 987


# 5. Predict the price of a new apartment with,
# 65 m^2, 3 rooms, floor 2, built 1995, in Luthagen,
# 1.8km from centre, with balcony, fee 3500kr
new_apartment = pd.DataFrame({
                    "area_m2": [65],
                    "rooms": [3],
                    "floor": [2],
                    "year_built": [1995],
                    "distance_center_km": [1.8],
                    "balcony": [1],
                    "monthly_fee_kr": [3500],
                    "district_Centrum": [0],
                    "district_Eriksberg": [0],
                    "district_Gottsunda": [0],
                    "district_Luthagen": [1],
                    "district_Sävja": [0],
                })

print(model.predict(new_apartment))

# the model predicts that it would cost about 3 296 615 kr


# 6. On churn.csv, how many customers churned? and how many stayed?
print(churn["churned"].value_counts())
# 166 customers churned while 834 stayed