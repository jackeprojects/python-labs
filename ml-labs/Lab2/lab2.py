from pathlib import Path
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.neighbors import KNeighborsClassifier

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


# 7. X is all columns except customer_id and churned
# y is churned, split and train a LogisticRegression
# Print the accuracy on test data
Xc = churn.drop(columns=["customer_id", "churned"])
yc = churn["churned"]

Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    Xc, yc, test_size=0.2, random_state=42, stratify=yc
)

logreg_model = LogisticRegression(max_iter=1000)
logreg_model.fit(Xc_train, yc_train)

print(logreg_model.score(Xc_test, yc_test))

# accuracy is 0.86


# 8. Print predict_proba and predict for first 5 customers
# What do the two numbers in each row mean
print(logreg_model.predict_proba(Xc_test.head()))
print(logreg_model.predict(Xc_test.head()))

# first value in probability is chance the customer stays
# second value is risk the customer leaves
# prediction is that all customers stay (0,0,0,0,0)
# prediction is 1 when second value is above 0.5


# 9. Train a DecisionClassifier on the same data
# Compare its accuracy with the logistic regression
dectree_model = DecisionTreeClassifier(max_depth=3, random_state=42)
dectree_model.fit(Xc_train, yc_train)

print(dectree_model.score(Xc_test, yc_test))

# accuracy is 0.855
# which is almost the same as the LogisticRegression model


# 10. Print tree as text with export_text
# Which feature does the tree ask about first?
# Does that make sense for a webshop?
print(export_text(dectree_model, feature_names=list(Xc.columns)))

# Days since last order <= 185.50
# It makes sense since 185 days of no purchase could be a sign of leaving


# 11. Use Kmeans to find 3 groups of customer using,
# orders_last_year, avg_order_value. Scale them with StandardScaler
# Add the group as new column and print average of each group
scaled = StandardScaler().fit_transform(churn[["orders_last_year", "avg_order_value"]])
kmeans = KMeans(n_clusters=3, n_init=10, random_state=42)

churn["group"] = kmeans.fit_predict(scaled)

print((churn.groupby("group")[["orders_last_year", "avg_order_value", "churned"]]).mean())
# group 0: (5.6 orders/y), 456 kr, 21% churned
# group 1: (11.1 orders/y), 460 kr avg, 10% churned
# group 2: (7.8 orders/y), 960 kr, 15% churned

# group 0 is the group that orders the least
# group 1 is the group that orders the most
# group 2 is the group that spends the most
# the group that orders the least (group 0)
# is also the group that churns most


# 12. Try KNeighborsClassifier with 1, 5 and 15
# Print the accuracy for each, which k is the best?
for k in [1, 5, 15]:
    knc = KNeighborsClassifier(k)
    knc.fit(Xc_train, yc_train)
    print(knc.score(Xc_test, yc_test))

# 1 = 0.745
# 5 = 0.83
# 15 = 0.83

# 5 or 15 is the best out of these 3
# since those 2 have same accuracy
# But the other models did it better