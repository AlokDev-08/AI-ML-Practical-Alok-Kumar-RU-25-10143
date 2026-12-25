# Name : Alok Kumar
# ERP : RU-25-10143
# Accuracy from a confusion matrix
actual    = [1, 1, 1, 1, 1, 0, 0, 0, 0, 0]
predicted = [1, 1, 1, 0, 1, 0, 0, 1, 0, 0]

pairs = list(zip(actual, predicted))
tp = pairs.count((1, 1)); tn = pairs.count((0, 0))
fp = pairs.count((0, 1)); fn = pairs.count((1, 0))

print(f"TP={tp} TN={tn} FP={fp} FN={fn}")
print(f"Accuracy = {(tp + tn) / len(pairs) * 100:.2f}%")
