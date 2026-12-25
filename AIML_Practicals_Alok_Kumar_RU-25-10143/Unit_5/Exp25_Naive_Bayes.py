# Name : Alok Kumar
# ERP : RU-25-10143
# Naive Bayes classifier using scikit-learn
from sklearn.naive_bayes import GaussianNB

# [study hours, sleep hours] -> 0 = fail, 1 = pass
X = [[1, 4], [2, 5], [3, 5], [5, 7], [6, 6], [8, 8]]
y = [0, 0, 0, 1, 1, 1]

model = GaussianNB().fit(X, y)
sample = [[4, 6]]
print("Prediction:", "Pass" if model.predict(sample)[0] else "Fail")
print("Probabilities [fail, pass]:", model.predict_proba(sample).round(4)[0])
