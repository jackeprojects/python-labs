from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix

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


# 3. Scale pixels by dividing by 16. With a neural network,
# print the accuracy
neural_network = MLPClassifier(hidden_layer_sizes=(50,),
                               max_iter=1000,
                               random_state=42)

X_train_scaled = X_train / 16
X_test_scaled = X_test / 16

neural_network.fit(X_train_scaled, y_train)

print(neural_network.score(X_test_scaled, y_test))
# the accuracy is ~0.98


# 4. Print the confusion matrix, Which digits does it mix up?
prediction = neural_network.predict(X_test_scaled)

print(confusion_matrix(y_test, prediction))
# model mixes up 1 and 8 the most (two each way),
# 0 was guessed as a 4
# 6 was guessed as an 8