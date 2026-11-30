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