# Name : Alok Kumar
# ERP : RU-25-10143
# Naive Bayes weather prediction from temperature and humidity
data = [("hot", "high", "sunny"), ("hot", "normal", "sunny"), ("hot", "low", "sunny"),
        ("mild", "high", "rainy"), ("cool", "high", "rainy"), ("mild", "high", "rainy"),
        ("cool", "normal", "cloudy"), ("mild", "normal", "cloudy"), ("cool", "low", "sunny")]

def predict(temp, humidity):
    scores = {}
    for w in {row[2] for row in data}:
        rows = [r for r in data if r[2] == w]
        pt = (sum(r[0] == temp for r in rows) + 1) / (len(rows) + 3)   # Laplace smoothing
        ph = (sum(r[1] == humidity for r in rows) + 1) / (len(rows) + 3)
        scores[w] = len(rows) / len(data) * pt * ph
    total = sum(scores.values())
    return {w: s / total for w, s in scores.items()}

result = predict("mild", "high")
for w, p in sorted(result.items(), key=lambda x: -x[1]):
    print(f"{w}: {p:.2%}")
print("Prediction:", max(result, key=result.get))
