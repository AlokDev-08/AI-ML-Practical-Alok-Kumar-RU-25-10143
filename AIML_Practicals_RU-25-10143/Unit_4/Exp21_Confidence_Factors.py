# Name : Alok Kumar
# ERP : RU-25-10143
# Uncertain reasoning with confidence factors (MYCIN style)
rules = [("fever", "flu", 0.6), ("cough", "flu", 0.5), ("sneezing", "cold", 0.7), ("cough", "cold", 0.4)]
evidence = {"fever": 0.9, "cough": 0.8, "sneezing": 0.3}

result = {}
for symptom, disease, cf_rule in rules:
    cf = evidence.get(symptom, 0) * cf_rule
    old = result.get(disease, 0)
    result[disease] = old + cf * (1 - old)   # combine positive evidence

for disease, cf in sorted(result.items(), key=lambda x: -x[1]):
    print(f"{disease}: confidence {cf:.3f}")
