# Name : Alok Kumar
# ERP : RU-25-10143
# Bayes' Theorem for disease diagnosis
p_d = 0.01            # prior P(Disease)
p_pos_d = 0.95        # P(+ | Disease)
p_pos_nd = 0.05       # P(+ | No disease)

p_pos = p_pos_d * p_d + p_pos_nd * (1 - p_d)
print(f"P(+) = {p_pos:.4f}")
print(f"P(Disease | +) = {p_pos_d * p_d / p_pos:.4f}")
print(f"P(Disease | -) = {(1 - p_pos_d) * p_d / (1 - p_pos):.4f}")
