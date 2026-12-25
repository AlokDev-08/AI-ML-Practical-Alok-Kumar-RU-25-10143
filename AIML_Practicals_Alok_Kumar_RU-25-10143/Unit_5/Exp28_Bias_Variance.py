# Name : Alok Kumar
# ERP : RU-25-10143
# Bias-Variance tradeoff with decision trees of different depth
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = make_classification(n_samples=400, n_features=10, n_informative=4, flip_y=0.15, random_state=1)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=1)

print("Depth  Train  Test")
for depth in [1, 2, 3, 5, 8, 12, None]:
    m = DecisionTreeClassifier(max_depth=depth, random_state=1).fit(X_train, y_train)
    print(f"{str(depth):5}  {m.score(X_train, y_train):.2f}   {m.score(X_test, y_test):.2f}")

print("Small depth = high bias (underfitting). Large depth = high variance (overfitting):")
print("training accuracy rises but the gap from test accuracy grows.")
