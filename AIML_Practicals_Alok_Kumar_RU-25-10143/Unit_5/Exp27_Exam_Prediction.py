# Name : Alok Kumar
# ERP : RU-25-10143
# Student exam performance prediction (rule based)
def predict(attendance, internal):   # attendance %, internal marks out of 100
    score = 0.4 * attendance + 0.6 * internal
    if attendance < 75:
        return "At risk (attendance shortage)"
    if score >= 75:
        return "Likely to score well"
    if score >= 50:
        return "Likely to pass"
    return "Likely to fail"

for name, att, marks in [("Amit", 92, 85), ("Priya", 80, 55), ("Rahul", 60, 70), ("Neha", 76, 25)]:
    print(f"{name}: {predict(att, marks)}")
