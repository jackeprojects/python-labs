from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import confusion_matrix, recall_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

DATA = Path(__file__).parent
digits = load_digits()
churn = pd.read_csv(DATA / "churn.csv")

# 1. Look at the data, then show the first image
print(digits.data.shape)
print(digits.target[:10])
plt.imshow(digits.images[0], cmap="Greys")
plt.savefig(DATA / "digits.png")
plt.close()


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


# 5. Try different network sizes and print their accuracy
# Does bigger always mean better?
for size in [(5,), (20,), (100,), (100, 50)]:
    nn_model = MLPClassifier(hidden_layer_sizes=size,
                             max_iter=1000,
                             random_state=42)
    nn_model.fit(X_train_scaled, y_train)
    print(nn_model.score(X_test_scaled, y_test))

# 5 has accuracy of ~0.93
# 20 has accurazy of ~0.98
# 100 has accuracy of ~0.98
# 100, 50 has accurazy of ~0.98

# bigger is not always better.
# going from 20 to 100 doesn't change the accuracy


# 6. Plot how the network learned with "epoch" as x and "loss" as y
# What happens to the loss over time?
# How many epochs did it train
plt.plot(neural_network.loss_curve_)
plt.xlabel("epoch")
plt.ylabel("loss")

plt.savefig(DATA / "nn_loss_curve.png")
plt.close()

print(neural_network.n_iter_)

# the loss drops a lot at the start and then becomes flat
# the model trained 353 epochs


# 7. Show the first test image that the network gets wrong
# Print the real digits and the network's guess
# Would you have guessed right?
prediction = neural_network.predict(X_test_scaled)
for i, guess in enumerate(prediction):
    if guess != y_test[i]:
        break

plt.imshow(X_test[i].reshape(8, 8), cmap="Greys")
plt.savefig(DATA / "wrong_guess.png")
plt.close()

print(y_test[i])
print(guess)

# The real digit was 6, and the network guessed 8
# Yes, looking at the picture i would've guessed correctly (6)


# 8. Train MLPClassifier on churn data, without scaling
# Then in a pipeline with StandardScaler
# Compare accuracy and recall for churn = 1
churn_network = MLPClassifier(hidden_layer_sizes=(20,),
                              max_iter=1000,
                              random_state=42)

Xc = churn.drop(columns=["customer_id", "churned"])
yc = churn["churned"]

Xc_train, Xc_test, yc_train, yc_test = train_test_split(
    Xc, yc, test_size=0.2, random_state=42, stratify=yc
)

churn_network.fit(Xc_train, yc_train)
print(churn_network.score(Xc_test, yc_test))
# unscaled accuracy is 0.85

unscaled_pred = churn_network.predict(Xc_test)
print(recall_score(yc_test, unscaled_pred))
# unscaled recall is about 0.12

churn_pipeline = make_pipeline(StandardScaler(),
                               MLPClassifier(hidden_layer_sizes=(20,),
                                             max_iter=1000,
                                             random_state=42))

churn_pipeline.fit(Xc_train, yc_train)
print(churn_pipeline.score(Xc_test, yc_test))
# scaled accuracy is 0.85

scaled_pred = churn_pipeline.predict(Xc_test)
print(recall_score(yc_test, scaled_pred))
# scaled recall is about 0.24

# the scaling didn't change accuracy
# recall doubles from unscaled to scaled


# 9. For the webshop, to predict churn,
# should we use logistic regression or a neural network?
# i would use a logistic regression model since there's not alot of data
# a neural network model would need more data to accurately predict better