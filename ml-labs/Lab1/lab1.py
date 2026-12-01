import sklearn
from sklearn.linear_model import LinearRegression
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

DATA = Path(__file__).parent
df = pd.read_csv(DATA / "apartments.csv")

# 1. Print versions of sklrean and pandas
print(sklearn.__version__)  # 1.9.1
print(pd.__version__)  # 3.0.5


# 2. Print the first 5 rows of df, the number of rows and columns
print(df.head(5))
print(df.shape)  # (400, 9)


# 3. Find the cheapest, most expensive and the average price
# Cheapest: 450 000 kr
# Expensive: 5 460 000 kr
# Average: 3 061 000 kr
print(df.describe())


# 4. Which district has the highest average price?
# Centrum has the highest average price of 3 409 885 kr
print(df.groupby("district")["price_kr"].mean().sort_values(ascending=False))


# 5. We want to predict price_kr.
#  - Which column is the label (y)?
#  - Name 3 columns you'd use as features (X).
#  - Is this regression or classification? Why?
# y = price_kr. Since the price is the answer we are looking for
# X = area_m2, rooms, distance_center_km. I think these would affect the price the most.
# Supervised because the answer we're looking for already exists in the data (price_kr)
# Regression because the answer is a number on a numeric scale


# 6. For each case, say if it's supervised or unsupervised.
#    And if it's supervised, say whether it's regression or classification
# a) Guess tomorrow's temperature
# b) Sort emails into spam / not spam
# c) Find groups of similar customers, without any labels
# d) Guess how many minutes a delivery will take
# e) Decide if a photo shows a cat or a dog
# f) Find unusual bank transactions without knowing which ones are fraud

# a) Supervised Regression - previous days would have temperature attached to them
# b) Supervised Classification - would be fed with examples labeled spam/not spam
# c) Unsupervised - data doesn't have (y)
# d) Supervised Regression - previous deliveries would have time of delivery
# e) Supervised Classification - would be fed with examples labeled cat/dog
# f) Unsupervised - data doesn't have (y)


# 7. Make a scatter plot with area_m2 on x-axis and price_kr on y-axis. What do you see?
fig, ax = plt.subplots(figsize=(8, 5))

ax.scatter(data=df, x="area_m2", y="price_kr")

ax.set_title("Bigger apartments cost more")
ax.set_xlabel("Area (m$^2$)")
ax.set_ylabel("Price (kr)")

fig.savefig(DATA / "scatter_plot.png", dpi=150)

# I see dots going from bottom left to top right, with a large spread,
# which means the larger the area (m^2), the higher the price


# 8.
model = LinearRegression()
model.fit(df[["area_m2"]], df["price_kr"])
print(model.coef_)
print(model.intercept_)

# 38 172 kr, prediction of price increase for every added m^2
# 494 309 kr, prediction of price_kr when m^2 = 0


# 9. Use the model to predict the price of a 70 m^2 apartment
print(model.predict(pd.DataFrame({"area_m2": [70]})))

# 3 166 355 kr, prediction of price_kr when m^2 is 70


# 10. Predict the price of three apartments, in one call, with 30, 70, and 120 m^2
# Does the difference between them match the coefficient?
print(model.predict(pd.DataFrame({"area_m2" : [30, 70, 120]})))

# 1 639 472 kr, prediction of price_kr when m^2 is 30
# 3 166 355 kr, prediction of price_kr when m^2 is 70
# 5 074 959 kr, prediction of price_kr when m^2 is 120

# yes, it matches coefficient
# 3 166 355 - 1 639 472 = 1 526 883
# 70 - 30 = 40
# 38 172 * 40 = 1 526 880


# 11. Train a new model with two features, area_m2 and distance_center_km
# Predict 70 m^2 apartments, one with distance_center_km 1, and the other with 8
new_model = LinearRegression()
new_model.fit(df[["area_m2", "distance_center_km"]], df["price_kr"])
print(new_model.predict(pd.DataFrame({"area_m2": [70], "distance_center_km": [1]})))
print(new_model.predict(pd.DataFrame({"area_m2": [70], "distance_center_km": [8]})))

# 3 502 956 kr, is the prediction of price_kr when m^2 is 70 and distance_center_km is 1
# 2 714 094 kr, is the prediction of price_kr when m^2 is 70 and distance_center_km is 8
# 3 502 956 - 2 714 094 = 788 862
# the apartment with 8km distance from center is 788 862 kr cheaper than the one with 1km