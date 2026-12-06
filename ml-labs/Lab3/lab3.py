from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression

DATA = Path(__file__).parent
digits = load_digits()
churn = pd.read_csv(DATA / "churn.csv")

# 1. Look at the data, then show the first image
print(digits.data.shape)
print(digits.target[:10])
plt.imshow(digits.images[0], cmap="Greys")
plt.show()


# 2. Split digits, train LogisticRegression, print the accuracy
X_train, X_test, y_train, y_test = train_test_split(
    digits.data,
    digits.target,
    test_size=0.2,
    random_state=42,
    stratify=digits.target
)

log_reg_model = LogisticRegression(max_iter = 5000)
log_reg_model.fit(X_train, y_train)

print(log_reg_model.score(X_test, y_test))
# the logistic regression model's accuracy is ~0.96