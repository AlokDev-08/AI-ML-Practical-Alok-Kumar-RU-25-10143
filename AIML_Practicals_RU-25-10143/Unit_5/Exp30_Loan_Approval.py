# Name : Alok Kumar
# ERP : RU-25-10143
# Rule-based Loan Approval with precision, recall and F1-score
# (monthly income, credit score, actual approval)
data = [(60000, 750, 1), (25000, 600, 0), (45000, 700, 1), (80000, 640, 0),
        (30000, 720, 1), (20000, 780, 0), (55000, 680, 1), (70000, 800, 1), (40000, 660, 1)]

def approve(income, credit):
    return int(income >= 35000 and credit >= 650)

tp = fp = fn = 0
for income, credit, actual in data:
    pred = approve(income, credit)
    tp += pred and actual
    fp += pred and not actual
    fn += actual and not pred

precision = tp / (tp + fp) if tp + fp else 0
recall = tp / (tp + fn) if tp + fn else 0
f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0
print(f"Precision={precision:.2f} Recall={recall:.2f} F1={f1:.2f}")
