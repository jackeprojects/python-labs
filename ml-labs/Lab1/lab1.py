import sklearn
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