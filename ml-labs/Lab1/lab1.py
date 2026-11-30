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